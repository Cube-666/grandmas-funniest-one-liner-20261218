"""Write Grandma's one-line text to /output/entry.txt.

One line, at most 120 characters: a grandma who has just
discovered, via an accidental like, that her grandchild's
ex is still very much online.
"""

import os

ENTRY_TEXT = (
    "Sweetie, I liked your ex's photo from 2019 by accident, "
    "so I've packed bags for us both. Soup Sunday. Love, Grandma"
)


def main() -> None:
    """Write ENTRY_TEXT deterministically as UTF-8."""
    assert 1 <= len(ENTRY_TEXT) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
