"""
The left strip of f66r (column of words, column of signs, the beginnings of the lines) cut into pieces with
a ruler: a thin line and the row number of the scan every 50 points, to read heights by eye.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file> [LEFT RIGHT]
"""
from __future__ import annotations
import sys
import listlib
from PIL import Image, ImageDraw

LEFT, RIGHT = 40, 900
PIECES = ((250, 800), (780, 1330), (1310, 1860), (1840, 2390), (2370, 2620))
STEP = 50
SCALE = 1.6


def main() -> None:
    left, right = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (LEFT, RIGHT)
    scan = Image.open(listlib.LEAF_SCAN).convert("RGB")
    for number, (top, bottom) in enumerate(PIECES, 1):
        cut = scan.crop((left, top, right, bottom))
        cut = cut.resize((int(cut.width * SCALE), int(cut.height * SCALE)), Image.LANCZOS)
        draw = ImageDraw.Draw(cut)
        for row in range((top // STEP + 1) * STEP, bottom, STEP):
            at = int((row - top) * SCALE)
            draw.line((0, at, 60, at), fill=(200, 0, 0), width=1)
            draw.line((int((330 - left) * SCALE) - 30, at, int((330 - left) * SCALE) + 110, at), fill=(255, 150, 150), width=1)
            draw.text((2, at - 11), str(row), fill=(200, 0, 0))
        out = listlib.HERE / f"pravitko_{number}.jpg"
        cut.save(out, quality=88)
        print(out, cut.size)


if __name__ == "__main__":
    main()
