"""
Cuts of the scan of f57v for the play with the centre: every inscription of the centre turned so that it
reads from left to right, and helpers to cut any stretch of a ring unrolled.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import numpy
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from scipy import ndimage

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
HERE = Path(__file__).parent
BANDS = {"prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}
INK = (
    ("otodaram", ((43, 447), (57, 455), (70.6, 466))),
    ("oparairdly", ((126, 472), (141, 468), (155, 463))),
    ("olkeedal", ((197.5, 398), (212, 392), (225.5, 385))),
    ("otardaly", ((252, 273), (280, 242), (307, 214))),
    ("aralarar", ((57, 122), (58, 230), (58.6, 336))),
    ("okeely", ((133, 117), (135.5, 175), (137.6, 230))),
    ("ocfhor okear", ((219, 84), (223.5, 211), (227, 338))),
    ("arkaldy", ((332, 118), (329, 190), (325.7, 266))),
)


def at(angle: float, radius: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return CENTRE[0] + radius * math.sin(turn), CENTRE[1] - radius * math.cos(turn)


def turned(scan: Image.Image, ink: tuple[tuple[float, float], ...], half: float = 80, room: float = 50, zoom: float = 3.0) -> Image.Image:
    """
    The inscription cut out and turned so that the line from its first to its last point of ink runs to the right.
    """
    (x1, y1), (x3, y3) = at(*ink[0]), at(*ink[-1])
    mx, my = (x1 + x3) / 2, (y1 + y3) / 2
    length = math.hypot(x3 - x1, y3 - y1)
    slope = math.degrees(math.atan2(y3 - y1, x3 - x1))
    side = int(length / 2 + half + room + 40)
    box = scan.crop((int(mx - side), int(my - side), int(mx + side), int(my + side)))
    level = box.rotate(slope, resample=Image.BICUBIC, expand=False)
    wide = length / 2 + room
    cut = level.crop((int(side - wide), int(side - half), int(side + wide), int(side + half)))
    return cut.resize((int(cut.width * zoom), int(cut.height * zoom)), Image.LANCZOS)


def strip(pixels: numpy.ndarray, inner: float, outer: float, start: float, end: float, zoom: float = 2.0) -> Image.Image:
    span = (end - start) % 360
    middle = (inner + outer) / 2
    width = max(8, int(math.radians(span) * middle * zoom))
    height = int((outer - inner) * zoom)
    angles = numpy.radians(start + numpy.linspace(0, span, width))
    radii = numpy.linspace(outer, inner, height)
    x = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    y = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    channels = [ndimage.map_coordinates(pixels[:, :, channel], [y, x], order=1, mode="nearest") for channel in range(3)]
    return Image.fromarray(numpy.stack(channels, axis=-1).astype(numpy.uint8))


def sheet(cuts: list[tuple[str, Image.Image]], path: Path, columns: int = 1) -> None:
    gap, caption = 12, 26
    wide = max(image.width for _, image in cuts) + gap
    high = max(image.height for _, image in cuts) + caption + gap
    rows = math.ceil(len(cuts) / columns)
    page = Image.new("RGB", (wide * columns + gap, high * rows + gap), "white")
    draw = ImageDraw.Draw(page)
    for index, (text, image) in enumerate(cuts):
        left, top = gap + index % columns * wide, gap + index // columns * high
        draw.text((left, top), text, fill="black")
        page.paste(image, (left, top + caption))
    page.save(path, quality=93)
    print(f"{path}: {page.width} x {page.height}, {len(cuts)} cuts")


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    for name, ink in INK:
        cut = turned(scan, ink)
        path = HERE / f"napis_{name.replace(' ', '_')}.jpg"
        cut.save(path, quality=93)
        print(path, cut.size)


if __name__ == "__main__":
    main()
