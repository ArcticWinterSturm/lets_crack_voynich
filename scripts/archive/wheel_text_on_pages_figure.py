"""
Where the text of rings 1 and 3 of the wheel of f57v stands again on pages of the book: two pictures.

Question  Ring 3 begins daiin otey ofchey shes, then has the marks o d and the word okeeod. Line f66r.50 opens
          with the same three words: does it go on along the ring? And page f86v6 has three lines that begin
          like the seam of rings 1 and 3: what do they look like next to the wheel?
Pictures  f66r_radek50_po_prstenci3.jpg: the band of ring 3 from its start bar to the marks l o, straightened
          (the angle runs to the right, the outer edge is at the top), the reading of every item over it;
          under it lines f66r.50 and f86v5.7 whole, cut by their boxes in data/line_boxes. Items and words
          that answer each other have one colour (SAME, set by eye); the rest is grey.
          sev_kola_na_f86v6.jpg: the wheel on the scan with its readings round the start bar (the end of
          ring 1, the word written outside, the end and the start of ring 3), and under it the left part of
          lines f86v6.36 to f86v6.42 cut from the scan of the foldout (SHOWN, found by eye; the lines fall
          to the right, so single lines cannot be cut by their boxes). The three lines that begin like the
          wheel have their number in the margin at the height of their first word (STARTS, by eye); over
          the cut stand their first words and the stretch of the wheel each is laid against (SEAM, set by
          eye), like words in one colour.
Run       The reading of every strip with the colour group of every word.

A look, no measure and no null. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/wheel_text_on_pages_figure.py > wheel_text_on_pages_figure_run.txt
"""

from __future__ import annotations

import json
import math
import label_pages
import numpy as np
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from dataclasses import field
from dataclasses import dataclass
from f57v_pair_shapes_figure import BANDS

ALONG = Path("../images/teorie/f66r_radek50_po_prstenci3.jpg")
SEAM_PICTURE = Path("../images/teorie/sev_kola_na_f86v6.jpg")
BOXES = Path("line_boxes")
RING = "prstenec3"
RING_ITEMS = 9
MARGIN = 2.5
WIDTH = figures.STRIP
LETTERS = 28
PAD = 24
GAP = 16
RISE = 46
SINK = 14
GREY = "#8a8a8a"
PLACE_INK = "#333333"
COLOURS = ("#0a2f9c", "#00843d", "#c25e00", "#7b1fa2", "#c00000", "#007a87")
SAME = {"f57v": (1, 2, 3, 4, 5, 5, 6, 0, 0), "f66r.50": (1, 2, 3, 0, 0, 0, 4, 5, 6), "f86v5.7": (1, 2, 3, 0, 0, 0, 0, 0, 0)}
WHOLE = (("f66r.50", "f66r.json", "f66r"), ("f86v5.7", "c_86v_part_part_of_85_86_foldout.json", "f86v5"))
FOLDOUT = Path("scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg")
SHOWN = (5420, 2488, 6350, 3010)
STARTS = {"f86v6.36": 2543, "f86v6.40": 2793, "f86v6.42": 2906}
MARGIN_WIDE = 70
SEAM = (
    ("f86v6.36", (5, 1, 6, 0, 0), (("kolo, šev 1. a 3. prstence:", 0), ("sher", 0), ("saiin", 0), ("dairal", 5), ("daiin", 1), ("otey", 0))),
    ("f86v6.40", (2, 2, 2, 0, 0), (("kolo, konec 3. prstence:", 0), ("daiin", 2), ("aiin", 2), ("otal", 2), ("daro", 0))),
    ("f86v6.42", (0, 6, 6, 6, 0), (("kolo, 1. prstenec:", 0), ("qokar", 6), ("okal", 6), ("okal", 6))),
)
OVERLAID = 3000
SECTOR = (283, 333)
REACH = (650, 1340)


def main() -> None:
    pages = label_pages.read()
    blocks = [ring_block()] + [line_block(pages, locus, boxes, page, SAME[locus]) for locus, boxes, page in WHOLE]
    stacked(blocks).save(ALONG, quality=90)
    print(f"\npicture {ALONG.name}\n")

    blocks = [Block([[("f57v, kolo kolem čáry začátku, sken s přepisem", PLACE_INK)]], wheel_round_the_bar()), foldout_block(pages)]
    stacked(blocks).save(SEAM_PICTURE, quality=90)
    print(f"\npicture {SEAM_PICTURE.name}")


def ring_block() -> Block:
    """
    The band of ring 3 from just before its first item to just after its ninth, straightened, with the
    reading of every item over the middle of the item.
    """
    items = virtual.Wheel(reading.joined(turntable.ring_items())).standing(RING)[:RING_ITEMS]
    first = items[0].start - MARGIN
    span = (items[-1].end - items[0].start) % 360 + 2 * MARGIN
    outer, inner = BANDS[RING]
    pixels = np.asarray(Image.open(turntable.SCAN).convert("RGB"))
    placed = [((item.middle - first) % 360 / span * WIDTH, item.shown, ink(group)) for item, group in zip(items, SAME["f57v"])]
    print("f57v, ring 3 from the bar: " + " ".join(f"{item.shown}({group})" for item, group in zip(items, SAME["f57v"])))
    return Block([[("f57v, 3. prstenec od čáry, ruka 1:", PLACE_INK)]], figures.straightened_strip(pixels, first, span, outer, inner), placed)


def line_block(pages: dict[str, label_pages.Page], locus: str, boxes: str, page: str, groups: tuple[int, ...]) -> Block:
    """
    A line of text cut from its scan by the box of the line, with the reading of its words over it.
    """
    found = json.loads((BOXES / boxes).read_text())
    line = next(line for sheet in found["pages"] if sheet["page"] == page for line in sheet["lines"] if line["locus"] == locus)
    points = [point for polygon in line["polygons"] for point in polygon]
    across = [point[0] for point in points]
    down = [point[1] for point in points]
    cut = Image.open(Path("scans") / found["scan"]).convert("RGB").crop((min(across) - 20, min(down) - RISE, max(across) + 20, max(down) + SINK))
    return Block([written(pages, page, locus, groups)], cut.resize((WIDTH, round(cut.height * WIDTH / cut.width)), Image.LANCZOS))


def foldout_block(pages: dict[str, label_pages.Page]) -> Block:
    """
    The left part of lines f86v6.36 to f86v6.42 on the scan, the numbers of the three lines of SEAM in the
    margin; over it their first words and the stretches of the wheel they are laid against.
    """
    cut = Image.open(FOLDOUT).convert("RGB").crop(SHOWN)
    scale = (WIDTH - MARGIN_WIDE) / cut.width
    picture = Image.new("RGB", (WIDTH, round(cut.height * scale)), "#ffffff")
    picture.paste(cut.resize((WIDTH - MARGIN_WIDE, picture.height), Image.LANCZOS), (MARGIN_WIDE, 0))
    pen = ImageDraw.Draw(picture)
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    lines = []
    for locus, groups, against in SEAM:
        pen.text((MARGIN_WIDE - 10, (STARTS[locus] - SHOWN[1]) * scale), locus.split(".")[1], font=letters, fill=PLACE_INK, anchor="rm")
        lines.append([(text, ink(group)) for text, group in against])
        lines.append(written(pages, "f86v6", locus, groups))
    return Block(lines, picture)


def written(pages: dict[str, label_pages.Page], page: str, locus: str, groups: tuple[int, ...]) -> list[tuple[str, str]]:
    """
    The place of a line and its first words, every word in the colour of its group.
    """
    leaf = pages[page]
    words = ["".join(word) for word in next(row for row in leaf.lines if row.locus == locus).words][: len(groups)]
    print(f"{locus}: " + " ".join(f"{word}({group})" for word, group in zip(words, groups)))
    return [(f"{locus}, ruka {leaf.hand}:", PLACE_INK)] + [(word, ink(group)) for word, group in zip(words, groups)]


def wheel_round_the_bar() -> Image.Image:
    """
    The wheel on the scan with the reading of every item beside it (theory_page_figures.overlaid), cut to
    the sector round the start bar of the rings.
    """
    cx, cy = turntable.CENTRE
    scan = Image.open(turntable.SCAN).convert("RGB").crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER))
    whole = figures.overlaid(scan, reading.joined(turntable.ring_items()), [], OVERLAID)
    scale = OVERLAID / (2 * turntable.OUTER)
    half = OVERLAID / 2
    across = [half + radius * scale * math.sin(math.radians(angle)) for angle in range(SECTOR[0], SECTOR[1] + 1) for radius in REACH]
    down = [half - radius * scale * math.cos(math.radians(angle)) for angle in range(SECTOR[0], SECTOR[1] + 1) for radius in REACH]
    return whole.crop((max(0, round(min(across)) - 10), max(0, round(min(down)) - 10), round(max(across)) + 10, round(max(down)) + 10))


def stacked(blocks: list[Block]) -> Image.Image:
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    row = LETTERS + GAP
    tall = sum(row * (len(block.lines) + bool(block.placed)) + block.picture.height + GAP for block in blocks)
    sheet = Image.new("RGB", (WIDTH + 2 * PAD, tall + PAD), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    top = PAD // 2
    for block in blocks:
        for line in block.lines:
            across = PAD
            for text, colour in line:
                pen.text((across, top), text, font=letters, fill=colour)
                across += pen.textlength(text + " ", font=letters)
            top += row
        for across, text, colour in block.placed:
            pen.text((PAD + across, top + LETTERS / 2), text, font=letters, fill=colour, anchor="mm")
        top += row * bool(block.placed)
        sheet.paste(block.picture, (PAD, top))
        top += block.picture.height + GAP
    return sheet


def ink(group: int) -> str:
    return COLOURS[group - 1] if group else GREY


@dataclass
class Block:
    lines: list[list[tuple[str, str]]]
    picture: Image.Image
    placed: list[tuple[float, str, str]] = field(default_factory=list)


if __name__ == "__main__":
    main()
