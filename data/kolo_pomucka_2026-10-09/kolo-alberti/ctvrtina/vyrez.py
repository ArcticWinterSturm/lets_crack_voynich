"""
Cuts of the scan of f57v: an arc of a ring unrolled into a straight strip (angle runs to the right, the
outer edge of the ring is up, so the writing stands upright), and sheets of such strips with a caption.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file> SHEET
"""
from __future__ import annotations
import sys
import math
import numpy
import kolo
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from scipy import ndimage

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}
HERE = Path(__file__).parent
ZOOM = 2.0
MARGIN = 1.5


def strip(pixels: numpy.ndarray, inner: float, outer: float, start: float, end: float, zoom: float = ZOOM) -> Image.Image:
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


def sheet(cuts: list[tuple[str, Image.Image]], path: Path, columns: int = 4) -> None:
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
    page.save(path, quality=92)
    print(f"{path}: {page.width} x {page.height}, {len(cuts)} cuts")


def items(wheel, ring: str, wanted: set[str]) -> list[tuple[str, float, float]]:
    return [(item.shown, item.start, item.end) for item in wheel.standing(ring) if item.text in wanted]


def gallows_sheet(pixels: numpy.ndarray) -> None:
    wheel = kolo.build()
    cuts = []
    for ring, wanted in (
        (kolo.ROW, {"f", "p"}),
        (kolo.OUTER, {"soefchees", "defo", "f", "ofol", "pchchy", "opaiin"}),
        (kolo.THIRD, {"ofchey", "yf"}),
        (kolo.INNER, {"f"}),
    ):
        inner, outer = BANDS[ring]
        for text, start, end in items(wheel, ring, wanted):
            quarter = kolo.quarter_of(wheel, (start + (end - start) % 360 / 2) % 360)
            cuts.append((f"{ring[-1]}: {text} Q{quarter} {start:.0f}-{end:.0f}", strip(pixels, inner, outer, start - MARGIN, end + MARGIN)))
    sheet(cuts, HERE / "arch_f_p.jpg", columns=4)


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    print("scan", pixels.shape)
    which = sys.argv[1] if len(sys.argv) > 1 else "gallows"
    if which == "gallows":
        gallows_sheet(pixels)


if __name__ == "__main__":
    main()
