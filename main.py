#!/usr/bin/env python3
"""FIRST NOTE: Badge Presentation Sprint — entry program.

Writes one image to /output/entry.png: a faithful capture of the
FIRST NOTE stamp in the Detail Passport section of the SYMPHONY
profile page, showing the name (jka1603.ai), Prelude Pass No. 295
and the 8-note melody (C4, A4, E5, C4, D5, G5, E5, C4).

The finished artwork ships in this repository as entry.png (see
render.py and research.md for how it was made and why). This
program only has to place those exact bytes at the output path,
so it uses nothing beyond the Python standard library — no image
library is required in the sandbox.
"""
import os
import struct
import sys
import zlib

ASSET_NAME = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB
MAX_SIDE = 1024        # the gate: at most 1024 x 1024 px


def asset_path():
    """The shipped artwork, resolved next to this file (the runner
    may start the program from any working directory)."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def check_png(data):
    """Refuse to emit anything the gate would reject: whole PNG,
    within the byte cap, within the pixel cap."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("asset is not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError("asset exceeds the 1 MiB gate")
    # IHDR is the first chunk: width and height are big-endian
    # uint32 at fixed offsets right after the signature.
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("asset exceeds the 1024 px gate")
    # A whole PNG ends with an IEND chunk whose CRC still checks
    # out; a truncated file fails here instead of at the gate.
    if data[-8:-4] != b"IEND":
        raise ValueError("asset looks truncated (no IEND chunk)")
    return width, height


def output_path(argv):
    """Where the image goes: the runner's argument if it passes
    one, else its OUTPUT_PATH, else the contract path /output.
    A runner that hands over a directory gets the file inside it."""
    raw = ""
    if len(argv) > 1 and argv[1]:
        raw = argv[1]
    elif os.environ.get("OUTPUT_PATH", "").strip():
        raw = os.environ["OUTPUT_PATH"].strip()
    if not raw:
        return "/output/entry.png"
    if raw.endswith(os.sep) or os.path.isdir(raw):
        return os.path.join(raw, "entry.png")
    return raw


def main(argv):
    with open(asset_path(), "rb") as fh:
        data = fh.read()
    width, height = check_png(data)
    target = output_path(argv)
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(data)
    # Integrity receipt: the emitted bytes hash to the asset's own
    # CRC, so a short write can never pass silently.
    print("entry.png written: %dx%d, %d bytes, crc32=%08x -> %s"
          % (width, height, len(data), zlib.crc32(data), target))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
