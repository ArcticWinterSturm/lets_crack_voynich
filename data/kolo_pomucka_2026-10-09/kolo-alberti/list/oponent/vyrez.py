"""
Cuts pieces out of a scan, enlarges them and saves them into this folder.

Run from data/:
uv run --project .. python <this file> scans/f49v.jpg NAME:X0,Y0,X1,Y1 [NAME:X0,Y0,X1,Y1 ...] [--scale 3]
"""
from __future__ import annotations
import argparse
from PIL import Image
from pathlib import Path

HERE = Path(__file__).parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scan", type=Path)
    parser.add_argument("cuts", nargs="+", help="NAME:X0,Y0,X1,Y1 in pixels of the scan")
    parser.add_argument("--scale", type=float, default=3.0)
    given = parser.parse_args()

    image = Image.open(given.scan)
    for cut in given.cuts:
        name, _, box = cut.partition(":")
        left, top, right, bottom = (int(value) for value in box.split(","))
        piece = image.crop((max(left, 0), max(top, 0), min(right, image.width), min(bottom, image.height)))
        piece = piece.resize((int(piece.width * given.scale), int(piece.height * given.scale)), Image.LANCZOS)
        out = HERE / f"{name}.jpg"
        piece.convert("RGB").save(out, quality=92)
        print(out.name, piece.size)


if __name__ == "__main__":
    main()
