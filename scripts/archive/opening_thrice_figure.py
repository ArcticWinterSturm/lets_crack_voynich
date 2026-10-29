"""
The opening of ring 3 of the wheel of f57v and the two paragraphs of the book that open with the same three
words, cut from the scans one under the other (images/teorie/zacatek_trikrat.jpg).

Question  Ring 3 begins daiin otey ofchey after its start bar. Line f66r.50 opens a paragraph with pdaiin oteedy
          opchedy and line f86v5.7 with pdaiin qoteedy opchey. How do the three writings look next to each other?
Picture   Three strips: the band of ring 3 from its start bar to the end of its fourth word, straightened (the
          angle runs to the right, the outer edge is at the top); the start of line f66r.50; the start of line
          f86v5.7. The lines are cut by their boxes in data/line_boxes, widened upwards for the tall signs of
          a first line. Over every strip stand its place, the hand by the transliteration and the reading of
          its first words.
Run       The reading of every strip as the transliteration and the project's reading of the wheel have it.

A look, no measure and no null. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/opening_thrice_figure.py > opening_thrice_figure_run.txt
"""

from __future__ import annotations

import json
import math
import numpy as np
import label_pages
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from theory_page_figures import MONO
from theory_page_figures import WORD_INK
from f57v_pair_shapes_figure import BANDS

PICTURE = Path("../images/teorie/zacatek_trikrat.jpg")
WHEEL = Path("scans/f57v.jpg")
BOXES = Path("line_boxes")
RING = "prstenec3"
RING_WORDS = 4
MARGIN = 2.5
LINES = (("f66r.50", "f66r.json", "f66r"), ("f86v5.7", "c_86v_part_part_of_85_86_foldout.json", "f86v5"))
SHARE = 0.47
RISE = 46
SINK = 14
WIDTH = 1500
LETTERS = 30
PAD = 24
GAP = 18
PLACE_INK = "#333333"


def main() -> None:
    strips = [ring_strip()] + [line_strip(*line) for line in LINES]
    letters = ImageFont.truetype(MONO, LETTERS)
    row = LETTERS + GAP
    tall = sum(row + strip.height + GAP for _, _, strip in strips) + PAD
    sheet = Image.new("RGB", (WIDTH + 2 * PAD, tall), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    top = PAD // 2
    for place, read, strip in strips:
        pen.text((PAD, top), place, font=letters, fill=PLACE_INK)
        pen.text((PAD + pen.textlength(place + "  ", font=letters), top), read, font=letters, fill=WORD_INK)
        sheet.paste(strip, (PAD, top + row))
        top += row + strip.height + GAP
        print(f"{place} {read}")

    sheet.save(PICTURE, quality=90)
    print(f"\npicture {PICTURE.name}: {sheet.width} x {sheet.height}")


def ring_strip() -> tuple[str, str, Image.Image]:
    """
    The band of ring 3 from just before its first word to just after its fourth, straightened.
    """
    items = virtual.Wheel(reading.joined(turntable.ring_items())).standing(RING)[:RING_WORDS]
    scan = np.asarray(Image.open(WHEEL).convert("RGB"))
    outer, inner = BANDS[RING]
    start = items[0].start - MARGIN
    span = (items[-1].end - items[0].start) % 360 + 2 * MARGIN
    wide = round(math.radians(span) * (outer + inner) / 2)
    angle = np.radians(start + span * (np.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - np.arange(outer - inner) - 0.5)[:, None]
    across = np.clip(np.rint(turntable.CENTRE[0] + radius * np.sin(angle)).astype(int), 0, scan.shape[1] - 1)
    down = np.clip(np.rint(turntable.CENTRE[1] - radius * np.cos(angle)).astype(int), 0, scan.shape[0] - 1)
    return "f57v, 3. prstenec od čáry, ruka 1:", " ".join(item.shown for item in items), fitted(Image.fromarray(scan[down, across]))


def line_strip(locus: str, boxes: str, page: str) -> tuple[str, str, Image.Image]:
    """
    The left part of a line of text, cut from its scan by the box of the line.
    """
    found = json.loads((BOXES / boxes).read_text())
    line = next(line for sheet in found["pages"] if sheet["page"] == page for line in sheet["lines"] if line["locus"] == locus)
    points = [point for polygon in line["polygons"] for point in polygon]
    left = min(across for across, _ in points)
    right = left + round((max(across for across, _ in points) - left) * SHARE)
    inside = [down for across, down in points if across <= right]
    scan = Image.open(Path("scans") / found["scan"]).convert("RGB")
    leaf = label_pages.read()[page]
    written = next(row for row in leaf.lines if row.locus == locus)
    return f"{locus}, ruka {leaf.hand}:", " ".join("".join(word) for word in written.words[:RING_WORDS]), fitted(scan.crop((left - 20, min(inside) - RISE, right, max(inside) + SINK)))


def fitted(strip: Image.Image) -> Image.Image:
    return strip.resize((WIDTH, round(strip.height * WIDTH / strip.width)), Image.LANCZOS)


if __name__ == "__main__":
    main()
