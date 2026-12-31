#!/usr/bin/env python3
"""Look up each ingredient's Wikipedia article (tools/ingredient_titles.json): its lead
photo on Wikimedia Commons with author and licence, and the article's opening
sentences, into tools/ingredient_media.json. A helper for writing the
ingredients' pictures and origins by hand; it needs network access to Wikipedia
and Commons, so it runs in GitHub Actions (.github/workflows/ingredient-media.yml).
Photos only from Commons: a file that lives on English Wikipedia alone is skipped,
as it may not be free."""
import json, re, sys, time, urllib.parse, urllib.request
from html import unescape

UA = {'User-Agent': 'exergy-connect-cooking/1.0 (https://github.com/exergy-connect/cooking)'}

def get(host, params):
    params = {**params, 'format': 'json', 'formatversion': '2'}
    url = f'https://{host}/w/api.php?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception as err:
            print('retry', err, file=sys.stderr); time.sleep(3 * (attempt + 1))
    raise SystemExit('Wikipedia did not answer')

def plain(html):
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', '', html or ''))).strip()

wanted = json.load(open('tools/ingredient_titles.json'))
# An ingredient's value is an article's title, or {"search": words} for Commons files to choose from.
titles = {k: v for k, v in wanted.items() if isinstance(v, str)}
searches = {k: v['search'] for k, v in wanted.items() if isinstance(v, dict) and 'search' in v}
unique = sorted(set(titles.values()))
pages = {}
# "de:Title" is an article on another language's Wikipedia.
for host in sorted({(t.split(':', 1)[0] if re.match(r'^[a-z]{2}:', t) else 'en') for t in unique}):
    mine = [t for t in unique if (t.split(':', 1)[0] if re.match(r'^[a-z]{2}:', t) else 'en') == host]
    for i in range(0, len(mine), 20):
        batch = mine[i:i + 20]
        names = [t[3:] if host != 'en' else t for t in batch]
        q = get(f'{host}.wikipedia.org', {'action': 'query', 'prop': 'pageimages|extracts', 'piprop': 'name', 'exintro': 1, 'explaintext': 1, 'exsentences': 4, 'redirects': 1, 'titles': '|'.join(names)})['query']
        to = {x['from']: x['to'] for x in q.get('normalized', []) + q.get('redirects', [])}
        by = {p['title']: p for p in q['pages']}
        for t, name in zip(batch, names):
            final = name
            while final in to: final = to[final]
            p = by.get(final, {})
            pages[t] = {'article': (host + ':' if host != 'en' else '') + final, 'missing': p.get('missing', False), 'image': p.get('pageimage'), 'extract': p.get('extract', '')}
        time.sleep(1)
found = {}
for ing, words in sorted(searches.items()):
    r = get('commons.wikimedia.org', {'action': 'query', 'list': 'search', 'srnamespace': 6, 'srlimit': 8, 'srsearch': words})
    if 'query' not in r: print('search', words, r.get('error'), file=sys.stderr)
    found[ing] = [x['title'][5:].replace(' ', '_') for x in r.get('query', {}).get('search', []) if re.search(r'\.(jpe?g|png)$', x['title'], re.I)]
    time.sleep(0.5)
files = sorted({p['image'] for p in pages.values() if p['image']} | {f for fs in found.values() for f in fs})
info = {}
for i in range(0, len(files), 40):
    batch = files[i:i + 40]
    q = get('commons.wikimedia.org', {'action': 'query', 'prop': 'imageinfo', 'iiprop': 'url|extmetadata', 'iiextmetadatafilter': 'Artist|LicenseShortName|LicenseUrl|ImageDescription', 'titles': '|'.join('File:' + f for f in batch)})['query']
    to = {x['to']: x['from'] for x in q.get('normalized', [])}
    for p in q['pages']:
        if p.get('missing') or not p.get('imageinfo'): continue
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        name = p['title'][5:].replace(' ', '_')
        info[name] = {'url': ii['url'], 'page': ii['descriptionurl'], 'author': plain(m.get('Artist', {}).get('value')),
                      'license': plain(m.get('LicenseShortName', {}).get('value')), 'license_url': m.get('LicenseUrl', {}).get('value', ''),
                      'description': plain(m.get('ImageDescription', {}).get('value'))[:300]}
    time.sleep(1)
out = {}
for ing, t in sorted(titles.items()):
    p = pages[t]
    out[ing] = {'title': t, **p, 'photo': info.get((p['image'] or '').replace(' ', '_'))}
for ing, fs in sorted(found.items()):
    candidates = [{'file': f, **info[f]} for f in fs if f in info]
    out[ing] = {'search': searches[ing], 'candidates': candidates, 'photo': candidates[0] if candidates else None}
json.dump(out, open('tools/ingredient_media.json', 'w'), indent=1, ensure_ascii=False)
print(sum(1 for v in out.values() if v['photo']), 'of', len(out), 'with a Commons photo;', sum(1 for v in out.values() if v.get('missing')), 'articles missing')
