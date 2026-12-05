#!/usr/bin/env python3
"""World News in One Image - 5 December 2026.

Entrypoint for the make.fun competition news-image-20261205.

The front page image is pre-rendered by render.py (Pillow, local build
tool only) and shipped in this repository as entry.png. This program is
stdlib-only: it copies those exact bytes to the output directory and
verifies the PNG header and dimensions with struct, so it runs in the
grader's sandbox, which has no third-party packages installed.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py

The output directory defaults to "out" when MAKEFUN_OUTPUT_DIR is unset.
Every grader run therefore writes identical bytes: the image is copied
byte for byte and never modified, guaranteeing a deterministic output.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def verify_png(data):
    """Check the PNG signature and IHDR dimensions; raise on mismatch."""
    if len(data) < 33:
        raise ValueError("entry.png is too short to be a PNG file")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    length, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if len(data) > MAX_BYTES:
        raise ValueError(
            "entry.png is %d bytes, over the 1 MiB limit" % len(data)
        )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    verify_png(data)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(data)
    print("wrote %s (%d bytes)" % (out_path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
