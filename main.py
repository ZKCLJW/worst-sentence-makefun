#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line to /output/entry.txt: the single most painful sentence
you could hear in a code review. Stdlib only, no network, deterministic:
the same bytes on every run.
"""
import os

LINE = "Just revert this whole PR \u2014 the approach is fine, but I'd rather we did it the way I did it three years ago."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
