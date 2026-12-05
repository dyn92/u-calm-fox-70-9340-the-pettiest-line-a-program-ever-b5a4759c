#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (<=140 characters) naming the pettiest thing a piece
of software has ever done to a person, to /output/entry.txt.

Pure Python standard library, deterministic, no network, no input.
"""

import os
import sys

LINE = (
    "The update rebooted my laptop at 3 a.m. to install a feature "
    "that asks if I want to reboot my laptop."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
