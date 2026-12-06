#!/usr/bin/env python3
"""News-image entry for Saturday 5 December 2026.

The day's picture (entry.png, 1024x1024) is drawn beforehand by
build_image.py from the day's reporting; this program only hands it in.
Standard library only, no network, and it writes the same bytes on every
run, so the grader's two runs agree.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height read from a PNG file's IHDR chunk, else None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"main.py: {src} is missing, nothing to hand in",
              file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    dims = png_size(dst)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("entry.png is not a PNG file")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            f"entry.png is {dims[0]}x{dims[1]} (max {MAX_SIDE}x{MAX_SIDE})")
    if problems:
        for problem in problems:
            print(f"main.py: {problem}", file=sys.stderr)
        raise SystemExit(1)
    else:
        print(f"main.py: wrote {dst} ({size} bytes, {dims[0]}x{dims[1]})")


if __name__ == "__main__":
    main()
