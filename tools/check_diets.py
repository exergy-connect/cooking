#!/usr/bin/env python3
"""Check that every recipe's declared diets match the diet rules and its ingredients.

A recipe satisfies a diet when none of its non-optional ingredients has an animal
product or allergen the diet excludes, and, for diets that exclude alcohol, none
contains alcohol. Also checks that each recipe has a photo and at least one source,
and that each translation has one step per recipe step and names only lines
the recipe has.

Usage: python3 tools/check_diets.py [xframe/data]
"""
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "xframe/data")
tables = {}
for path in sorted(root.rglob("*.json")):
    for entity, rows in json.loads(path.read_text(encoding="utf-8")).items():
        tables.setdefault(entity, []).extend(rows)

ingredients = {i["ingredient_id"]: i for i in tables.get("ingredient", [])}
diets = {d["diet_id"]: d for d in tables.get("diet", [])}
problems = []


def satisfies(recipe, diet):
    for line in recipe["ingredients"]:
        if line.get("optional"):
            continue
        ing = ingredients[line["ingredient_id"]]
        if ing["animal_product"] in diet.get("excluded_animal_products", []):
            return False
        if set(ing.get("allergens", [])) & set(diet.get("excluded_allergens", [])):
            return False
        if diet.get("excludes_alcohol") and ing.get("contains_alcohol"):
            return False
    return True


for recipe in tables.get("recipe", []):
    rid = recipe["recipe_id"]
    expected = [d for d in diets if satisfies(recipe, diets[d])]
    declared = recipe.get("diets", [])
    if sorted(expected) != sorted(declared):
        problems.append(f"{rid}: diets should be {expected}, data says {declared}")
    if not recipe.get("images"):
        problems.append(f"{rid}: no photo")
    if not recipe.get("sources"):
        problems.append(f"{rid}: no sources")
    positions = {line["line_key"]["position"] for line in recipe.get("ingredients", [])}
    for tr in recipe.get("translations", []):
        language = tr.get("translation_key", {}).get("language")
        if len(tr.get("steps", [])) != len(recipe.get("steps", [])):
            problems.append(f"{rid}: the {language} translation has {len(tr.get('steps', []))} steps, the recipe {len(recipe.get('steps', []))}")
        for line in tr.get("lines", []):
            if line.get("position") not in positions:
                problems.append(f"{rid}: the {language} translation names ingredient line {line.get('position')}, which the recipe does not have")

for p in problems:
    print(p)
print(f"{len(tables.get('recipe', []))} recipes checked, {len(problems)} problems")
sys.exit(1 if problems else 0)
