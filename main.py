#!/usr/bin/env python3
"""One Line, One Whole Story entry: a complete story in a single line.

The brief asks for one line (at most 240 characters) that carries a
whole story: a turn, an ending, and economy. Version 1: the lighthouse
keeper who finally rests, and the ship that chooses that night.
"""

STORY = (
    "For forty years Tomas lit the lighthouse every night, and on the one "
    "night he sat down to rest, the ship he had waited for came home."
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
