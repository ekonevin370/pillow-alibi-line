#!/usr/bin/env python3
"""Write the pillow's alibi entry line to entry.txt."""

import os

ENTRY = "Your Honor, I told him the meeting was a dream — and in that dream he arrived early, got promoted, and looked well-rested."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
