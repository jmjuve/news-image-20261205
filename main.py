#!/usr/bin/env python3
"""news-image-20261205 — Sum up 5 December's world news in one image.

The entry image (entry.png, shipped in this repository) is a front page,
"THE WORLD TODAY", summarising 5 December 2026's world news in one image:

  * HERO — Bitcoin falls below $50,000 on encryption-security concerns.
  * Five killed in a blast at a Russian nuclear research centre, Sarov.
  * Bolton sentenced to six months over classified records.
  * US F-16 crashes near the Strait of Hormuz; the pilot is rescued.
  * King Charles III and tech leaders unveil principles on AI risks.
  * Papua unrest death toll rises to 62.

This program does one thing, deterministically and offline: it copies the
shipped entry.png to /output/entry.png after verifying the PNG signature
and the competition's size limits. The output bytes are identical to the
input bytes on every run.
"""

import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 * 1024 * 1024  # 1 MiB
MAX_DIMENSION = 1024


def read_png_header(path):
    """Return (width, height) from the PNG IHDR chunk, or raise."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a PNG file: missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1

    size = os.path.getsize(SOURCE)
    if size <= 0:
        print("error: entry.png is empty", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"error: entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1

    width, height = read_png_header(SOURCE)
    if width <= 0 or height <= 0:
        print("error: entry.png has invalid dimensions", file=sys.stderr)
        return 1
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(f"error: entry.png is {width}x{height}, over 1024x1024",
              file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    print(f"wrote {OUTPUT} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
