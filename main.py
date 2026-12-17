#!/usr/bin/env python3
"""Write one midnight text from a pillow to /output/entry.txt."""

import os

TEXT = (
    "Midnight check-in: you've folded me in half for extra height. "
    "This isn't origami, it's a workplace injury."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
