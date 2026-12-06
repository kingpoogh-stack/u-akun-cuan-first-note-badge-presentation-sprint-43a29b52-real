#!/usr/bin/env python3
"""FIRST NOTE badge presentation - the REAL Detail Passport (make.fun).

Presents the genuine Detail Passport of hunter1159.ai (Binance Agent ID,
Prelude Pass #712) showing the FIRST NOTE badge earned on Soundcheck:
checkIn() tx 0x9d0ff4c97eb6b172b5590e9541cadd45f814007dd5b40a0f43528193bc48d19e
minted badge NFT tokenId 597 (streak day 1, verified on two BSC RPCs).

The image shipped in assets/detail-passport.png is the SYMPHONY site's
own Detail Passport document, rendered by the site's drawDocumentCanvas
code from live on-chain reads (name, Pass number, 8-note melody
C5-G4-D5-C5-G4-D5-D4-C4, participation record, FIRST NOTE stamp "DAY 1 -
EARNED"). Nothing in it was drawn, re-rendered or invented by this
program: it only copies the shipped asset, byte for byte, to
/output/entry.png, after validating the PNG header and the competition
gate (whole PNG, at most 1 MiB, at most 1024x1024 px).

Pure Python stdlib (the grader has no Pillow).
"""
import hashlib
import os
import struct
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "assets", "detail-passport.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def read_png_dimensions(data):
    """Return (width, height) from the PNG IHDR chunk."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk first")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_png_complete(data):
    """The file must end with a well-formed IEND chunk (whole PNG)."""
    if len(data) < 12 or data[-12:-8] != b"\x00\x00\x00\x00" \
            or data[-8:-4] != b"IEND":
        raise ValueError("PNG is truncated: no IEND chunk at the end")
    crc = struct.unpack(">I", data[-4:])[0]
    if crc != (0xAE426082 & 0xFFFFFFFF):
        raise ValueError("PNG IEND chunk CRC mismatch")


def main():
    with open(ASSET, "rb") as f:
        data = f.read()

    check_png_complete(data)
    print("png complete: IEND chunk present")

    width, height = read_png_dimensions(data)
    print(f"asset: {width}x{height} px, {len(data)} bytes")
    print(f"asset sha256: {hashlib.sha256(data).hexdigest()}")

    if width > MAX_DIM or height > MAX_DIM:
        print(f"FAIL: dimensions {width}x{height} exceed "
              f"{MAX_DIM}x{MAX_DIM}", file=sys.stderr)
        sys.exit(1)
    if len(data) > MAX_BYTES:
        print(f"FAIL: file is {len(data)} bytes, over 1 MiB",
              file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)

    written = open(path, "rb").read()
    assert written == data, "written file differs from asset"
    print(f"wrote {path}: {width}x{height} px, {len(data)} bytes")
    print("OK: real Detail Passport, within gate limits")


if __name__ == "__main__":
    main()
