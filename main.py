"""Santal 33 at the Kitchen Table entry: beginner perfume recipe.

Writes the recipe to /output/entry.txt. The bounty caps the output at
1000 characters, so build_entry() asserts the limit before anything
is written.
"""

import os

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"

RECIPE = """SANTAL 33, KITCHEN TABLE (100 g batch, beginner)
Inspired by the famous notes: sandalwood, cardamom, iris, violet, ambrox, leather, papyrus, cedar.
You need: 85 g perfumer's alcohol + 15 g fragrance oils, a 0.1 g scale, glass bottle, coffee filter.
Oils: sandalwood 5.0 g, cedarwood 3.0 g, cardamom 1.5 g, ambroxan 1.5 g, iris (or orris) 1.2 g, leather accord 1.0 g, papyrus accord 1.0 g, violet leaf 0.8 g.
1. Weigh oils into the bottle, heaviest first. Swirl 1 minute, rest 24 hours so they marry.
2. Add alcohol slowly down the side, shake gently 30 seconds.
3. Seal, label with the date, store cool and dark 3-4 weeks (maceration). Shake every few days; it smells harsh week one, creamy by week four.
4. Filter if cloudy, bottle, rest 1 more week before wearing.
Safety: patch-test on inner elbow, wait 24 hours. Stop if red or itchy. Keep away from eyes, flames, children. Personal use only, not for sale."""


OIL_GRAMS = [5.0, 3.0, 1.5, 1.5, 1.2, 1.0, 1.0, 0.8]  # as listed in RECIPE
ALCOHOL_GRAMS = 85


def build_entry() -> str:
    # Proportions must really make the promised 100 g batch.
    assert abs(sum(OIL_GRAMS) + ALCOHOL_GRAMS - 100) < 1e-9
    assert len(RECIPE) <= MAX_CHARS, f"recipe is {len(RECIPE)} chars, limit {MAX_CHARS}"
    return RECIPE


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    write_entry()
