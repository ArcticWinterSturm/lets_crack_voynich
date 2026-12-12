"""
The single signs of the wheel of f57v under the places of the row, drawn into the scan with our readings:
the picture of the opponent's main point about trial 7 (nine single signs stand under 171, the largest crowd
of the row; under the twelfth place y and o stand on one ray).

Picture   The scan with the readings. A band over every single sign of rings 1, 3 and 4 that stands under a
          sign of the row: those under 171 in one colour, those under the twelfth place in another, the
          rest pale. A ray through each 171 and each twelfth place. Beside it how many single signs stand
          under each place, and the words of the column of f66r with two different signs under 171 and
          under the twelfth place.

Nothing is measured here; the counts are those of crowd.py and clause.py. Written into this folder.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/crowd_figure.py
"""

from __future__ import annotations

import core
import math
import clause
import f57v_reading as reading
import f57v_turntable as turntable
import shuffled_wheel as laid
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

FOLDER = Path(__file__).parent
PICTURE = "hloucek_pod_171.jpg"
INDEX = 13
TWELFTH = 11
PANEL = 860
MARGIN = 16
STEPS = 12
INDEX_INK = "#d81b60"
TWELFTH_INK = "#1e88e5"
OTHER_INK = "#6d6d6d"


def main() -> None:
    row, rings = core.drawn_wheel()
    column = core.column_of_leaf()
    pairs = core.pairs_of(column)
    cells = core.cells_by_place(row, core.singles_of(rings))

    shapes: list[str] = []
    for at, sign in enumerate(row):
        place = at % core.QUARTER
        ink = INDEX_INK if place == INDEX else TWELFTH_INK if place == TWELFTH else OTHER_INK
        if place in (INDEX, TWELFTH):
            shapes.append(ray(core.middle(sign), ink))
        for name in core.RINGS:
            for item in rings[name]:
                if core.under.is_single(item[0]) and core.stands_under(item, sign):
                    shapes.append(band_over(name, item, ink, place in (INDEX, TWELFTH)))

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    items = reading.joined(turntable.ring_items())
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")
    sheet = Image.new("RGB", (square.width + PANEL, square.height), "white")
    sheet.paste(square, (0, 0))
    written(ImageDraw.Draw(sheet), square.width + 36, row, cells, column, pairs)
    sheet.save(FOLDER / PICTURE, quality=88)
    print(f"written {FOLDER / PICTURE}")


def ray(angle: float, ink: str) -> str:
    (x1, y1), (x2, y2) = point(angle, 0), point(angle, turntable.OUTER - MARGIN)
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="6" stroke-opacity="0.6"/>'


def band_over(name: str, item: core.Item, ink: str, strong: bool) -> str:
    inner, outer = figures.RING_INK[name]
    span = (item[2] - item[1]) % 360
    angles = [item[1] + span * step / STEPS for step in range(STEPS + 1)]
    outline = [point(angle, outer + MARGIN) for angle in angles] + [point(angle, inner - MARGIN) for angle in reversed(angles)]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in outline)}" fill="{ink}" fill-opacity="{0.42 if strong else 0.18}" stroke="{ink}" stroke-width="{5 if strong else 2}"/>'


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def written(pen: ImageDraw.ImageDraw, left: int, row: core.Ring, cells: list[core.Cells], column: core.Groups, pairs: list[list[tuple[str, str]]]) -> None:
    title, letters = ImageFont.truetype(figures.MONO, 32), ImageFont.truetype(figures.MONO, 27)
    top = 50
    pen.text((left, top), "Single signs under a place of the row", font=title, fill="black")
    top += 62
    for place, of_place in enumerate(cells):
        ink = INDEX_INK if place == INDEX else TWELFTH_INK if place == TWELFTH else "black"
        size = sum(len(quarters) for quarters in of_place.values())
        standing = " ".join(sign for quarter in range(1, core.QUARTERS + 1) for sign, quarters in sorted(of_place.items()) if quarter in quarters)
        pen.text((left, top), f"{place + 1:>2}. {laid.said(row, place):<5} {size}  {standing}", font=letters, fill=ink)
        top += 42

    top += 46
    for place, ink, said in ((INDEX, INDEX_INK, "Under 171"), (TWELFTH, TWELFTH_INK, "Under the 12th place")):
        different = [word for (word, _), of_word in zip(column, pairs) if clause.fits(of_word, cells[place], "different quarters")]
        same = [word for (word, _), of_word in zip(column, pairs) if clause.fits(of_word, cells[place], "same quarter") and word not in different]
        pen.text((left, top), f"{said}: words of f66r with two", font=title, fill=ink)
        pen.text((left, top + 42), "different signs", font=title, fill=ink)
        pen.text((left, top + 96), f"in different quadrants: {len(different)}", font=letters, fill="black")
        pen.text((left, top + 134), "  " + " ".join(different), font=letters, fill="black")
        pen.text((left, top + 178), f"on one ray only: {len(same)}", font=letters, fill="black")
        pen.text((left, top + 216), "  " + " ".join(same), font=letters, fill="black")
        top += 300


if __name__ == "__main__":
    main()
