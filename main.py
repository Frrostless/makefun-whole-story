#!/usr/bin/env python3
"""One Line, One Whole Story entry: a complete story in a single line.

The brief asks for one line (at most 240 characters) that carries a
whole story: a turn, an ending, and economy. Version 2: the voicemail
that broke, and what she had really been keeping.
"""

STORY = (
    "When the voicemail she had kept for six years finally broke, she "
    "realized she had never been saving his words at all, only his laugh."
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
