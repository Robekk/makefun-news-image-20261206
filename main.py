#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

The repository holds the finished front page for Sunday 6 December 2026
(entry.png). This program copies those exact bytes to the output
directory as entry.png, so the file the judge sees is byte-identical
on every run and needs no network access.

Output directory resolution, in order:
  1. MAKEFUN_OUTPUT_DIR environment variable
  2. OUTPUT_DIR environment variable
  3. /output
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir() -> str:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"entry.png not found next to main.py: {SOURCE}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # The gate reads exactly the bytes in the file, so fail loudly if the
    # copy did not land whole rather than letting a truncated image judge.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print(f"copy size mismatch: {dest}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
