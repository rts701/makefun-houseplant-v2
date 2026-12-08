#!/usr/bin/env python3
"""Entry for make.fun: Your Houseplant's One-Line Review of You.

Writes the single line to /output/entry.txt.
"""
import os

ENTRY = "He waters me when he remembers I exist, talks to me daily, and calls it thriving. I call it a hostage situation with compliments."


def main():
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
