#!/usr/bin/env python3
"""Write one Yelp-style review line from a game character to /output/entry.txt."""

import os

REVIEW = (
    "\u2605 One star: my hero hoards 99 healing potions, uses none, "
    "and watches me die mid-boss. I am a companion, not a backpack."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
