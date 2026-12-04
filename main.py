"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes the recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset).
"""

import os

ENTRY = """Sunrise Oat-Egg Skillet — the $5 dorm breakfast that actually fills you up.

Serves 1 | 10 minutes | 1 pan | ~32g protein

Ingredients
- 2 eggs
- 1/2 cup rolled oats (40g)
- 1/2 cup Greek yogurt (100g)
- 1 slice bread, torn into pieces
- 1/2 cup frozen mixed veg
- 1 tsp oil, salt, pepper, paprika

Steps
1. Heat oil in a pan over medium heat; tip in the frozen veg and cook 2 min until soft.
2. Stir in the oats and 1/4 cup water; cook 1 min until it thickens.
3. Push everything to one side, crack in the eggs, and scramble gently for 1 min.
4. Fold in the torn bread and cook 1 more min until the eggs just set.
5. Slide onto a plate, spoon the Greek yogurt on top, season, and eat hot.

Protein per serving: about 32g — eggs 12g, Greek yogurt 10g, oats 5g, bread 3g, veg 2g. Cheap, fast, and it keeps you full until lunch.

Tip: swap in spinach or mushrooms, add hot sauce if you like heat. About $1.20 a serving, and only one pan to wash."""


def main():
    # Sanity-check the entry before writing: it must be non-empty and
    # within the contest's 900-1100 character window.
    assert ENTRY.strip(), "entry text is empty"
    assert 900 <= len(ENTRY) <= 1100, f"entry is {len(ENTRY)} chars, want 900-1100"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass  # /output is a root-owned mount in the grader; chmod fails there
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"Wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
