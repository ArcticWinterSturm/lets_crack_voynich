"""
Cut a piece of a scan and save it small: python crop.py <scan> <out> [left top right bottom] [width]

Run from data/: uv run --project .. python <this file> ...
"""

from __future__ import annotations

import sys
from PIL import Image

Image.MAX_IMAGE_PIXELS = None


def main() -> None:
    scan, out = sys.argv[1], sys.argv[2]
    picture = Image.open(scan)
    print("size", picture.size)
    if len(sys.argv) >= 7:
        picture = picture.crop(tuple(int(value) for value in sys.argv[3:7]))
    width = int(sys.argv[7]) if len(sys.argv) > 7 else 1500
    if picture.width > width:
        picture = picture.resize((width, round(picture.height * width / picture.width)))
    picture.convert("RGB").save(out, quality=80)
    print("saved", picture.size)


if __name__ == "__main__":
    main()
