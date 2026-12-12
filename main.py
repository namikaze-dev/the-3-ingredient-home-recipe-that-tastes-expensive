"""The 3-Ingredient Home Recipe That Tastes Expensive.

Revised after mock-judging the draft: "tastes like an expensive
restaurant dish" claimed the result without proving it. The final
line keeps exactly three ingredients (gnocchi, butter, sage),
names the one trick with a number on it (don't stir for 3 minutes,
let the butter brown, spoon it over), and prices the transformation:
a $28 trattoria plate from a $4 bag.
"""

import os

ENTRY = (
    "Crisp gnocchi in foaming butter with torn sage: don't stir "
    "for 3 minutes, let the butter brown, spoon it over — a $28 "
    "trattoria plate from a $4 bag."
)

MIN_CHARS = 1
MAX_CHARS = 160
PANTRY_TRIO = ("gnocchi", "butter", "sage")
BROWN_BUTTER_MINUTES = 3


def trio_is_named(text):
    """Return True when every pantry item shows up in the recipe line."""
    lowered = text.lower()
    return all(item in lowered for item in PANTRY_TRIO)


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    if not trio_is_named(ENTRY):
        raise ValueError("recipe line must name gnocchi, butter and sage")
    if f"{BROWN_BUTTER_MINUTES} minutes" not in ENTRY:
        raise ValueError("recipe line must keep the timed no-stir trick")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
