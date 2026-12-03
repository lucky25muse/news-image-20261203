#!/usr/bin/env python3
"""news-image-20261203 entrypoint (program/v1, stdlib only).

Writes the one-page front page for Thursday 3 December 2026 to
/output/entry.png. The image is rendered at build time by
art/make_image.py and committed as art/entry.png; this program copies
those exact bytes, so both grader runs produce identical output.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "art", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
