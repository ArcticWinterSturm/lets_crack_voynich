"""
Two pictures for two hypotheses of RemoteFox about the signs of the text (remotefox_analyza_kola.md, the
section on the leaf f66r; 9. 10. 2026): the gallows written into a bench (cth, ckh, cph, cfh) is not on the
wheel, so it is a compound of other signs; and ain, air, aiin, aiir is one sign each, which is why aiin stands
on the wheel.

Compounds   images/teorie/f66r_slozene_znaky.jpg: every word of the lines of f66r with such a sign, cut from
            the scan and enlarged; under them from the wheel of f57v the e of the row of seventeen (read c till 11 Oct 2026) in its four
            quarters, the gallows of the row, the words of rings 1 and 3 that write a gallows beside a bench,
            and the one word of the leaf of the wheel with such a sign (ocfhor on a ray of the centre).
Runs        images/teorie/f66r_aiin_jeden_znak.jpg: the places of rings 4 and 3 where aiin and ar stand among
            single signs, straightened from the scan, and the part of the column of signs of f66r with air.

Where a word of f66r stands on the scan is found from the ink with the functions of f66r_figure, by the same
steps as it writes the readings over the leaf. The readings are those of the transliteration (ZL), on the
wheel ours (f57v_reading). Nothing is measured; the run prints what was cut and where.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_compound_signs_figure.py > f66r_compound_signs_figure_run.txt
"""

from __future__ import annotations

import numpy as np
import f66r_figure as leaf
import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from lines import GLYPHS
from PIL import ImageDraw
from PIL import ImageFont
from dataclasses import dataclass

BENCHED = ("ckh", "cth", "cph", "cfh")
COMPOUNDS = "f66r_slozene_znaky.jpg"
RUNS = "f66r_aiin_jeden_znak.jpg"
WIDE = 2700
GUTTER = 22
EDGE = 30
TITLE = 90
LABEL = 64
LETTERS = 40
ABOVE = 46
BELOW = 36
BESIDE = 10
WORD_ENLARGED = 3
WHEEL_ENLARGED = 2
ROW = "prstenec2"
QUARTER = 17
ROW_SIGNS = (("e", 16, (0, 1, 2, 3)), ("k", 7, (0,)), ("f", 9, (0,)), ("p", 9, (2,)), ("t", 11, (0,)))
ROW_CUT = (60, 985, 865)
WHEEL_WORDS = (("prstenec3", "tchor"), ("prstenec3", "ofchey"), ("prstenec1", "pchchy"), ("prstenec1", "soefchees"))
TEXT_RADIUS = {"prstenec1": 1125, "prstenec3": 725}
HALF_BAND = 62
SPOKE = ("ocfhor okear", 223.5, 90, 380, 50)
ARCS = (
    ("Kolo, 4. prstenec: aiin mezi jednotlivými znaky", "prstenec4", "aiin", 3, 3),
    ("Kolo, 4. prstenec: ar mezi jednotlivými znaky", "prstenec4", "ar", 3, 3),
    ("Kolo, 3. prstenec: aiin samo, hned za daiin", "prstenec3", "aiin", 3, 2),
)
BANDS = {"prstenec4": (620, 510), "prstenec3": (790, 660)}
SPARE = 1.0
STRIP_HIGH = 300
COLUMN_SIGNS = (7, 13)
COLUMN_CUT = (25, 70, 25)
COLUMN_LABELS = 230
MARKED = "#c00000"


def main() -> None:
    sheet = Image.open(leaf.SCAN).convert("RGB")
    wheel = Image.open(turntable.SCAN).convert("RGB")
    items = reading.joined(turntable.ring_items())

    found = [word for word in words_of_text(sheet) if any(glyph in BENCHED for glyph in GLYPHS.findall(word.text.replace(",", "")))]
    print(f"== words of the lines of f66r with a gallows written into a bench: {len(found)} ==")
    for word in found:
        print(f"  {word.locus:<9} {word.text:<11} across {word.left} to {word.right}, height {word.height:.0f}")

    print("== cut from the wheel of f57v ==")
    blocks = [
        flowed(f"List f66r: všech {len(found)} slov textu se znakem cth, ckh, cph nebo cfh (čtení přepisu)", [(cut_word(sheet, word), word.text) for word in found]),
        flowed("Kolo, řada sedmnácti: e ze šestnáctého místa ve čtyřech čtvrtinách a vysoké znaky k, f, p, t", row_tiles(wheel, items[ROW])),
        flowed("Kolo, prstence 3 a 1: vysoký znak a lavice vedle sebe", word_tiles(wheel, items)),
        flowed("Střed kola: jediné slovo listu f57v se složeným znakem (ocfhor)", [spoke_tile(wheel)]),
    ]
    stacked(blocks).save(figures.FOLDER / COMPOUNDS, quality=88)

    pixels = np.asarray(wheel)
    arcs = stacked([arc(pixels, items, title, name, text, before, after) for title, name, text, before, after in ARCS])
    column = column_of_signs(sheet)
    runs = Image.new("RGB", (arcs.width + column.width, max(arcs.height, column.height)), "white")
    runs.paste(arcs, (0, 0))
    runs.paste(column, (arcs.width, 0))
    runs.save(figures.FOLDER / RUNS, quality=88)


def words_of_text(sheet: Image.Image) -> list[Found]:
    """
    Every word of the lines of the leaf with the place it takes on the scan: the start of each line behind
    the sign that stands before it, the slope of the line evened with the lines around it, and the words
    parted at the gaps of the ink.
    """
    ink = leaf.inked(sheet, leaf.DARKER)
    pale = leaf.inked(sheet, leaf.PALE)
    rows = leaf.read_rows()
    words = [(row, leaf.extent(ink, row, leaf.WORDS_COLUMN, leaf.WORD_ENDS, widest=True)[1]) for row in rows["slovo"]]
    signs = []
    for row in rows["znak"]:
        beside = [right for word, right in words if word.top <= row.bottom and word.bottom >= row.top]
        signs.append((row, leaf.extent(ink, row, (max([leaf.SIGNS_COLUMN[0]] + [edge + 6 for edge in beside]), leaf.SIGNS_COLUMN[1]), leaf.SIGN_ENDS)[1]))

    starts = [max([leaf.TEXT_LEFT] + [right + 8 for sign, right in signs if sign.top <= row.bottom and sign.bottom >= row.top]) for row in rows["radek"]]
    slopes = [leaf.slope_of(pale, start, row.middle) for row, start in zip(rows["radek"], starts)]
    found = []
    for place, (row, start, (locus, written)) in enumerate(zip(rows["radek"], starts, leaf.read_lines())):
        slope = float(np.median(slopes[max(place - leaf.NEIGHBOURS, 0) : place + leaf.NEIGHBOURS + 1]))
        found.extend(parted(pale, locus, written, start, row.middle, slope))

    return found


def parted(pale: np.ndarray, locus: str, written: list[str], start: int, height: float, slope: float) -> list[Found]:
    end = leaf.TEXT_RIGHT
    heights = leaf.followed(pale, start, end, height, slope)
    columns = np.array([pale[round(heights[place]) - leaf.BAND : round(heights[place]) + leaf.BAND + 1, start + place].sum() for place in range(end - start)])
    filled = np.flatnonzero(columns >= leaf.FILLED)
    for place in np.flatnonzero(np.diff(filled) > leaf.LINE_ENDS):
        if len(filled) - place - 1 < leaf.AFTER:
            filled = filled[: place + 1]
            break

    gaps = [(int(before), int(after)) for before, after in zip(filled, filled[1:]) if after - before > leaf.NARROWEST]
    taken = leaf.fitted(written, int(filled[0]), int(filled[-1]), gaps)
    edges = [int(filled[0])] + [edge for gap in taken for edge in gap] + [int(filled[-1])]
    return [Found(locus, word, start + left, start + right, float(heights[(left + right) // 2])) for word, left, right in zip(written, edges[::2], edges[1::2])]


def cut_word(sheet: Image.Image, word: Found) -> Image.Image:
    tile = sheet.crop((word.left - BESIDE, round(word.height) - ABOVE, word.right + BESIDE, round(word.height) + BELOW))
    return tile.resize((tile.width * WORD_ENLARGED, tile.height * WORD_ENLARGED), Image.LANCZOS)


def row_tiles(wheel: Image.Image, row: list[reading.Item]) -> list[tuple[Image.Image, str]]:
    half, far, near = ROW_CUT
    tiles = []
    for text, place, quarters in ROW_SIGNS:
        for quarter in quarters:
            item = row[quarter * QUARTER + place - 1]
            print(f"  the row, place {place}, quarter {quarter + 1}: {item[0]} at {figures.middle(item):.1f}°")
            tiles.append((upright(wheel, figures.middle(item), half, far, near), f"{text} ({quarter + 1}.)" if len(quarters) > 1 else text))

    return tiles


def word_tiles(wheel: Image.Image, items: dict[str, list[reading.Item]]) -> list[tuple[Image.Image, str]]:
    tiles = []
    for name, text in WHEEL_WORDS:
        item = next(found for found in items[name] if found[0] == text)
        radius = TEXT_RADIUS[name]
        half = np.radians((item[2] - item[1]) % 360) / 2 * radius + 14
        print(f"  {name}: {text} at {figures.middle(item):.1f}°")
        tiles.append((upright(wheel, figures.middle(item), half, radius + HALF_BAND, radius - HALF_BAND), text))

    return tiles


def spoke_tile(wheel: Image.Image) -> tuple[Image.Image, str]:
    text, angle, half, far, near = SPOKE
    return upright(wheel, angle, half, far, near).rotate(270, expand=True), text


def upright(wheel: Image.Image, angle: float, half: float, far: float, near: float) -> Image.Image:
    """
    The part of the wheel that lies at an angle, turned to stand at the top: `half` points to each side of
    the ray, from `far` to `near` points from the centre.
    """
    cx, cy = turntable.CENTRE
    tile = wheel.rotate(angle, center=(cx, cy), resample=Image.BICUBIC).crop((round(cx - half), round(cy - far), round(cx + half), round(cy - near)))
    return tile.resize((tile.width * WHEEL_ENLARGED, tile.height * WHEEL_ENLARGED), Image.LANCZOS)


def arc(pixels: np.ndarray, items: dict[str, list[reading.Item]], title: str, name: str, text: str, before: int, after: int) -> Image.Image:
    """
    A run of items of one ring around the item `text`, straightened from the scan, with the reading of every
    item under it; the item itself in red.
    """
    ring = items[name]
    place = next(place for place, item in enumerate(ring) if item[0] == text)
    shown = ring[place - before : place + after + 1]
    first = shown[0][1] - SPARE
    span = (shown[-1][2] + SPARE - first) % 360
    outer, inner = BANDS[name]
    strip = figures.straightened_strip(pixels, first, span, outer, inner)
    strip = strip.resize((round(strip.width * STRIP_HIGH / strip.height), STRIP_HIGH), Image.LANCZOS)
    print(f"  {name}: {' '.join(item[0] for item in shown)} from {first:.1f}° over {span:.1f}°")

    block = Image.new("RGB", (max(strip.width, figures.STRIP) + EDGE, TITLE + STRIP_HIGH + LABEL), "white")
    pen = ImageDraw.Draw(block)
    pen.text((0, TITLE / 2), title, font=ImageFont.truetype(figures.MONO, LETTERS), fill="black", anchor="lm")
    block.paste(strip, (0, TITLE))
    for item in shown:
        across = (figures.middle(item) - first) % 360 / span * strip.width
        pen.text((across, TITLE + STRIP_HIGH + LABEL / 2), figures.code(item[0]).strip("`"), font=ImageFont.truetype(figures.MONO, LETTERS), fill=MARKED if item[0] == text else "black", anchor="mm")

    return block


def column_of_signs(sheet: Image.Image) -> Image.Image:
    """
    The part of the column of signs of the leaf around air, cut from the scan, with the reading of every sign
    to the right of it; air in red.
    """
    rows = leaf.read_rows()["znak"][COLUMN_SIGNS[0] : COLUMN_SIGNS[1]]
    left, right, around = COLUMN_CUT
    box = (leaf.SIGNS_COLUMN[0] - left, rows[0].top - around, leaf.SIGNS_COLUMN[1] + right, rows[-1].bottom + around)
    tile = sheet.crop(box)
    tile = tile.resize((tile.width * WHEEL_ENLARGED, tile.height * WHEEL_ENLARGED), Image.LANCZOS)
    print(f"  the column of signs of f66r: {' '.join(row.text for row in rows)}, cut {box}")

    block = Image.new("RGB", (tile.width + COLUMN_LABELS, TITLE * 2 + tile.height), "white")
    pen = ImageDraw.Draw(block)
    pen.text((0, TITLE / 2), "List f66r: air ve sloupci", font=ImageFont.truetype(figures.MONO, LETTERS), fill="black", anchor="lm")
    pen.text((0, TITLE * 3 / 2), "jednotlivých znaků", font=ImageFont.truetype(figures.MONO, LETTERS), fill="black", anchor="lm")
    block.paste(tile, (0, TITLE * 2))
    for row in rows:
        shown = row.text.replace("@", "").replace(";", "")
        pen.text((tile.width + 24, TITLE * 2 + (row.middle - box[1]) * WHEEL_ENLARGED), shown, font=ImageFont.truetype(figures.MONO, LETTERS), fill=MARKED if shown == "air" else "black", anchor="lm")

    return block


def flowed(title: str, tiles: list[tuple[Image.Image, str]]) -> Image.Image:
    """
    A block of a picture: its title and under it the tiles from left to right, in as many rows as they need,
    each with its reading under it.
    """
    rows: list[list[tuple[Image.Image, str]]] = [[]]
    across = 0
    for tile, text in tiles:
        if rows[-1] and across + tile.width > WIDE:
            rows.append([])
            across = 0

        rows[-1].append((tile, text))
        across += tile.width + GUTTER

    block = Image.new("RGB", (WIDE, TITLE + sum(max(tile.height for tile, _ in row) + LABEL for row in rows)), "white")
    pen = ImageDraw.Draw(block)
    pen.text((0, TITLE / 2), title, font=ImageFont.truetype(figures.MONO, LETTERS), fill="black", anchor="lm")
    top = TITLE
    for row in rows:
        tall = max(tile.height for tile, _ in row)
        across = 0
        for tile, text in row:
            block.paste(tile, (across, top + tall - tile.height))
            pen.text((across + tile.width / 2, top + tall + LABEL / 2), text, font=ImageFont.truetype(figures.MONO, LETTERS), fill="black", anchor="mm")
            across += tile.width + GUTTER
        top += tall + LABEL

    return block


def stacked(blocks: list[Image.Image]) -> Image.Image:
    sheet = Image.new("RGB", (max(block.width for block in blocks) + 2 * EDGE, sum(block.height for block in blocks) + 2 * EDGE), "white")
    top = EDGE
    for block in blocks:
        sheet.paste(block, (EDGE, top))
        top += block.height

    return sheet


@dataclass(frozen=True)
class Found:
    locus: str
    text: str
    left: int
    right: int
    height: float


if __name__ == "__main__":
    main()
