"""
Cuts places of the wheel of f57v out of the scan, straightened: the angle runs to the right (clockwise),
the outer edge of the band is at the top. Each cut is written as cuts/<name>.jpg with its angles on a scale.

Usage: python cut_scan.py NAME INNER OUTER START END [ZOOM]   (radii in points of the scan, angles in degrees)
       python cut_scan.py all                                  (the cuts of the second count)

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file> all
"""

from __future__ import annotations

import sys
import math
import numpy
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"ring1": (1020, 1340), "row": (827, 1020), "ring3": (639, 827), "ring4": (505, 639)}
OUT = Path(__file__).parent / "cuts"
SCALE_ROOM = 22
CUTS = (
    ("r3_kedar", "ring3", 204, 223, 4),
    ("r3_tchor", "ring3", 179, 199, 4),
    ("r3_otey", "ring3", 314, 328, 4),
    ("r3_dkedar", "ring3", 47, 66, 4),
    ("r3_okeeod", "ring3", 6, 22, 4),
    ("r3_lkeeol", "ring3", 30, 48, 4),
    ("r3_eeety", "ring3", 122, 144, 4),
    ("r3_ofchey_shes", "ring3", 327, 355, 4),
    ("r3_chedaiin", "ring3", 100, 122, 4),
    ("r3_deeodal", "ring3", 152, 171, 4),
    ("r3_sh_mark", "ring3", 196, 206, 5),
    ("r3_first_series", "ring3", 327, 449, 2),
    ("r3_second_series", "ring3", 100, 232, 2),
    ("r1_171_copy1", "ring1", 12, 34, 3),
    ("r1_171_copy2", "ring1", 104, 126, 3),
    ("r1_171_copy3", "ring1", 190, 212, 3),
    ("r1_171_copy4", "ring1", 274, 296, 3),
    ("row_171_copy1", "row", 12, 34, 3),
    ("row_171_copy2", "row", 104, 126, 3),
    ("row_171_copy3", "row", 190, 212, 3),
    ("row_171_copy4", "row", 274, 296, 3),
    ("r4_words", "ring4", 158, 272, 2),
    ("r1_daiir", "ring1", 95, 121, 3),
    ("r1_top", "ring1", 306, 372, 2),
)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    scan = numpy.asarray(Image.open(SCAN).convert("RGB"), dtype=numpy.float32)
    if sys.argv[1:] == ["all"]:
        for name, band, start, end, zoom in CUTS:
            write(scan, name, *BANDS[band], start, end, zoom)
        return

    name, inner, outer, start, end = sys.argv[1:6]
    write(scan, name, float(inner), float(outer), float(start), float(end), float(sys.argv[6]) if len(sys.argv) > 6 else 3)


def write(scan: numpy.ndarray, name: str, inner: float, outer: float, start: float, end: float, zoom: float) -> None:
    strip = straightened(scan, inner, outer, start, end, zoom)
    picture = Image.new("RGB", (strip.width, strip.height + SCALE_ROOM), "white")
    picture.paste(strip, (0, SCALE_ROOM))
    draw = ImageDraw.Draw(picture)
    per_degree = strip.width / (end - start)
    for degree in range(math.ceil(start), math.floor(end) + 1):
        x = (degree - start) * per_degree
        tall = degree % 5 == 0
        draw.line([(x, SCALE_ROOM - (10 if tall else 4)), (x, SCALE_ROOM)], fill="black")
        if tall:
            draw.text((x + 2, 0), str(degree % 360), fill="black")
    picture.save(OUT / f"{name}.jpg", quality=92)
    print(f"{name}: band {inner:g}-{outer:g}, {start:g} to {end:g} degrees, {picture.width}x{picture.height}")


def straightened(scan: numpy.ndarray, inner: float, outer: float, start: float, end: float, zoom: float) -> Image.Image:
    middle = (inner + outer) / 2
    width = int((end - start) * math.pi / 180 * middle * zoom)
    height = int((outer - inner) * zoom)
    angles = numpy.radians(start + (numpy.arange(width) + 0.5) / width * (end - start))
    radii = outer - (numpy.arange(height) + 0.5) / zoom
    xs = CENTRE[0] + radii[:, None] * numpy.sin(angles)[None, :]
    ys = CENTRE[1] - radii[:, None] * numpy.cos(angles)[None, :]
    x0 = numpy.clip(numpy.floor(xs).astype(int), 0, scan.shape[1] - 2)
    y0 = numpy.clip(numpy.floor(ys).astype(int), 0, scan.shape[0] - 2)
    fx = numpy.clip(xs - x0, 0, 1)[..., None]
    fy = numpy.clip(ys - y0, 0, 1)[..., None]
    top = scan[y0, x0] * (1 - fx) + scan[y0, x0 + 1] * fx
    bottom = scan[y0 + 1, x0] * (1 - fx) + scan[y0 + 1, x0 + 1] * fx
    return Image.fromarray(numpy.clip(top * (1 - fy) + bottom * fy, 0, 255).astype(numpy.uint8))


if __name__ == "__main__":
    main()
