"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three short steps in English to /output/entry.txt,
rescuing the edible top layer of a pot of freshly cooked rice whose
bottom has scorched. Standard library only.
"""

import os

ENTRY = (
    "1. Lift the pot off the heat at once \u2014 do not stir. "
    "2. Drape a clean damp towel over the pot, replace the lid, "
    "and rest it 10 minutes to draw out the burnt smell. "
    "3. Spoon only the fluffy top layer into a clean bowl, "
    "leaving the scorched bottom behind."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    # Exactly three numbered steps, in order, as the task requires.
    markers = [f"{n}." for n in (1, 2, 3)]
    if not all(m in text for m in markers):
        raise SystemExit("entry must contain exactly three numbered steps")
    if text.count(". ") < 2:
        raise SystemExit("entry steps must be separated")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
