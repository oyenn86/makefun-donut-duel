#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — make.fun entry.

Writes the winning donut recipe to /output/entry.txt (no trailing newline:
the sealed gate counts characters) and prints it to stdout.
Python 3 stdlib only.
"""

from pathlib import Path

ENTRY = (
    "Brown-Butter Cinnamon Donuts (makes 12). "
    "Dough: 320g plain flour, 7g instant yeast, 50g sugar, 1 tsp salt, "
    "120ml warm milk, 1 egg, 40g brown butter, 1 tsp cinnamon. "
    "Glaze: 120g icing sugar, 2 tbsp milk, 1/2 tsp vanilla, 1 tsp cinnamon. "
    "Mix flour, yeast, sugar, salt and cinnamon. "
    "Add milk, egg and brown butter; knead 8 minutes until smooth. "
    "Cover and prove 60 minutes until doubled. "
    "Roll to 1.5cm, cut 12 rings, rest 20 minutes. "
    "Fry at 175C, 60 seconds each side, until golden. Drain 2 minutes. "
    "Whisk glaze until smooth, dip each donut, rest 5 minutes to set."
)


def main() -> None:
    # Sealed gate: /output/entry.txt must be UTF-8, 1-1000 chars, not blank.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
