"""
Cuts of the scan of f57v: the sixteenth sign of the row (read c) in the four quarters and the c of ring 4 beside
the real e, ch and sh of the words of the wheel, and the sign 170 of the row and of ring 4. To see whether the
sign the book "does not write" is the curve of e or the half of a bench.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import math
import numpy
import latlib
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from scipy import ndimage

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}
HERE = Path(__file__).parent


def strip(pixels: numpy.ndarray, name: str, start: float, end: float, zoom: float = 3.0) -> Image.Image:
    inner, outer = BANDS[name]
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


def sheet(rows: list[list[tuple[str, Image.Image]]], path: Path) -> None:
    wide = max(cut.width for row in rows for _, cut in row) + 16
    high = max(cut.height for row in rows for _, cut in row) + 30
    page = Image.new("RGB", (wide * max(len(row) for row in rows) + 16, high * len(rows) + 16), "white")
    draw = ImageDraw.Draw(page)
    for at, row in enumerate(rows):
        for column, (text, cut) in enumerate(row):
            left, top = 16 + column * wide, 8 + at * high
            draw.text((left, top), text, fill="black")
            page.paste(cut, (left, top + 18))
    page = page.resize((1900, page.height * 1900 // page.width), Image.LANCZOS)
    page.save(path, quality=88)
    print(path.name, page.size)


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    wheel = latlib.new_wheel()

    def cuts(name: str, wanted: str, pad: float = 1.0) -> list[tuple[str, Image.Image]]:
        return [(f"{name[-1]}: {item.shown} {item.start:.0f}", strip(pixels, name, item.start - pad, item.end + pad)) for item in wheel.standing(name) if item.text == wanted]

    rows = [
        cuts("prstenec2", "c") + cuts("prstenec4", "c"),
        cuts("prstenec1", "okees") + cuts("prstenec3", "shes") + cuts("prstenec3", "eeety"),
        cuts("prstenec3", "chedaiin") + cuts("prstenec1", "pchchy") + cuts("prstenec1", "sh") + cuts("prstenec3", "sh"),
        cuts("prstenec2", "170") + cuts("prstenec4", "170") + cuts("prstenec4", "r?"),
        cuts("prstenec2", "172") + cuts("prstenec3", "172"),
    ]
    sheet(rows, HERE / "b2_arch_c_e.jpg")


if __name__ == "__main__":
    main()
