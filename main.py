#!/usr/bin/env python3
"""Donut Duel entry: writes one donut recipe to /output/entry.txt."""

RECIPE = """Brown-Butter Vanilla-Glazed Donuts \u2014 makes 12.

DOUGH: 500 g bread flour, 240 ml warm milk (40\u00b0C), 60 g sugar, 7 g instant yeast, 1 egg + 1 yolk, 60 g soft butter, 8 g salt, 1/2 tsp nutmeg.
GLAZE: 150 g icing sugar, 45 ml milk, 1 tsp vanilla extract, 30 g brown butter.

1. Whisk milk, yeast and 1 tsp of the sugar; rest 10 min until foamy.
2. Mix flour, sugar, salt and nutmeg; add the yeast mix, egg and yolk; knead 8 min until smooth.
3. Knead in the butter a spoonful at a time, 5 min more, until shiny and elastic.
4. Cover and rise 60-90 min until doubled in size.
5. Roll 1.5 cm thick; cut 12 rings (8 cm cutter, 3 cm hole). Rest 30 min until puffy.
6. Fry in 5 cm oil at 175\u00b0C, 3 at a time, 60-75 seconds a side, until deep golden; drain 2 min.
7. Brown the butter 3-4 min until nutty; whisk into the glaze until smooth; dip the warm donuts and let set 10 min.

Total: about 2 1/2 hours, mostly rising. Best eaten the same day.
"""

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Self-check the competition gate: UTF-8, 1-1000 chars, not only whitespace.
    raw = RECIPE.encode("utf-8")
    assert 1 <= len(RECIPE) <= 1000, f"entry length {len(RECIPE)} outside 1-1000"
    assert RECIPE.strip(), "entry is only whitespace"
    print(f"wrote /output/entry.txt: {len(RECIPE)} chars, {len(raw)} bytes")


if __name__ == "__main__":
    main()
