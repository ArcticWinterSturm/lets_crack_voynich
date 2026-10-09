"""
Cuts for the play with the centre of f57v: a sector of the wheel unrolled from the centre to the outer ring on
one scale of angle, so that what stands on one ray stands in one column: ring 1 at the top, then the row,
ring 3, ring 4 and the inscription of the centre at the bottom. A ruler of degrees runs along the top and
thin lines every five degrees.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sys
import math
import numpy
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from scipy import ndimage

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
HERE = Path(__file__).parent
OUTER = 1300
PER_DEGREE = 22.0
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SECTORS = {
    "otodaram": (34, 82, 380),
    "oparairdly": (116, 166, 380),
    "olkeedal": (188, 236, 310),
    "otardaly": (242, 318, 150),
    "aralarar": (40, 76, 90),
    "okeely": (118, 152, 90),
    "ocfhor_okear": (205, 250, 60),
    "arkaldy": (305, 349, 90),
}


def unrolled(pixels: numpy.ndarray, start: float, end: float, inner: float, outer: float = OUTER, per_degree: float = PER_DEGREE) -> Image.Image:
    span = (end - start) % 360
    width = int(span * per_degree)
    height = int(outer - inner)
    angles = numpy.radians(start + numpy.linspace(0, span, width))
    radii = numpy.linspace(outer, inner, height)
    x = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    y = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    channels = [ndimage.map_coordinates(pixels[:, :, channel], [y, x], order=1, mode="nearest") for channel in range(3)]
    return Image.fromarray(numpy.stack(channels, axis=-1).astype(numpy.uint8))


def ruled(image: Image.Image, start: float, end: float, inner: float, per_degree: float = PER_DEGREE, step: int = 5) -> Image.Image:
    top = 34
    page = Image.new("RGB", (image.width, image.height + top), "white")
    page.paste(image, (0, top))
    draw = ImageDraw.Draw(page)
    font = ImageFont.truetype(FONT, 18)
    span = (end - start) % 360
    first = math.ceil(start)
    for degree in range(first, first + int(span) + 1):
        x = (degree - start) * per_degree
        if degree % step == 0:
            draw.line((x, top, x, page.height), fill=(60, 60, 200), width=1)
            draw.text((x + 3, 6), f"{degree % 360}", fill="black", font=font)
        else:
            draw.line((x, top - 8, x, top), fill="black", width=1)
    return page


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    wanted = sys.argv[1:] or list(SECTORS)
    for name in wanted:
        start, end, inner = SECTORS[name]
        cut = ruled(unrolled(pixels, start, end, inner), start, end, inner)
        path = HERE / f"sloupec_{name}.jpg"
        cut.save(path, quality=92)
        print(path, cut.size)


if __name__ == "__main__":
    main()
