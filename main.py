"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single one-line excuse for being late to work to /output/entry.txt.
Gate: UTF-8, 1-120 characters, one line, not only whitespace.
"""

import os

ENTRY = (
    # One concrete detail (the salesman), twist in the last beat,
    # and it sounds like something said straight-faced at the office door.
    "I got stuck in the lift with an insurance salesman, "
    "and he wouldn't let me out until I'd heard his whole pitch."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
