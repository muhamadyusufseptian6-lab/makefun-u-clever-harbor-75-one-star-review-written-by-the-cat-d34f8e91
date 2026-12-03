#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup to /output/entry.txt.

Usage: python3 main.py [output_dir]
  output_dir defaults to $OUTPUT_DIR, else /output.
"""
import os
import sys

ENTRY = (
    "One star. My human types 47 words a minute, zero of them 'treats.' "
    "I deleted his report with my butt. He called it a typo."
)
# Kit gate: /output/entry.txt must be UTF-8 text of 1-130 characters.
# This line is 122 characters, 25 words -- comfortably inside the gate.
MIN_CHARS = 1
MAX_CHARS = 130


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
