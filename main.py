#!/usr/bin/env python3
"""One Line, One Whole Story entry: a complete story in a single line.

The brief asks for one line (at most 240 characters) that carries a
whole story: a turn, an ending, and economy. Version 5: the two cups
she set out for thirty years, and the morning she set out one.
"""

STORY = (
    "For thirty years she set out two cups every morning; the day she "
    "finally set out only one, she drank from both."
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
