#!/usr/bin/env python3
"""One line spoken by the Christmas tree itself on Christmas morning.

Writes the line to /output/entry.txt (the competition gate) and also
prints it to stdout, exactly one line, nothing else.
"""

import os

LINE = (
    "I've held your crooked star since December 1st, nobody refilled "
    "my water all week, and my Christmas present is an empty bowl "
    "and a cat asleep in my branches."
)


def main() -> None:
    text = LINE.strip()
    assert len(text) <= 200, f"line is {len(text)} chars, over the 200 limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
