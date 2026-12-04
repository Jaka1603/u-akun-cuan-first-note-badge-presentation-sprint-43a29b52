#!/usr/bin/env python3
"""FIRST NOTE — Badge Presentation Sprint entry program.

Ships the SYMPHONY Detail Passport artwork for jka1603.ai
(Prelude Pass No. 295) as /output/entry.png.

The artwork (entry.png, rendered offline by render.py) is validated
before it is written out:

* the file must exist and carry the PNG signature,
* the IHDR chunk must be present and parseable,
* the byte size must not exceed 1 MiB,
* width and height must each be at most 1024 pixels.

The output directory is taken from the OUTPUT_DIR environment variable
when set, and defaults to /output. The directory is created when it
does not exist yet. Any validation failure exits non-zero with a clear
message on stderr and writes nothing.
"""

import os
import struct
import sys

MAX_BYTES = 1 * 1024 * 1024          # 1 MiB hard cap from the brief
MAX_DIM = 1024                       # width/height cap from the brief
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "entry.png")


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def read_asset(path):
    if not os.path.isfile(path):
        raise ValueError("asset not found: " + path)
    with open(path, "rb") as fh:
        return fh.read()


def validate_png(data):
    """Return (width, height) for a valid PNG byte string, else raise."""
    if len(data) > MAX_BYTES:
        raise ValueError(
            "entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with a PNG signature")
    # The first chunk after the signature must be IHDR: 4 bytes length,
    # 4 bytes type, then width and height as big-endian uint32.
    if len(data) < 8 + 8 + 8:
        raise ValueError("entry.png is truncated before the IHDR data")
    chunk_type = data[12:16]
    if chunk_type != b"IHDR":
        raise ValueError("first PNG chunk is %r, not IHDR" % chunk_type)
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0:
        raise ValueError("entry.png has a zero dimension")
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(
            "entry.png is %dx%d, over the %d pixel cap"
            % (width, height, MAX_DIM))
    return width, height


def output_path():
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    return out_dir, os.path.join(out_dir, "entry.png")


def main():
    try:
        data = read_asset(ASSET)
        width, height = validate_png(data)
    except (OSError, ValueError) as exc:
        return fail(str(exc))

    out_dir, target = output_path()
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(target, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        return fail("cannot write %s: %s" % (target, exc))

    print("entry.png written: %dx%d, %d bytes -> %s"
          % (width, height, len(data), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
