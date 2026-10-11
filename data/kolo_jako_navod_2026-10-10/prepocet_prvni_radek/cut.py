"""
My own cuts of the scan of f57v: a stretch of the wheel straightened (angle to the right, clockwise; outer
edge on top, so letters stand upright), enlarged. Centre of the wheel at pixel (1728, 1459).
Usage: cut.py NAME START END INNER OUTER [ZOOM]
"""

from __future__ import annotations

import sys
import numpy
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
OUT = Path(__file__).parent / "cuts"
BANDS = {1: (1069, 1180), 2: (871, 971), 3: (677, 783), 4: (514, 601)}


def strip(start: float, end: float, inner: float, outer: float, zoom: float = 3.0, ticks: bool = True) -> Image.Image:
    scan = numpy.asarray(Image.open(SCAN).convert("RGB"), dtype=numpy.float32)
    span = (end - start) % 360 or 360
    middle = (inner + outer) / 2
    width = int(numpy.radians(span) * middle * zoom)
    height = int((outer - inner) * zoom)
    angles = numpy.radians(start + span * numpy.arange(width) / width)
    radii = outer - (outer - inner) * numpy.arange(height) / height
    x = CENTRE[0] + radii[:, None] * numpy.sin(angles)[None, :]
    y = CENTRE[1] - radii[:, None] * numpy.cos(angles)[None, :]
    x0, y0 = numpy.clip(numpy.floor(x).astype(int), 0, scan.shape[1] - 2), numpy.clip(numpy.floor(y).astype(int), 0, scan.shape[0] - 2)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    out = scan[y0, x0] * (1 - fx) * (1 - fy) + scan[y0, x0 + 1] * fx * (1 - fy) + scan[y0 + 1, x0] * (1 - fx) * fy + scan[y0 + 1, x0 + 1] * fx * fy
    outside = (x < 0) | (x >= scan.shape[1] - 1) | (y < 0) | (y >= scan.shape[0] - 1)
    out[outside] = 255
    picture = Image.fromarray(out.clip(0, 255).astype(numpy.uint8))
    if ticks:
        framed = Image.new("RGB", (picture.width, picture.height + 22), "white")
        framed.paste(picture, (0, 22))
        draw = ImageDraw.Draw(framed)
        first = int(numpy.ceil(start))
        for step in range(0, int(span) + 1):
            degree = first + step
            at = (degree - start) % 360 / span * width
            if at >= width:
                continue
            long = degree % 5 == 0
            draw.line((at, 22 - (10 if long else 4), at, 22), fill="black")
            if long:
                draw.text((at + 2, 0), f"{degree % 360}", fill="black")
        picture = framed
    return picture


def main() -> None:
    name, start, end, inner, outer = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    zoom = float(sys.argv[6]) if len(sys.argv) > 6 else 3.0
    OUT.mkdir(exist_ok=True)
    picture = strip(start, end, inner, outer, zoom)
    picture.save(OUT / f"{name}.jpg", quality=92)
    print(name, picture.size)


if __name__ == "__main__":
    main()
