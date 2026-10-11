"""
The leaf f49v with its transliteration written over the scan, for remotefox_analyza_kola.md (RemoteFox,
11. 10. 2026: a chapter on f49v like the one on f66r; the scan itself, under it the reading over the scan).

Pictures  images/teorie/f49v_sken.jpg is the scan alone; images/teorie/f49v_sken_s_prepisem.jpg has beside every
          sign of the column before the lines its reading (red, signs written by a number violet) and over
          every word of the text its reading (blue), as on the picture of f66r.
Where     The lines of the text come from data/line_boxes/f49v.json (found on scans/f49v.jpg, 1500 points wide)
          and are scaled to scans/f49v_full.jpg; the start, end, height and slope of a line are those of its
          box. Where a word stands along the line is found from the ink by f66r_figure.written, with the limits
          of that script (the two scans are of one size). The box of a line begins at the sign of the column; the sign is the
          last narrow piece of ink before the first wide one (the first word), see split_sign.
Reading   data/ZL3b-n.txt: the loci of f49v, the sign before a line (locus type L) and the line (type P); of an
          uncertain reading the first is taken, an uncertain space (a comma) stays inside the label, a break for the drawing (<->) is a space, a rare sign
          shows its number (140 is the small arc, 192 the second shape of r, 164 and 243 stand once each).
Text      The leaf as plain text in two columns, sign and line, is printed for the page.

No null: a picture for the eye.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f49v_figure.py > f49v_figure_run.txt
"""

from __future__ import annotations

import re
import json
import numpy as np
import f66r_figure as leaf
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from f57v_reading import NUMBERED

SCAN = Path("scans/f49v_full.jpg")
BOXES = Path("line_boxes/f49v.json")
TRANSLITERATION = Path("ZL3b-n.txt")
PLAIN = Path("../images/teorie/f49v_sken.jpg")
PICTURE = Path("../images/teorie/f49v_sken_s_prepisem.jpg")
LEAF = "f49v"
SHOWN_WIDE = 1800
SIGN_BAND = 260
SIGN_BACK = 20
SIGN_GAP = 14
SIGN_HIGH = 30
SIGN_APART = 12
SIGN_WIDE = 60


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    scan.resize((SHOWN_WIDE, round(scan.height * SHOWN_WIDE / scan.width)), Image.LANCZOS).save(PLAIN, quality=86)
    boxes = json.loads(BOXES.read_text())
    page = boxes["pages"][0]
    scale = scan.width / boxes["width"]
    lines = {line["locus"]: line["polygons"] for line in page["lines"]}
    ink = leaf.inked(scan, leaf.DARKER)
    pale = leaf.inked(scan, leaf.PALE)
    pen = ImageDraw.Draw(scan)
    found = loci()
    pairs = paired(found)
    print("| řádek | slov | mezer | nejužší vzatá | nejširší nevzatá | slova |")
    print("|---|---|---|---|---|---|")
    plain = []
    for sign, (locus, words) in pairs:
        polygons = lines[locus]
        points = [point for polygon in polygons for point in polygon]
        start = round(min(x for x, _ in points) * scale)
        end = round(max(x for x, _ in points) * scale)
        first = polygons[0]
        top_left = first[0]
        last_polygon = polygons[-1]
        top_right = max((point for point in last_polygon), key=lambda point: point[0])
        top_at_right = min(point[1] for point in last_polygon if point[0] == top_right[0])
        bottom_at_left = max(point[1] for point in first if point[0] == top_left[0])
        height = (top_left[1] + bottom_at_left) / 2 * scale
        slope = (top_at_right - top_left[1]) / (top_right[0] - top_left[0]) if top_right[0] != top_left[0] else 0.0
        sign_left, sign_right, text_start = split_sign(ink, start, height)
        leaf.written(pen, ink, pale, locus, words, text_start, end, height, slope)
        if sign is not None:
            leaf.label(pen, sign, sign_left - SIGN_GAP, height, 60, "rm", NUMBERED if "@" in sign else leaf.MARKED_INK)
            print(f"  sign {sign} at {sign_left} to {sign_right}, text from {text_start}")
        plain.append(f"{(sign or '').replace('@', '').replace(';', ''):5}{' '.join(words)}")
    scan.resize((SHOWN_WIDE, round(scan.height * SHOWN_WIDE / scan.width)), Image.LANCZOS).save(PICTURE, quality=86)
    print()
    print("```")
    print("\n".join(plain))
    print("```")
    print(f"written {PLAIN} and {PICTURE}")


def split_sign(ink: np.ndarray, start: int, height: float) -> tuple[int, int, int]:
    """
    The box of a line starts at the sign of the column. From the start of the box to SIGN_BAND points on, the
    ink at the height of the line is cut into pieces by gaps wider than SIGN_APART points; the text begins with
    the first piece at least SIGN_WIDE points wide (a word), the sign is the piece just before it (pieces
    further left are the numerals and specks of the margin). Returned: the sign's left and right edge and
    the start of the text.
    """
    rows = slice(round(height) - SIGN_HIGH, round(height) + SIGN_HIGH + 1)
    left = start - SIGN_BACK
    band = ink[rows, left : start + SIGN_BAND].sum(axis=0)
    filled = np.flatnonzero(band >= 2)
    pieces = [piece for piece in np.split(filled, np.flatnonzero(np.diff(filled) > SIGN_APART) + 1) if len(piece) >= 3]
    first_word = next((place for place, piece in enumerate(pieces) if piece[-1] - piece[0] >= SIGN_WIDE), None)
    if first_word is None or first_word == 0:
        return start - SIGN_GAP - 40, start - SIGN_GAP, start
    sign = pieces[first_word - 1]
    return left + int(sign[0]), left + int(sign[-1]), left + int(pieces[first_word][0]) - 2


def paired(found: list[tuple[str, str, list[str]]]) -> list[tuple[str | None, tuple[str, list[str]]]]:
    pairs = []
    sign = None
    for locus, kind, words in found:
        if kind == "L":
            sign = leaf.numbered(words[0]) if words else None
        elif kind == "P":
            pairs.append((sign, (locus, words)))
            sign = None
    return pairs


def loci() -> list[tuple[str, str, list[str]]]:
    found = []
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = re.match(rf"<({LEAF}\.\d+),[^A-Za-z]*([A-Za-z])[^>]*>\s+(.*)", raw)
        if locus:
            text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", re.sub(r"<[^>]*>", "", locus[3].replace("<->", ".")))
            text = re.sub(r"@(\d+);", r"\1", text).replace("{", "").replace("}", "")
            found.append((locus[1], locus[2], [word for word in text.strip().split(".") if word]))
    return found


if __name__ == "__main__":
    main()
