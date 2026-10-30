"""
The leaf f49v with its transliteration written over the scan, for remotefox_analyza_kola.md (RemoteFox,
11. 10. 2026: a chapter on f49v like the one on f66r; the scan itself, under it the reading over the scan).

Pictures  images/teorie/f49v_sken.jpg is the scan alone; images/teorie/f49v_sken_s_prepisem.jpg has beside every
          sign of the column before the lines its reading (red, signs written by a number violet) and over
          every word of the text its reading (blue), as on the picture of f66r.
Where     Where the sign of the column stands, where the text of a line starts and at what height is read off
          the scan by hand for each of the 26 lines (PLACES, points of scans/f49v_full.jpg): the boxes of
          data/line_boxes/f49v.json start now at the text, now at the later numerals of the margin, and a
          sign guessed from them landed beside the numerals. Only the right end of a line is taken from its
          box, but for f49v.18, whose box runs into the drawing (ENDS; the outline of the plant was read as a word). The slope of a line is measured from the ink (f66r_figure.slope_of, evened with the lines
          around it) and where a word stands along the line is found from the ink by f66r_figure.written.
Shown     The picture with the readings is cut to the text (SHOWN) and kept at the size of the scan, so the
          letters can be read; the whole leaf is on the picture of the scan alone.
Reading   data/ZL3b-n.txt: the loci of f49v, the sign before a line (locus type L) and the line (type P); of an
          uncertain reading the first is taken, an uncertain space (a comma) stays inside the label, a break
          for the drawing (<->) is a space. Three signs the transliteration writes by a number are read r
          (READ; RemoteFox, 12 Oct 2026): 192 and 164 in the column, 243 in the line f49v.46. Only 140, the
          small arc, keeps its number.
Text      The leaf as plain text in two columns, sign and line, is printed for the page.

No null: a picture for the eye.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f49v_figure.py > f49v_figure_run.txt
"""

from __future__ import annotations

import re
import json
import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from f57v_reading import NUMBERED
from figures import f66r_figure as leaf

SCAN = Path("scans/f49v_full.jpg")
BOXES = Path("line_boxes/f49v.json")
TRANSLITERATION = Path("ZL3b-n.txt")
PLAIN = Path("../images/teorie/f49v_sken.jpg")
PICTURE = Path("../images/teorie/f49v_sken_s_prepisem.jpg")
LEAF = "f49v"
SHOWN_WIDE = 1800
SHOWN = (640, 400, 2780, 2800)
SIGN_GAP = 10
READ = {"192": "r", "164": "r", "243": "r"}
ENDS = {"f49v.18": 1680}
# locus: left edge and height of the sign of the column, start and height of the text of the line
PLACES = {
    "f49v.2": (840, 500, 960, 559),
    "f49v.4": (873, 640, 950, 643),
    "f49v.6": (870, 703, 955, 718),
    "f49v.8": (877, 800, 958, 800),
    "f49v.10": (880, 883, 963, 883),
    "f49v.12": (883, 957, 946, 963),
    "f49v.14": (877, 1040, 955, 1043),
    "f49v.16": (867, 1113, 943, 1133),
    "f49v.18": (833, 1215, 948, 1221),
    "f49v.20": (847, 1323, 916, 1330),
    "f49v.22": (840, 1417, 920, 1427),
    "f49v.24": (843, 1520, 913, 1517),
    "f49v.26": (830, 1590, 900, 1603),
    "f49v.28": (820, 1723, 903, 1750),
    "f49v.30": (820, 1837, 887, 1823),
    "f49v.32": (793, 1910, 890, 1920),
    "f49v.34": (800, 1993, 883, 2000),
    "f49v.36": (787, 2070, 853, 2090),
    "f49v.38": (780, 2147, 868, 2160),
    "f49v.40": (783, 2220, 866, 2217),
    "f49v.42": (780, 2287, 853, 2297),
    "f49v.44": (753, 2357, 863, 2377),
    "f49v.46": (750, 2453, 856, 2447),
    "f49v.48": (747, 2530, 850, 2540),
    "f49v.50": (743, 2603, 846, 2613),
    "f49v.52": (740, 2673, 850, 2687),
}


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    scan.resize((SHOWN_WIDE, round(scan.height * SHOWN_WIDE / scan.width)), Image.LANCZOS).save(PLAIN, quality=86)
    boxes = json.loads(BOXES.read_text())
    scale = scan.width / boxes["width"]
    ends = {line["locus"]: round(max(x for polygon in line["polygons"] for x, _ in polygon) * scale) for line in boxes["pages"][0]["lines"]}
    ink = leaf.inked(scan, leaf.DARKER)
    pale = leaf.inked(scan, leaf.PALE)
    pen = ImageDraw.Draw(scan)
    pairs = paired(loci())
    slopes = [leaf.slope_of(pale, PLACES[locus][2], PLACES[locus][3]) for _, (locus, _) in pairs]
    print("| řádek | slov | mezer | nejužší vzatá | nejširší nevzatá | slova |")
    print("|---|---|---|---|---|---|")
    plain = []
    for place, (sign, (locus, words)) in enumerate(pairs):
        sign_left, sign_height, start, height = PLACES[locus]
        slope = float(np.median(slopes[max(place - leaf.NEIGHBOURS, 0) : place + leaf.NEIGHBOURS + 1]))
        leaf.written(pen, ink, pale, locus, words, start, ENDS.get(locus, ends[locus]), height, slope)
        if sign is not None:
            leaf.label(pen, sign, sign_left - SIGN_GAP, sign_height, 60, "rm", NUMBERED if "@" in sign else leaf.MARKED_INK)

        plain.append(f"{(sign or '').replace('@', '').replace(';', ''):5}{' '.join(words)}")

    scan.crop(SHOWN).save(PICTURE, quality=88)
    print()
    print("```")
    print("\n".join(plain))
    print("```")
    print(f"written {PLAIN} and {PICTURE}")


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
            text = re.sub(r"@(\d+);", lambda sign: READ.get(sign[1], sign[1]), text).replace("{", "").replace("}", "")
            found.append((locus[1], locus[2], [word for word in text.strip().split(".") if word]))
    return found


if __name__ == "__main__":
    main()
