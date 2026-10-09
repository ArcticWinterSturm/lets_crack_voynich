"""
Opponent's own cuts of the scan of f57v (arcs unrolled into straight strips, outer edge up).

  op_sporny_znak.jpg   the doubted sign of ring 4 (104 to 108.5 degrees) beside the signs 170 of ring 4 and of
                       the row, the twelfth place of the row, and the hooks and the y and c of ring 4
  op_zacatek.jpg       the start of the rings (285 to 325 degrees), rings 4 to 2, with the drawn line

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import numpy
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728.0, 1459.0)
HERE = Path(__file__).parent
INNER = (498, 618)
ROW = (858, 990)
MARGIN = 1.6
CUTS = (
    ("ring 4 DOUBTED 104-108", INNER, 103.95, 108.45),
    ("ring 4 170 (Q1) 0-4", INNER, 359.60, 4.40),
    ("row 170 Q1", ROW, 15.80, 17.80),
    ("row 170 Q2", ROW, 103.65, 108.85),
    ("row 170 Q3", ROW, 194.15, 196.60),
    ("row 170 Q4", ROW, 277.00, 280.10),
    ("row 12th Q1", ROW, 8.85, 11.60),
    ("row 12th Q2", ROW, 98.70, 101.55),
    ("row 12th Q3", ROW, 189.50, 191.85),
    ("row 12th Q4", ROW, 272.20, 274.55),
    ("ring 4 r 321-325", INNER, 321.15, 325.30),
    ("ring 4 r 67-72", INNER, 67.30, 71.80),
    ("ring 4 s 22-26", INNER, 22.45, 26.00),
    ("ring 4 s 135-139", INNER, 135.30, 139.40),
    ("ring 4 s 280-284", INNER, 280.05, 283.85),
    ("ring 4 c 8-12", INNER, 7.70, 12.35),
    ("ring 4 y 111-115", INNER, 111.40, 114.55),
    ("ring 4 o 98-101", INNER, 97.60, 101.20),
)


def strip(pixels: numpy.ndarray, band: tuple[float, float], start: float, end: float, zoom: float) -> Image.Image:
    span = (end - start) % 360
    inner, outer = band
    width = max(8, int(math.radians(span) * (inner + outer) / 2 * zoom))
    height = int((outer - inner) * zoom)
    angles = numpy.radians(start + numpy.linspace(0, span, width))
    radii = numpy.linspace(outer, inner, height)
    x = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    y = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    x0 = numpy.clip(numpy.floor(x).astype(int), 0, pixels.shape[1] - 2)
    y0 = numpy.clip(numpy.floor(y).astype(int), 0, pixels.shape[0] - 2)
    fx = (x - x0)[..., None]
    fy = (y - y0)[..., None]
    sampled = pixels[y0, x0] * (1 - fx) * (1 - fy) + pixels[y0, x0 + 1] * fx * (1 - fy) + pixels[y0 + 1, x0] * (1 - fx) * fy + pixels[y0 + 1, x0 + 1] * fx * fy
    return Image.fromarray(numpy.clip(sampled, 0, 255).astype(numpy.uint8))


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    cuts = [(name, strip(pixels, band, start - MARGIN, end + MARGIN, 5.0)) for name, band, start, end in CUTS]
    columns = 6
    wide = max(cut.width for _, cut in cuts) + 16
    high = max(cut.height for _, cut in cuts) + 30
    rows = -(-len(cuts) // columns)
    page = Image.new("RGB", (wide * columns + 16, high * rows + 10), "white")
    draw = ImageDraw.Draw(page)
    for at, (name, cut) in enumerate(cuts):
        left, top = 16 + at % columns * wide, 6 + at // columns * high
        draw.text((left, top), name, fill="black")
        page.paste(cut, (left, top + 16))
    page.save(HERE / "op_sporny_znak.jpg", quality=92)
    print("op_sporny_znak.jpg", page.size)

    start = strip(pixels, (490, 1010), 285.0, 325.0, 2.0)
    draw = ImageDraw.Draw(start)
    for angle in range(285, 326, 5):
        x = (angle - 285) / 40 * start.width
        draw.line((x, 0, x, 14), fill="red", width=2)
        draw.text((x + 3, 2), str(angle), fill="red")
    start.save(HERE / "op_zacatek.jpg", quality=92)
    print("op_zacatek.jpg", start.size)


if __name__ == "__main__":
    main()
