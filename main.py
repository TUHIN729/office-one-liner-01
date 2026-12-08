#!/usr/bin/env python3
"""The Office One-Liner Open — writes one short joke about office life.

The entry program takes no input and needs no network: it writes a single
joke to /output/entry.txt for the judge to read.
"""

import os

JOKE = (
    "The office added a meditation room. It's the old supply closet with "
    "a yoga mat and a sign that says 'please knock \u2014 someone is crying.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
