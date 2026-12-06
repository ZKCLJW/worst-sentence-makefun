#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one line — the worst thing a reviewer can say — to ``entry.txt``
inside the output directory. Deterministic, stdlib only, no network.
"""

import os
import sys

ENTRY_LINE = (
    "Just revert this whole PR \u2014 the approach is fine, but I'd rather "
    "we did it the way I did it three years ago."
)


def validate(line: str) -> None:
    """Check that *line* is a valid single-line entry.

    Raises ValueError unless the line is 1..280 characters, contains no
    newline, and is not only whitespace.
    """
    if not 1 <= len(line) <= 280:
        raise ValueError(
            f"entry must be 1..280 characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> int:
    validate(ENTRY_LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
