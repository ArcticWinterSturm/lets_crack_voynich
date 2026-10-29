"""
Second count, key vysoky_znak: pieces of the wheel of f57v cut from the scan and straightened, with a ruler of
degrees (0 at the top, clockwise), to read the legs of the tall signs by eye.

unrolled(inner, outer, start, end, zoom) gives the band between two radii from angle start to angle end: the
angle runs to the right, the outer edge is at the top, so the writing stands upright as on the wheel pictures of
the project. A tick stands at every degree, a longer one with its number at every fifth.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file> NAME INNER OUTER START END [ZOOM]
"""

from __future__ import annotations

import sys
import numpy
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"1": (1020, 1340), "2": (827, 1020), "3": (639, 827), "4": (505, 639), "s": (130, 505)}
RULER = 34
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
HERE = Path(__file__).parent


def unrolled(inner: float, outer: float, start: float, end: float, zoom: float = 3.0, scan: Image.Image | None = None, ruler: bool = True) -> Image.Image:
    scan = scan or Image.open(SCAN).convert("RGB")
    pixels = numpy.asarray(scan).astype(numpy.float32)
    span = (end - start) % 360 or 360
    middle = (inner + outer) / 2
    width = int(round(numpy.radians(span) * middle * zoom))
    height = int(round((outer - inner) * zoom))
    angles = numpy.radians(start + span * (numpy.arange(width) + 0.5) / width)
    radii = outer - (outer - inner) * (numpy.arange(height) + 0.5) / height
    xs = CENTRE[0] + radii[:, None] * numpy.sin(angles)[None, :]
    ys = CENTRE[1] - radii[:, None] * numpy.cos(angles)[None, :]
    strip = Image.fromarray(sampled(pixels, xs, ys).astype(numpy.uint8))
    if not ruler:
        return strip

    out = Image.new("RGB", (width, height + RULER), "white")
    out.paste(strip, (0, RULER))
    draw = ImageDraw.Draw(out)
    font = ImageFont.truetype(FONT, 15)
    first = int(numpy.ceil(start))
    for step in range(int(span) + 1):
        degree = first + step
        x = (degree - start) / span * width
        if x > width:
            break
        long = degree % 5 == 0
        draw.line([(x, RULER - (14 if long else 7)), (x, RULER)], fill="black", width=1)
        if long:
            draw.text((x + 2, 0), f"{degree % 360}", fill="black", font=font)
    return out


def sampled(pixels: numpy.ndarray, xs: numpy.ndarray, ys: numpy.ndarray) -> numpy.ndarray:
    """
    Bilinear reading of the scan at the given points; outside the scan white.
    """
    height, width = pixels.shape[:2]
    inside = (xs >= 0) & (xs < width - 1) & (ys >= 0) & (ys < height - 1)
    x0 = numpy.clip(numpy.floor(xs).astype(int), 0, width - 2)
    y0 = numpy.clip(numpy.floor(ys).astype(int), 0, height - 2)
    fx = (xs - x0)[..., None]
    fy = (ys - y0)[..., None]
    top = pixels[y0, x0] * (1 - fx) + pixels[y0, x0 + 1] * fx
    bottom = pixels[y0 + 1, x0] * (1 - fx) + pixels[y0 + 1, x0 + 1] * fx
    out = top * (1 - fy) + bottom * fy
    out[~inside] = 255
    return out


def main() -> None:
    name, inner, outer, start, end = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
    zoom = float(sys.argv[6]) if len(sys.argv) > 6 else 3.0
    if inner in BANDS:
        inner, outer = BANDS[inner]
    picture = unrolled(float(inner), float(outer), start, end, zoom)
    picture.save(HERE / f"{name}.jpg", quality=90)
    print(HERE / f"{name}.jpg", picture.size)


if __name__ == "__main__":
    main()
