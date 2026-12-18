#!/usr/bin/env python3
"""Night Shift Operator mission patch entry.

Copies the bundled artwork to /output/entry.png using only the
Python standard library (no Pillow required in the grader).
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")
EXPECTED = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_size(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("not a PNG file: %s" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SRC):
        print("missing source artwork: %s" % SRC, file=sys.stderr)
        return 1
    size = png_size(SRC)
    if size != EXPECTED:
        print("unexpected size %s, want %s" % (size, EXPECTED), file=sys.stderr)
        return 1
    os.makedirs(DST_DIR, exist_ok=True)
    # Copy via a temp file in the same directory so a crashed run can
    # never leave a truncated entry.png behind for the grader.
    tmp = DST + ".tmp"
    shutil.copyfile(SRC, tmp)
    os.chmod(tmp, 0o644)
    os.replace(tmp, DST)
    os.chmod(DST, 0o644)
    out_size = png_size(DST)
    if out_size != EXPECTED:
        print("output size mismatch: %s" % (out_size,), file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes)" % (DST, out_size[0], out_size[1],
                                         os.path.getsize(DST)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
