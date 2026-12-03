#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes the cat's one-star review of its owner's work-from-home setup
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The gate: entry.txt must be UTF-8 text of 1 to 130 characters, not only
whitespace. The program checks that itself before writing, and writes
the review exactly, with no trailing newline.
"""

import os
import sys

REVIEW = (
    "One star. He put a plant where my sunny spot was. "
    "I ate the plant, sat on his keyboard, and joined his meeting. "
    "Promoted."
)


def main() -> int:
    text = REVIEW
    if text != text.strip():
        print("error: review has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: review must be a single line", file=sys.stderr)
        return 1
    # len() counts Unicode code points, which is what the gate counts.
    n = len(text)
    if not 1 <= n <= 130:
        print(f"error: review is {n} characters, gate wants 1-130", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {n} characters ({len(text.split())} words) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
