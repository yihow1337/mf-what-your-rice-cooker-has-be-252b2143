#!/usr/bin/env python3
"""Write this entry's one-liner to the competition output directory.

Stdlib only, no I/O beyond the two files below, so every run emits the same
bytes. The line itself lives in entry.txt, which is the artifact source.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 140  # the gate: UTF-8 text of 1 to 140 characters, not only space


def load_line() -> str:
    """Return the one-liner, checked against the gate before it ships."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        line = fh.read().strip()
    if not line:
        raise SystemExit("entry.txt is empty or only whitespace")
    if len(line) + 1 > MAX_CHARS:  # +1 for the trailing newline we write
        raise SystemExit("entry.txt is %d characters, over the gate" % len(line))
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    line = load_line()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
