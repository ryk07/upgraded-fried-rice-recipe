#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried-rice recipe (1-1000 chars) to /output/entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

RECIPE = (
    "SMOKY CRISPY-EDGE FRIED RICE - yesterday's rice in 10 minutes.\n"
    "Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp kecap manis, 1 tsp oyster "
    "sauce, 1 tsp sesame oil, 1/2 tsp sugar.\n"
    "Need: 2 cups cold day-old rice, 2 eggs, 150 g diced chicken "
    "thigh, 1/2 cup peas and carrots, 3 garlic cloves, 1 shallot, 2 spring "
    "onions, 1 tsp ginger, 1 chilli, 2 tbsp oil.\n"
    "1. Max heat, wok smoking. Oil in, swirl 10 sec.\n"
    "2. Eggs in, scramble 30 sec, scoop out.\n"
    "3. Chicken in, sear 2 min.\n"
    "4. Garlic, shallot, ginger, chilli in, 30 sec till fragrant.\n"
    "5. Rice in, break clumps, toss 2 min. Sauce round the pan's edge, not "
    "on the rice.\n"
    "6. Press flat, untouched 90 sec: bottom crisps golden - wok hei at home.\n"
    "7. Peas, carrots, eggs, spring onions in, toss 1 min.\n"
    "Variations: (1) Breakfast: spam, kimchi, fried egg on top. "
    "(2) Veggie: mushrooms, edamame, lime.\n"
    "Tips: (1) Cold day-old rice only. "
    "(2) Pan screaming hot, never crowded. "
    "(3) Sauce on hot metal, never pooled on rice, so grains stay separate, "
    "smoky, never soggy."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
