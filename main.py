#!/usr/bin/env python3
"""One line, one joke: write the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

entry.txt beside this file is the single source of truth for the text. The
output is written without a trailing newline: exactly one line, fewest bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        source = fh.read()

    # One line, always: fold any stray line breaks away before writing.
    line = " ".join(source.split())
    assert 0 < len(line) <= 200, "gate: 1-200 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
