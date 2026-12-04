"""Write the Fridge Raid Breakfast recipe to entry.txt.

Entry for the make.fun competition "Fridge Raid Breakfast: The $5 Student
Recipe Contest". The recipe text is held as a single literal below and
written verbatim, so the output is deterministic: the same bytes on every
run. Python 3.13 standard library only; no network access.
"""

import os
import sys

RECIPE = """SHAKSHUKA-STYLE POACH: FRIDGE-RAID EGGS
Shakshuka-style poaching sets eggs in spiced tomato sauce, turning fridge basics into breakfast worth waking up for. Serves 1, 10 minutes, one 20 cm pan.
INGREDIENTS: 2 eggs; 200 g chopped tomatoes; 80 g frozen spinach; 100 g Greek yogurt; 30 g feta; 1 slice bread; 40 g onion; 1 garlic clove; 5 ml olive oil; 1/2 tsp smoked paprika; salt, pepper.
1. Heat oil in pan on medium-high 60 seconds until shimmering.
2. Fry onion and garlic 2 minutes until soft.
3. Add tomatoes, paprika, salt; simmer 2 minutes until thick and bubbling.
4. Stir in spinach; cook 1 minute until wilted.
5. Make 2 wells, crack in eggs, cover, cook 3 minutes on medium-low. Shake pan: whites stay still and opaque, yolks wobble. Whites set at 70\u00b0C.
6. Off heat, crumble over feta, dollop on yogurt, rest 1 minute. Toast bread; serve alongside for scooping.
PROTEIN 34 g: eggs 12 + yogurt 10 + feta 4 + bread 4 + spinach 2 + tomatoes 2 = 34 g. Times: 1+2+2+1+3+1 = 10 minutes.
"""


def validate_recipe(text: str) -> None:
    """Gate: the recipe must be valid UTF-8 and 1-1000 characters.

    Raises ValueError with a clear message if the gate fails.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError on invalid content
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe must be 1-1000 characters, got {len(text)}")


def main() -> int:
    validate_recipe(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
