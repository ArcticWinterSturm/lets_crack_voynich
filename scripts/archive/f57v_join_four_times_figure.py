"""
The join that ring 1 of the wheel of f57v shows over the signs 170 and 171 of every copy of the row
(images/teorie/f57v_spoj_ctyrikrat.jpg) and the count behind it.

Question  Over 171 ring 1 has okey, otey, okeey and the marks o k (trials 11 and 14 of the working page). What
          stands right before them, and is the pair the end of a word followed by the start the text gives
          after such an end?
Picture   For every copy of the row the band of the wheel from ring 1 down to the row, from SPARE degrees
          before the twelfth sign of the copy over SPAN degrees, straightened (the angle runs to the right,
          the outer edge is at the top). The four strips stand one under the other at one scale of angle, so
          one place of the row is one column. Over a strip the readings of the items of ring 1, under it
          the signs of the row.
Measure   For every copy the item of ring 1 that begins with o and a tall sign (a word, or the marks o and k
          one after the other) and begins between the sign 170 and the sign y of that copy, with the item
          before it; and the starts the text gives after that end before a tall sign (the table of
          scripts/f57v_mark_readings.py: bucket form, t as k, f as p, sh as ch, hands 1, 2 and 3).
Null      The items of ring 1 dealt anew among their places, DEALS times: in how many deals has every copy
          such an item at that place, and in how many does it also stand right after an item that ends in s
          or r.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_join_four_times_figure.py > f57v_join_four_times_figure_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
import numpy as np
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
from PIL import Image
from lines import GLYPHS
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter
from f57v_mark_readings import shape
from f57v_reading import NUMBERED
from f57v_turntable import WORD_INK
from f57v_turntable import MARKED_INK

PICTURE = Path("../images/teorie/f57v_spoj_ctyrikrat.jpg")
RING = "prstenec1"
COPY = 17
TWELFTH = 11
FIRST_SIGN = 12
LAST_SIGN = 14
SPARE = 6.0
SPAN = 30.0
OUTER = 1195
INNER = 880
WIDTH = 760
PAD = 20
TITLE = 26
WRITTEN = 34
GAP = 14
BRIM = 16
HOOKS = ("s", "r")
TALL = ("k", "t")
DEALS = 5000
SEED = 20261010


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(virtual.ROW)
    ring = wheel.standing(RING)
    starts = seam_table()

    print("| copy of the row | item before | item with o and a tall sign | starts the text gives after that end before a tall sign |")
    print("|---|---|---|---|")
    for copy in range(len(row) // COPY):
        for before, written in joins(ring, row, copy):
            end = GLYPHS.findall(before)[-1]
            found = starts[end, "k"]
            total = sum(found.values())
            print(f"| {copy + 1} | {before} | {written} | after -{end} ({total} pairs): " + ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(3)) + " |")

    rng = random.Random(SEED)
    texts = [item.text for item in ring]
    with_start = with_join = 0
    for _ in range(DEALS):
        rng.shuffle(texts)
        dealt = [virtual.Standing(text, item.start, item.end) for text, item in zip(texts, ring)]
        found = [joins(dealt, row, copy) for copy in range(len(row) // COPY)]
        with_start += all(found)
        with_join += all(any(GLYPHS.findall(before)[-1] in HOOKS for before, _ in pairs) for pairs in found)
    print(f"\nitems of ring 1 dealt anew among their places, {DEALS} deals: every copy has an item with o and a tall sign between 170 and y in {with_start} deals; every copy has one right after an item ending in s or r in {with_join} deals")

    drawn(ring, row).save(PICTURE, quality=90)
    print(f"\npicture {PICTURE.name}")


def seam_table() -> dict[tuple[str, str], Counter]:
    """
    For the last glyph of a word and the first glyph of the rest of the word after it: how often every start
    stands, in the paragraph text of hands 1, 2 and 3.
    """
    starts: dict[tuple[str, str], Counter] = {}
    for paragraph in corpus.paragraphs(metrics.LAYERS["bucket"] + ("merged",), hands="123"):
        for line in paragraph:
            for before, word in zip(line, line[1:]):
                if len(before) > 1 and len(word) > 1:
                    start, first = shape(word)
                    starts.setdefault((before[-1], first), Counter())[start] += 1
    return starts


def joins(ring: list[virtual.Standing], row: list[virtual.Standing], copy: int) -> list[tuple[str, str]]:
    """
    The items of the ring that begin with o and a tall sign and begin between the signs 170 and y of one copy
    of the row, each with the item before it.
    """
    low = row[copy * COPY + FIRST_SIGN].start
    high = row[copy * COPY + LAST_SIGN].end
    found = []
    for place, item in enumerate(ring):
        if (item.start - low) % 360 > (high - low) % 360:
            continue

        glyphs = GLYPHS.findall(item.text)
        after = ring[(place + 1) % len(ring)]
        if glyphs[0] == "o" and len(glyphs) > 1 and glyphs[1] in TALL:
            found.append((ring[place - 1].text, item.text))
        if item.text == "o" and after.text in TALL:
            found.append((ring[place - 1].text, f"{item.text} {after.text}"))
    return found


def drawn(ring: list[virtual.Standing], row: list[virtual.Standing]) -> Image.Image:
    pixels = np.asarray(Image.open(turntable.SCAN).convert("RGB"))
    letters = ImageFont.truetype(figures.MONO, 24)
    small = ImageFont.truetype(figures.MONO, 17)
    strips = []
    for copy in range(len(row) // COPY):
        first = row[copy * COPY + TWELFTH].middle - SPARE
        strip = figures.straightened_strip(pixels, first, SPAN, OUTER, INNER)
        strips.append((first, strip.resize((WIDTH, round(strip.height * WIDTH / strip.width)), Image.LANCZOS)))

    tall = sum(TITLE + 2 * WRITTEN + strip.height + GAP for _, strip in strips)
    sheet = Image.new("RGB", (WIDTH + 2 * PAD, tall + PAD), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    top = PAD // 2
    for copy, (first, strip) in enumerate(strips):
        pen.text((PAD, top + TITLE / 2), f"{copy + 1}. kopie řady", fill="#666666", font=small, anchor="lm")
        top += TITLE
        written(pen, letters, ring, first, top + WRITTEN / 2)
        sheet.paste(strip, (PAD, top + WRITTEN))
        written(pen, letters, row, first, top + WRITTEN + strip.height + WRITTEN / 2)
        top += 2 * WRITTEN + strip.height + GAP
    return sheet


def written(pen: ImageDraw.ImageDraw, letters: ImageFont.FreeTypeFont, items: list[virtual.Standing], first: float, down: float) -> None:
    """
    The readings of the items that stand inside a strip, each over the middle of its item.
    """
    for item in items:
        across = (item.middle - first) % 360 / SPAN * WIDTH
        if not BRIM <= across <= WIDTH - BRIM:
            continue

        colour = NUMBERED if item.text[0].isdigit() else WORD_INK if len(GLYPHS.findall(item.text)) >= 3 else MARKED_INK
        pen.text((PAD + across, down), item.shown, fill=colour, font=letters, anchor="mm")


if __name__ == "__main__":
    main()
