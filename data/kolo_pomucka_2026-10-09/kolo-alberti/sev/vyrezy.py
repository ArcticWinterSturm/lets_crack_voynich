"""
Cuts of the scan of f57v for the seam play: arcs of ring 4 (and of the row over them) unrolled into straight
strips, so that the shapes the notes stand on can be looked at.

  okoli_o.jpg      the two neighbourhoods of the sign o of ring 4 (with the row above)
  sourozenci.jpg   the ten items of the first run of ring 4 (v l r m aiin d 170 c f s y l k) beside the item
                   standing 13 items further (x l r 171 ar o r? y t l s d y)

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import numpy
import sevlib
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from scipy import ndimage

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}
HERE = Path(__file__).parent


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


def labelled(pixels: numpy.ndarray, made, start: float, end: float, zoom: float = 2.0) -> Image.Image:
    """
    The row and ring 4 between two angles, one under the other, with the reading over every item.
    """
    span = (end - start) % 360
    parts = []
    for name in ("prstenec2", "prstenec4"):
        inner, outer = BANDS[name]
        cut = strip(pixels, inner, outer, start, end, zoom)
        cut = cut.resize((int(math.radians(span) * 700 * zoom), cut.height))
        page = Image.new("RGB", (cut.width, cut.height + 24), "white")
        page.paste(cut, (0, 24))
        draw = ImageDraw.Draw(page)
        for item in made.standing(name):
            into = (item.middle - start) % 360
            if into <= span:
                draw.text((into / span * cut.width - 4 * len(item.shown), 4), item.shown, fill="black")
        parts.append(page)
    whole = Image.new("RGB", (max(part.width for part in parts), sum(part.height for part in parts) + 6), "white")
    top = 0
    for part in parts:
        whole.paste(part, (0, top))
        top += part.height + 6
    return whole


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    made = sevlib.wheel()

    cuts = [labelled(pixels, made, 268, 332), labelled(pixels, made, 62, 134)]
    page = Image.new("RGB", (max(cut.width for cut in cuts), sum(cut.height for cut in cuts) + 20), "white")
    top = 0
    for cut in cuts:
        page.paste(cut, (0, top))
        top += cut.height + 20
    page.save(HERE / "okoli_o.jpg", quality=92)
    print("okoli_o.jpg", page.size)

    ring = made.standing("prstenec4")
    inner, outer = BANDS["prstenec4"]
    cells = []
    for at in range(1, 14):
        pair = []
        for item in (ring[at], ring[at + 13]):
            pair.append((item.shown, strip(pixels, inner, outer, item.start - 1.2, item.end + 1.2, 3.0)))
        cells.append(pair)
    wide = max(cut.width for pair in cells for _, cut in pair) + 16
    high = max(cut.height for pair in cells for _, cut in pair) + 30
    page = Image.new("RGB", (wide * len(cells) + 16, high * 2 + 16), "white")
    draw = ImageDraw.Draw(page)
    for column, pair in enumerate(cells):
        for row, (text, cut) in enumerate(pair):
            left, top = 16 + column * wide, 8 + row * high
            draw.text((left, top), text, fill="black")
            page.paste(cut, (left, top + 18))
    page.save(HERE / "sourozenci.jpg", quality=92)
    print("sourozenci.jpg", page.size)


if __name__ == "__main__":
    main()
