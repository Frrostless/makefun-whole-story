#!/usr/bin/env python3
"""One Line, One Whole Story entry: a complete story in a single line.

The brief asks for one line (at most 240 characters) that carries a
whole story: a turn, an ending, and economy. Version 6 (final round):
round 2 put the two-cups version 107th of 3234 at 64.21%. Its weak
point is the absent second person, only implied by the cups. This
version keeps the thirty-year ritual and the breaking day, but lets
the daughter step on stage and complete the turn herself: the ritual
is not broken, it is caught by the next generation. The empty chair
carries the loss, the memorised final line proves the daughter has
been listening all along, and one seated figure closes the story.
"""

STORY = (
    "Every anniversary for thirty years she read his last letter aloud "
    "to the empty chair across from her; on the thirtieth, their "
    "daughter sat in it and finished the final line from memory."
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
