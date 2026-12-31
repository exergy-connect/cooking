# Exergy ∞ Cooking

A sourced collection of recipes from many cuisines and periods, modelled with [xFrame](https://github.com/exergy-connect/xFrame.ai) and browsed in a Continuous UI adapted from [Exergy ∞ Physics](https://github.com/exergy-connect/physics). It is the content for a future micro-root application.

The site is at https://exergy-connect.github.io/cooking/; its files are in `docs/`. Locally, open `docs/continuous.html` (or `docs/index.html`) in a modern browser. It needs no build step: published, it reads the recipes from `docs/data/`, which the workflow writes, and in a checkout it falls back to `xframe/output/`. Dish photos and the backdrop load from Wikimedia Commons.

## What is in it

- **43 recipes** from 24 cuisines, from an Old Babylonian stew (c. 1730 BCE) and a Roman cake from Cato to 20th-century dishes such as carbonara and butter chicken, and four drinks. Three are reconstructions from ancient or medieval texts.
- **Provenance**: whose recipe each one is. 32 are this collection's own; 10 are adapted from [Cooking With Wine Blog](https://cookingwithwineblog.com/) by Angela and Mark, with ingredients converted to metric, the method in this collection's words and a link to the original on every recipe.
- **Origin and dates** for each recipe: place, earliest dated record or attribution, how firm the date is (exact, decade, century, approximate, legend or unknown), whether the origin is disputed, the historical text it first appears in, and an optional origin story from the contributor.
- **Translations**: every recipe, ingredient and cuisine in Italian and Spanish, used for display and for reading aloud.
- **Contributions**: who added or changed a recipe and on what date; contributors are anonymous unless they ask to be named.
- **Sources**: 86 references. Each recipe cites its Wikipedia article and any other article read for it. Historical cookbooks and texts known only through those articles are listed with `verified: false`.
- **Ingredients** (233) by class (vegetables, protein, grains and so on), each with a freely licensed Commons photo where one shows it (229), where it comes from and its story in English, Italian and Spanish, allergens (the 14 EU allergens), animal origin, alcohol, peak months for seasonal produce, and the store sections it is sold in.
- **Stores**: 22 store sections (produce, baking and so on), chains and stores, each store with the aisle of every section checked there. The first is the Kroger on Westheimer in Houston, where the baking aisle is aisle 10.
- **Diets**: 12 filters (vegan, vegetarian, pescatarian, gluten-, dairy-, egg-, nut-, shellfish-, sesame- and soy-free, pork-free, alcohol-free) defined as rules over the ingredients, with kitchen advice for each. Each recipe lists the diets it suits and how to adapt it for others.
- **Portions**: servings, grams per portion and what a portion looks like; prep, cook and resting times; difficulty. The UI rescales the ingredient list for any number of servings.
- **Seasons and occasions**: seasons for each recipe, and 25 occasions from Lunar New Year, Ramadan and Hanukkah to Thanksgiving and a weeknight dinner.
- **Wine pairings** with 23 wine styles, each with the reason it works, plus a drink without alcohol.
- **Photos**: one freely licensed Wikimedia Commons photo per recipe, credited with author and licence.

## Continuous view

The same views as Physics: Timeline (lanes by region, colour by when a dish was first recorded), Orbit (dishes for the same cuisine or occasion, then dishes sharing ingredients), Grid and Spectrum (sortable by date, time, ingredients, portion size or diets), and Map, which crosses two facets such as region and season. Search covers dishes, ingredients, cuisines, occasions and wines, the Diet menu dims everything a diet rules out, and the green heart on a card likes it; the Liked filter shows only the dishes you liked. Likes are kept in your browser (local storage) and go nowhere else. Browser agents can use every control through [WebMCP](https://webmachinelearning.github.io/webmcp/) tools; [AGENTS.md](AGENTS.md#agents-on-the-site-webmcp) lists them. Open a card for the photo, ingredients, method, origin, diets, pairings and sources. The **Ingredients** button browses every ingredient by class, with its photo, where it comes from and the recipes that use it; search them, like them with the green heart and share one with a link. Ingredient names in an open recipe lead to the same page.

## Read out

Every open recipe has a **Read out** button that speaks its name, summary, ingredients (for the servings shown) and method, marking each line as it is read. **Pause** holds it where it is and **Continue** carries on from there. Speech runs in the browser with [piper-wasm](https://github.com/exergy-connect/piper-wasm), loaded from https://exergy-connect.github.io/piper-wasm/. Every open recipe has a **Share** button (the share sheet on a phone, **Copy link** on a computer): the link opens the same recipe for someone else with the same language, voice and servings. Its **Shopping list** button shares the ingredients for the servings shown, by store section and in the page's language, in the order of your store's aisles when you pick it in the **Store** menu, as text to send or paste into a notes app. Recipes are in English, Italian or Spanish: the **Language** menu switches them and the browser remembers the choice. A voice reads the recipe in its own language when the recipes have it, so an Italian voice reads the Italian text; choosing a language also picks that language's default voice. The **Voice** menu lists the voices in piper-wasm's catalog ([`voices/voices.json`](https://exergy-connect.github.io/piper-wasm/voices/voices.json)), so a voice added to piper-wasm appears here without a change to this site. Nicci (Piper's US English Nikki Cain voice) is the English default, and the browser remembers the choice. piper-wasm has no Spanish voice yet: until it has one, Spanish recipes are read in English by the voice you choose. The first read downloads the voice (about 30 MB) and needs WebAssembly SIMD.

## Contributing a recipe

Recipes are welcome, one per pull request. Each can carry your own story of the dish, and you are credited as anonymous unless you ask for your name or GitHub handle. [AGENTS.md](AGENTS.md#contributing-a-recipe) has the steps.

## Recipes from one source

A link can show only the recipes of one provenance: add `from=<provenance_id>` to the page's address, for example https://exergy-connect.github.io/cooking/continuous.html?from=cooking-with-wine-blog for the Cooking With Wine Blog recipes, or `?from=exergy-cooking` for this collection's own. The page then builds only those recipes, names the source in its header and offers no control to change it; every link it makes, Share included, keeps the `from`. An unknown provenance shows no recipes. This is a view, not access control: the recipes are all in the published data, and removing `from` from the address shows the whole collection.

## Working on the data

See [AGENTS.md](AGENTS.md) for the layout, the consolidation command and the content rules.

## Credits

Dish photos: each photographer as credited on the open recipe, via Wikimedia Commons. Backdrop: [Romanesco Brassica oleracea](https://commons.wikimedia.org/wiki/File:Romanesco_Brassica_oleracea_Richard_Bartz.jpg) by Richard Bartz, CC BY-SA 2.5. Interaction ideas from Chuanqi Sun's [Continuous UI for Generative Media](https://github.com/chuanqisun/continuous-ui).
