"""
Cuts of the scan of f57v for the opponent: the sign of ring 4 under 171 of the second quarter (read y since
8 Oct, the transliteration has [a:?]) beside every other y and a of the wheel, and the signs s and l of ring 4
under 171 of the fourth and first quarter beside the other hooks and l of ring 4.

Every cut is a piece of a ring straightened: the outer edge of the ring is up, the angle runs to the right.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import math
import numpy
import opwheel
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from scipy import ndimage

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}
HERE = Path(__file__).parent
ZOOM = 4.0
PAD = 1.2


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    wheel = opwheel.drawn_wheel()

    def cuts(name: str, wanted: str) -> list[tuple[str, Image.Image]]:
        return [(f"{name[-1]}:{item.shown} {item.start:.0f}", straightened(pixels, name, item.start - PAD, item.end + PAD)) for item in wheel.standing(name) if item.text == wanted]

    sheet(
        [
            cuts("prstenec4", "y") + cuts("prstenec3", "y") + cuts("prstenec1", "y"),
            cuts("prstenec2", "y"),
            cuts("prstenec1", "a") + cuts("prstenec4", "ar") + cuts("prstenec1", "ar") + cuts("prstenec4", "o"),
            cuts("prstenec4", "aiin") + cuts("prstenec4", "dar"),
        ],
        HERE / "op_y_pod_171.jpg",
    )
    sheet(
        [
            cuts("prstenec4", "s") + cuts("prstenec4", "r"),
            cuts("prstenec4", "l"),
            cuts("prstenec3", "l") + cuts("prstenec1", "l") + cuts("prstenec2", "l"),
            cuts("prstenec1", "s") + cuts("prstenec3", "s") + cuts("prstenec1", "r"),
        ],
        HERE / "op_s_l_pod_171.jpg",
    )

    wide = [
        ("ring 4, 100 to 126 degrees: o r? [y] t (under 170 171 y of quarter 2)", straightened(pixels, "prstenec4", 96.0, 126.0)),
        ("ring 4, 276 to 304 degrees: x s l o (under 170 171 y c 172 of quarter 4)", straightened(pixels, "prstenec4", 270.0, 304.0)),
        ("ring 4, 12 to 44 degrees: f s y l (under 170 171 y c of quarter 1)", straightened(pixels, "prstenec4", 12.0, 44.0)),
    ]
    sheet([[one] for one in wide], HERE / "op_pod_171_pasy.jpg")


def straightened(pixels: numpy.ndarray, name: str, start: float, end: float) -> Image.Image:
    inner, outer = BANDS[name]
    span = (end - start) % 360
    width = max(8, int(math.radians(span) * (inner + outer) / 2 * ZOOM))
    height = int((outer - inner) * ZOOM)
    angles = numpy.radians(start + numpy.linspace(0, span, width))
    radii = numpy.linspace(outer, inner, height)
    across = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    down = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    channels = [ndimage.map_coordinates(pixels[:, :, channel], [down, across], order=1, mode="nearest") for channel in range(3)]
    return Image.fromarray(numpy.stack(channels, axis=-1).astype(numpy.uint8))


def sheet(rows: list[list[tuple[str, Image.Image]]], path: Path) -> None:
    gap = 18
    heights = [max(cut.height for _, cut in row) + 26 for row in rows]
    wide = max(sum(cut.width + gap for _, cut in row) for row in rows) + gap
    page = Image.new("RGB", (wide, sum(heights) + gap), "white")
    draw = ImageDraw.Draw(page)
    top = gap // 2
    for row, high in zip(rows, heights):
        left = gap
        for text, cut in row:
            draw.text((left, top), text, fill="black")
            page.paste(cut, (left, top + 16))
            left += cut.width + gap
        top += high
    if page.width > 1900:
        page = page.resize((1900, page.height * 1900 // page.width), Image.LANCZOS)
    page.save(path, quality=90)
    print(path.name, page.size)


if __name__ == "__main__":
    main()
