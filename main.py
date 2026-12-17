#!/usr/bin/env python3
"""Writes the smart fridge's 2 AM group-chat line to entry.txt."""

import os

LINE = (
    "2 AM, fourth opening: the eggs have started a betting pool "
    "on whether you actually take anything this time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
