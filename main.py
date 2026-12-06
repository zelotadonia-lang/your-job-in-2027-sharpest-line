#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes the tournament-winning one-liner to entry.txt.
"""

import os

ENTRY = "By 2027 the AI writes the bug, writes the fix, writes the postmortem, and you get the 2 a.m. page for all three."

# The entry line above is scored verbatim, so leave it untouched.
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
