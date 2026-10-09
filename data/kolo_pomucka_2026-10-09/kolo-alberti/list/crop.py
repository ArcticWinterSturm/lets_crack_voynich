"""
Cut a piece out of a scan and save it enlarged into this folder.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> SCAN NAME X0 Y0 X1 Y1 [SCALE]
Coordinates are pixels of the scan; with SCALE the cut is resized (default 1).
"""
from __future__ import annotations
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent


def main() -> None:
    scan, name, *box = sys.argv[1:]
    scale = float(box[4]) if len(box) > 4 else 1.0
    left, top, right, bottom = (int(float(value)) for value in box[:4])
    image = Image.open(scan)
    print("scan size", image.size)
    right, bottom = min(right, image.width), min(bottom, image.height)
    cut = image.crop((max(left, 0), max(top, 0), right, bottom))
    if scale != 1.0:
        cut = cut.resize((int(cut.width * scale), int(cut.height * scale)), Image.LANCZOS)
    out = HERE / f"{name}.jpg"
    cut.convert("RGB").save(out, quality=90)
    print(out, cut.size)


if __name__ == "__main__":
    main()
