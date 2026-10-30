"""
The sign of the twelfth place of the row of f57v beside the places where the transliteration writes the
sign 192 (the chapter "Hra s písmenky" of remotefox_analyza_spojeni_dokumentu.md, section "Geometrie
kola"; RemoteFox, 8. 10. 2026: "find it anywhere else in the text ... it is something like a 2 turned
round")

FAKTA E22 already tells the two shapes of the row apart, the "question mark" of the fourth place and the
"two" of the twelfth, and finds both in the column of signs of f49v. The transliteration reads the twelfth
place of the wheel r, and writes the same shape on f49v as the sign 192; 192 stands in it four times (f49v
lines 21 and 35, f1r line 19 inside a word, f72r3 label 6).

Drawn     The twelfth place of the row in the four quarters, cut upright; the start of the two lines of
          f49v that the sign 192 stands before (the lines 22 and 36, the sign is in the column to their
          left), from the larger scan of the leaf; the line 19 of f1r whole and its fifth word enlarged
          (WORD: its box on the scan, set by eye). f72r3 has no boxes of lines and is not drawn.

Nothing is measured: a sheet to look at.

Run from data/ (the picture is written to images/teorie/znak_192_jinde.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_sign_192_figure.py > f57v_sign_192_figure_run.txt
"""

from __future__ import annotations

import json
import f57v_reading as reading
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from figures import f57v_turntable as turntable
from figures import f57v_virtual_wheel as virtual
from figures import theory_page_figures as figures

BOXES = Path("line_boxes")
SCANS = Path("scans")
PLACE = 11
QUARTER = 17
CELL = 150
ZOOM = 3
COLUMN = (("f49v", "f49v.22", "f49v_full"), ("f49v", "f49v.36", "f49v_full"))
BEFORE, AFTER = 190, 150
LINE = ("f1r", "f1r.19", "f1r")
WORD = (1430, 2140, 1680, 2262)
WORD_ZOOM = 4
WIDE = 4 * CELL * ZOOM
HEAD = 46
PAD = 14


def main() -> None:
    letters = ImageFont.truetype(figures.MONO, 24)
    row = virtual.Wheel(reading.joined(turntable.ring_items())).standing(virtual.ROW)
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    inner, outer = figures.RING_INK[virtual.ROW]
    radius = (inner + outer) // 2
    size = CELL * ZOOM

    pieces = []
    for name, locus, larger in COLUMN:
        left, top, right, bottom, scale = box_of(name, locus, larger)
        cut = Image.open(SCANS / f"{larger}.jpg").convert("RGB").crop((left - BEFORE * scale, top - PAD * scale, left + AFTER * scale, bottom + PAD * scale))
        pieces.append((f"{locus[:-2]}{int(locus[-2:]) - 1}, znak před řádkem {locus[-2:]}", cut.resize((WIDE // 2 - 6, round(cut.height * (WIDE // 2 - 6) / cut.width)), Image.LANCZOS)))
        print(f"| {locus} | {larger}.jpg | {left:.0f}, {top:.0f} až {right:.0f}, {bottom:.0f} |")
    name, locus, larger = LINE
    left, top, right, bottom, scale = box_of(name, locus, larger)
    cut = Image.open(SCANS / f"{larger}.jpg").convert("RGB").crop((left - PAD, top - PAD, right + PAD, bottom + PAD))
    whole = cut.resize((WIDE, round(cut.height * WIDE / cut.width)), Image.LANCZOS)
    print(f"| {locus} | {larger}.jpg | {left:.0f}, {top:.0f} až {right:.0f}, {bottom:.0f} |")

    word = Image.open(SCANS / f"{larger}.jpg").convert("RGB").crop(WORD)
    word = word.resize((word.width * WORD_ZOOM, word.height * WORD_ZOOM), Image.LANCZOS)
    high = HEAD + size + HEAD + max(piece.height for _, piece in pieces) + HEAD + whole.height + HEAD + word.height
    sheet = Image.new("RGB", (WIDE, high), "white")
    pen = ImageDraw.Draw(sheet)
    pen.text((8, 10), "kolo f57v, dvanácté místo řady ve čtyřech čtvrtinách (přepis: r)", font=letters, fill="black")
    for quarter in range(4):
        item = row[quarter * QUARTER + PLACE]
        turned = scan.rotate(item.middle, center=(cx, cy), resample=Image.BICUBIC)
        sheet.paste(turned.crop((cx - CELL // 2, cy - radius - CELL // 2, cx + CELL // 2, cy - radius + CELL // 2)).resize((size, size), Image.LANCZOS), (quarter * size, HEAD))
    top = HEAD + size
    for number, (said, piece) in enumerate(pieces):
        pen.text((number * WIDE // 2 + 8, top + 10), f"{said} (přepis: 192)", font=letters, fill="black")
        sheet.paste(piece, (number * WIDE // 2, top + HEAD))
    top += HEAD + max(piece.height for _, piece in pieces)
    pen.text((8, top + 10), "f1r, řádek 19: dchar shcthaiin okaiir chey [192]chy [130]tol cthols dlo…", font=letters, fill="black")
    sheet.paste(whole, (0, top + HEAD))
    top += HEAD + whole.height
    pen.text((8, top + 10), "f1r, řádek 19, páté slovo zvětšené (přepis: [192]chy)", font=letters, fill="black")
    sheet.paste(word, (0, top + HEAD))
    sheet.save(figures.FOLDER / "znak_192_jinde.jpg", quality=90)


def box_of(name: str, locus: str, larger: str) -> tuple[float, float, float, float, float]:
    """
    The box of a line on the scan of its page, in the points of the larger scan of the same leaf, and how
    many times larger that scan is.
    """
    data = json.loads((BOXES / f"{name}.json").read_text())
    scale = Image.open(SCANS / f"{larger}.jpg").width / data["width"]
    points = [point for page in data["pages"] for line in page["lines"] if line["locus"] == locus for polygon in line["polygons"] for point in polygon]
    xs, ys = [x for x, _ in points], [y for _, y in points]
    return min(xs) * scale, min(ys) * scale, max(xs) * scale, max(ys) * scale, scale


if __name__ == "__main__":
    main()
