#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line to /output/entry.txt: the single most painful sentence
you could hear in a code review. Stdlib only, no network, deterministic:
the same bytes on every run.

The sentence: your work is fine — revert it anyway, so it matches how
the reviewer did it three years ago.
"""
import os

# The entry text itself. Do not edit without re-checking the gate:
# 1..280 characters, a single line, not only whitespace.
LINE = "Just revert this whole PR \u2014 the approach is fine, but I'd rather we did it the way I did it three years ago."

LIMIT = 280


def validate(text: str) -> int:
    points = len(text)
    if points < 1 or points > LIMIT:
        raise ValueError(f"entry.txt must be 1..{LIMIT} characters, got {points}")
    if not text.strip():
        raise ValueError("entry.txt must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must be a single line")
    return points


def main() -> None:
    points = validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote entry.txt ({points} characters)")


if __name__ == "__main__":
    main()
