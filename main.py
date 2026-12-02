#!/usr/bin/env python3
"""Midnight Honey-Chilli Toast — make.fun entry.

Writes one short toast recipe (one slice of bread, four ordinary pantry
ingredients) to /output/entry.txt. Python 3, no dependencies.
"""

import os

RECIPE = """Midnight Honey-Chilli Toast - 5 minutes, one pan

1 thick slice of white bread; 1 tbsp salted butter; 1 tbsp honey; a pinch of flaky sea salt; a pinch of chilli flakes.

Melt the butter in a pan over medium heat. Fry the bread in it, 2 minutes a side, until deep golden with crackling edges - frying, not toasting, is the trick. Lift onto a plate and drizzle the honey over the hot toast so it pools into the crumb. Scatter the salt and chilli. Eat at once, standing in the kitchen: buttery, sticky-sweet, salty, with a slow warm kick - the midnight snack that tastes like a secret."""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
    assert 1 <= len(RECIPE) <= 600, f"recipe is {len(RECIPE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
