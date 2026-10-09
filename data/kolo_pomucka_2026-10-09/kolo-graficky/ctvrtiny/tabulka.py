"""
The four quarters of the wheel of f57v straightened and laid under each other as four rows of one table:
every place of the row of seventeen gets a column of the same width, so what stands under the same sign of
the row in the four quarters stands in one column.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import kvlib

WIDE = 100
BANDS = {"prstenec1": (1065, 1195), "prstenec2": (865, 990), "prstenec3": (655, 795), "prstenec4": (500, 615)}
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
QUARTER_INKS = ("#e6007e", "#00a651", "#ff8c00", "#00a0c6")
EXTRA = 1


def column_angles(spans: list[tuple[float, float]]) -> np.ndarray:
    """
    The angle of every column of points: each span of angles is stretched over WIDE points.
    """
    out = []
    for low, high in spans:
        span = (high - low) % 360
        out.append(low + span * (np.arange(WIDE) + 0.5) / WIDE)
    return np.concatenate(out)


def strip(pixels: np.ndarray, angles: np.ndarray, inner: float, outer: float, zoom: float) -> Image.Image:
    cx, cy = kvlib.CENTRE
    tall = round((outer - inner) * zoom)
    angle = np.radians(angles)[None, :]
    radius = (outer - (outer - inner) * (np.arange(tall) + 0.5) / tall)[:, None]
    column = np.rint(cx + radius * np.sin(angle)).astype(int)
    line = np.rint(cy - radius * np.cos(angle)).astype(int)
    on_scan = (column >= 0) & (column < pixels.shape[1]) & (line >= 0) & (line < pixels.shape[0])
    band = np.full((tall, angles.size, 3), 255, dtype=np.uint8)
    band[on_scan] = pixels[line[on_scan], column[on_scan]]
    return Image.fromarray(band)


def quarter_spans(cells: list, quarter: int) -> list[tuple[float, float]]:
    """
    The spans of the seventeen places of a quarter, with EXTRA places of the neighbours on both sides.
    """
    first = (quarter - 1) * kvlib.PLACES
    picked = [cells[(first + step) % len(cells)] for step in range(-EXTRA, kvlib.PLACES + EXTRA)]
    return [(low, high) for _, low, high in picked]


def x_of(angle: float, spans: list[tuple[float, float]]) -> float | None:
    for index, (low, high) in enumerate(spans):
        span = (high - low) % 360
        inside = (angle - low) % 360
        if inside <= span:
            return (index + inside / span) * WIDE
    return None


def table(name: str, zoom: float = 1.0, readings: bool = True) -> Image.Image:
    made = kvlib.wheel()
    cells = kvlib.cells(made)
    pixels = np.asarray(Image.open(kvlib.SCAN).convert("RGB"))
    inner, outer = BANDS[name]
    row_inner, row_outer = BANDS["prstenec2"]
    columns = kvlib.PLACES + 2 * EXTRA
    head = 44
    label = 26 if readings else 0
    row_tall = round((row_outer - row_inner) * 0.8)
    band_tall = round((outer - inner) * zoom)
    tall = head + row_tall + 4 * (band_tall + label) + 10
    sheet = Image.new("RGB", (columns * WIDE + 60, tall), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(MONO, 22)
    small = ImageFont.truetype(MONO, 17)
    left = 60
    spans = quarter_spans(cells, 1)
    sheet.paste(strip(pixels, column_angles(spans), row_inner, row_outer, 0.8), (left, head))
    signs = [cells[(step) % len(cells)][0].sign for step in range(-EXTRA, kvlib.PLACES + EXTRA)]
    for index, sign in enumerate(signs):
        number = (index - EXTRA) % kvlib.PLACES + 1
        pen.text((left + (index + 0.5) * WIDE, 14), f"{number}", fill="#666666", font=small, anchor="mm")
        pen.text((left + (index + 0.5) * WIDE, 34), sign if sign != "f" else "f/p", fill="#7b1fa2", font=small, anchor="mm")
    top = head + row_tall
    for quarter in range(1, 5):
        spans = quarter_spans(cells, quarter)
        band = strip(pixels, column_angles(spans), inner, outer, zoom)
        sheet.paste(band, (left, top + label))
        pen.text((8, top + label + band_tall / 2), f"Q{quarter}", fill=QUARTER_INKS[quarter - 1], font=font, anchor="lm")
        if readings:
            for item in made.standing(name):
                start, end = x_of(item.start, spans), x_of(item.end, spans)
                if start is None or end is None or end < start:
                    continue
                pen.text((left + (start + end) / 2, top + label - 4), item.shown, fill="#0b2a8a" if len(item.text) > 2 and not item.text.isdigit() else "#b00000", font=small, anchor="ms")
        top += band_tall + label
    for index in range(columns + 1):
        x = left + index * WIDE
        heavy = index in (EXTRA, columns - EXTRA)
        pen.line((x, head, x, tall - 6), fill="#000000" if heavy else "#9a9a9a", width=2 if heavy else 1)
    return sheet


if __name__ == "__main__":
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        made = table(name)
        made.save(kvlib.HERE / f"tabulka_{name}.jpg", quality=90)
        print(name, made.size)
