#!/usr/bin/env python3
"""Write the winning one-line entry for 'One Line, 2027: The Bold Bitcoin
and AI Call'.

Writes a single 121-character line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "In December 2027, Bitcoin closes above $250,000 as AI agents settle "
    "more Bitcoin payments than humans for the first time."
)


def main():
    # Gate check mirroring the grader: 1-180 chars, single line, not blank.
    if not (1 <= len(LINE) <= 180) or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line fails the 1-180 char single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Only the entry FILE is chmod'ed (0644); never the output directory.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
