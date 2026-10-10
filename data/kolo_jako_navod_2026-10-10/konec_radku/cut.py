"""
Cut a rectangle out of a picture and save it, enlarged when asked.

Run: python cut.py SOURCE LEFT TOP RIGHT BOTTOM TARGET [--zoom 2.0]
"""

from __future__ import annotations

import argparse
from PIL import Image
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Cut a rectangle out of a picture.")
    parser.add_argument("source", type=Path)
    parser.add_argument("box", type=int, nargs=4, help="left top right bottom")
    parser.add_argument("target", type=Path)
    parser.add_argument("--zoom", type=float, default=1.0)
    given = parser.parse_args()

    picture = Image.open(given.source)
    print(f"{given.source.name}: {picture.size[0]} x {picture.size[1]}")
    cut = picture.crop(tuple(given.box))
    if given.zoom != 1.0:
        cut = cut.resize((round(cut.size[0] * given.zoom), round(cut.size[1] * given.zoom)), Image.LANCZOS)

    cut.convert("RGB").save(given.target, quality=90)
    print(f"{given.target.name}: {cut.size[0]} x {cut.size[1]}")


if __name__ == "__main__":
    main()
