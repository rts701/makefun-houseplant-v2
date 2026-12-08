#!/usr/bin/env python3
"""make.fun entry: the one-line review my houseplant would leave about me.

The whole program does one small job: take the plant's verdict, a single
line of text, and save it as entry.txt where the harness expects it.
"""
import os
from pathlib import Path

REVIEW = "He waters me when he remembers I exist, talks to me daily, and calls it thriving. I call it a hostage situation with compliments."


def save_review(text, folder):
    """Write the review into folder/entry.txt and set its permissions."""
    # The bounty gate: one line, 1-199 characters, nothing but the line.
    assert 1 <= len(text) <= 199, "review must be 1-199 characters"
    assert text.strip(), "review must not be whitespace only"
    assert "\n" not in text, "review must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    save_review(REVIEW, out_folder)


if __name__ == "__main__":
    main()
