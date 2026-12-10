#!/usr/bin/env python3
"""One Line, One Whole Story entry: a complete story in a single line.

The brief asks for one line (at most 240 characters) that carries a
whole story: a turn, an ending, and economy. Version 4: the garden
she tended for someone else, and the one that stopped needing her.
"""

STORY = (
    "She watered her neighbor's garden all summer while he was away, and "
    "by autumn her own neglected garden had learned to grow without her."
)


def main() -> None:
    assert 1 <= len(STORY) <= 240, len(STORY)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
