#!/usr/bin/env python3
"""Quantum One-Liner Sprint -- writes one funny line to /output/entry.txt.

The line is a fixed, hand-written joke (no randomness, no clock, no
network), so every run produces byte-identical output.
"""

import os

LINE = (
    "My therapist says I need to commit to one state, but every time "
    "I try, someone opens the box and ruins it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
