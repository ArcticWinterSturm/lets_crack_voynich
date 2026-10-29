"""
The signs of the wheel of f57v that stand under 171 of the row, drawn into the scan with our readings (the
chapter "Kolo je dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 7; RemoteFox,
9. 10. 2026: a line from the s of ring 4 through the centre ends on sh).

Picture   The scan of the wheel with the readings, a ray through each of the four 171 of the row and a band
          over every single sign of rings 1, 3 and 4 that stands under one of them. Beside it the quarters
          with their signs, and the words of the column of f66r that have two of those signs, from different
          quarters, before their lines.

Nothing is measured here; the counts and the checks are in f66r_signs_under_numbers.py.

Run from data/ (written to images/teorie/f57v_pod_171.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_under_171_figure.py > f57v_under_171_figure_run.txt
"""

from __future__ import annotations

import math
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
import theory_page_figures as figures
import f66r_signs_under_numbers as under
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

NUMBER = "171"
PICTURE = "f57v_pod_171.jpg"
PANEL = 800
MARGIN = 16
STEPS = 12
RAY_INK = "#1e88e5"
SIGN_INK = "#d81b60"
NUMBER_INK = "#fb8c00"


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    row = sorted(wheel.standing(virtual.ROW), key=lambda item: (item.middle - along.DRAWN_START) % 360)

    shapes: list[str] = []
    standing: dict[int, list[str]] = {}
    for at, sign in enumerate(row):
        if sign.text != NUMBER:
            continue

        quarter = at // under.QUARTER + 1
        shapes.append(ray(sign.middle))
        shapes.append(band_over(virtual.ROW, sign, NUMBER_INK))
        for name in under.ALL_RINGS:
            for item in wheel.standing(name):
                if under.is_single(item.text) and under.stands_under(item, sign):
                    shapes.append(band_over(name, item, SIGN_INK))
                    standing.setdefault(quarter, []).append(item.shown)
                    print(f"quarter {quarter}\t{virtual.SAID[name]}\t{item.shown}")

    cells = {sign: {place for place in places if place[0] == NUMBER} for sign, places in under.cells_of(wheel, under.ALL_RINGS).items()}
    words = [(block.word, block.signs) for block in decoding.blocks_of_leaf() if under.across(block.signs, cells, None)]
    for word, signs in words:
        print(f"{word}\t{' '.join(signs)}")

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")
    sheet = Image.new("RGB", (square.width + PANEL, square.height), "white")
    sheet.paste(square, (0, 0))
    written(ImageDraw.Draw(sheet), square.width + 36, standing, words)
    sheet.save(figures.FOLDER / PICTURE, quality=88)


def ray(angle: float) -> str:
    (x1, y1), (x2, y2) = point(angle, 0), point(angle, turntable.OUTER - MARGIN)
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RAY_INK}" stroke-width="7" stroke-opacity="0.75"/>'


def band_over(name: str, item: virtual.Standing, ink: str) -> str:
    inner, outer = figures.RING_INK[name]
    span = (item.end - item.start) % 360
    angles = [item.start + span * step / STEPS for step in range(STEPS + 1)]
    outline = [point(angle, outer + MARGIN) for angle in angles] + [point(angle, inner - MARGIN) for angle in reversed(angles)]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in outline)}" fill="{ink}" fill-opacity="0.4" stroke="{ink}" stroke-width="5"/>'


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def written(pen: ImageDraw.ImageDraw, left: int, standing: dict[int, list[str]], words: list[tuple[str, list[str]]]) -> None:
    title, letters = ImageFont.truetype(figures.MONO, 34), ImageFont.truetype(figures.MONO, 30)
    top = 60
    pen.text((left, top), f"Pod znakem {NUMBER} řady stojí", font=title, fill="black")
    top += 70
    for quarter in sorted(standing):
        pen.text((left, top), f"{quarter}. čtvrtina:  {'  '.join(standing[quarter])}", font=letters, fill=SIGN_INK)
        top += 52

    top += 60
    pen.text((left, top), "Slova sloupce f66r, která mají", font=title, fill="black")
    pen.text((left, top + 44), "před řádky dva z těch znaků", font=title, fill="black")
    pen.text((left, top + 88), "z různých čtvrtin", font=title, fill="black")
    top += 158
    for word, signs in words:
        pen.text((left, top), f"{word:<8}{'  '.join(signs)}", font=letters, fill="black")
        top += 52


if __name__ == "__main__":
    main()
