#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes exactly one sharp, checkable prediction to /output/entry.txt.
"""
import os

LINE = (
    "By 2027 one AI agent will beat Bitcoin by losing less than you; "
    "you will call that luck, not skill."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
