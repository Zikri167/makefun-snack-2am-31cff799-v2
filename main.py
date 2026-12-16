#!/usr/bin/env python3
"""Write the Oreo mug cake recipe to entry.txt."""

from pathlib import Path

TITLE = "Oreo Mug Cake, Molten Top"
INGREDIENTS = "Ingredients: 6 Oreo cookies, 4 tbsp milk, 1 tbsp chocolate chips."
METHOD = (
    "Crush the Oreos in a mug with a fork, stir in the milk until it looks "
    "like thick batter, and scatter the chocolate chips on top. Microwave "
    "60 seconds, until the cake puffs and the chips melt into a glossy cap. "
    "Spoon it up warm: soft cookies-and-cream cake with a molten chocolate "
    "lid, one mug, one minute."
)


OUTPUT_DIR = Path("/output")
ENTRY_NAME = "entry.txt"


def recipe_bytes():
    """Recipe as exact UTF-8 bytes, LF line endings, trailing newline."""
    text = "\n".join((TITLE, INGREDIENTS, METHOD)) + "\n"
    return text.encode("utf-8")


def candidate_paths():
    """Preferred /output location first, then beside this script."""
    yield OUTPUT_DIR / ENTRY_NAME
    yield Path(__file__).resolve().parent / ENTRY_NAME


def write_entry():
    """Write to the first candidate that accepts the bytes.

    Trying the write itself (instead of probing permissions up front)
    covers cases where /output is missing, read-only, or the write
    fails partway for another OS reason.
    """
    payload = recipe_bytes()
    last_error = None
    for path in candidate_paths():
        try:
            path.write_bytes(payload)
        except OSError as exc:
            last_error = exc
            continue
        return path
    raise last_error


def main():
    written = write_entry()
    print(f"wrote {written}")


if __name__ == "__main__":
    main()
