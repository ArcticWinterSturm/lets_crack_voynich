"""
The leaf f76r with its transliteration written over the scan, for remotefox_analyza_kola.md
(images/teorie/f76r_sken_s_prepisem.jpg): over every word of the text its reading in Latin letters and beside
every one of the nine signs of the left margin its reading, as on the picture of f66r (f66r_figure.py).
images/teorie/f76r_sken.jpg is the bare leaf at the width of the f49v scan picture.

Reading   data/ZL3b-n_normalized.txt, the transliteration in the alphabet of RemoteFox (m for g, e for a bare
          h and a bare c, in for b, an for u, d for j), written in the notation of his paper transliteration
          of f66r (papir_prepis.txt): a bench and a gallows in a bench in round brackets, an uncertain
          reading in braces ({o/a} for [o:a]), a comma for an uncertain space, |p| for the tall letter that
          opens a paragraph. A word ends at a certain space. The signs of the margin are the loci of kind L.
Where     The height of a line along the leaf is the middle of its frame in data/line_boxes/f76r.json. Where
          a word stands along its line is found from the ink as on f66r: the ink of the band of the line is
          laid down on the line, and of its gaps one fewer than the line has words is taken for the spaces
          (f66r_figure.fitted). A sign of the margin is the first piece of ink left of the line that follows
          its locus.
Colours   Words blue, single signs red, a sign written by a number violet, as on the pictures of the wheel.
Checks    For every line the narrowest gap taken for a space and the widest gap left inside a word are
          printed; where the two are close the line may be cut wrongly and has to be looked at on the picture.

No null: a picture for the eye.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f76r_figure.py > f76r_figure_run.txt
"""

from __future__ import annotations

import re
import json
import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from f57v_reading import NUMBERED
from figures.f66r_figure import Row
from figures.f66r_figure import PALE
from figures.f66r_figure import inked
from figures.f66r_figure import label
from figures.f66r_figure import DARKER
from figures.f66r_figure import extent
from figures.f66r_figure import fitted
from figures.f66r_figure import NARROWEST
from figures.f66r_figure import SIGN_ENDS
from figures.f66r_figure import inked_columns
from figures.theory_page_figures import MARKED_INK

SCAN = Path("scans/f76r.jpg")
FRAMES = Path("line_boxes/f76r.json")
TRANSLITERATION = Path("ZL3b-n_normalized.txt")
PICTURE = Path("../images/teorie/f76r_sken_s_prepisem.jpg")
WHOLE = Path("../images/teorie/f76r_sken.jpg")
WHOLE_WIDE = 1800
LEAF = "f76r"
SHOWN = (60, 70, 2540, 3090)
MARGIN = (150, 310)
SIGN_TALL = 24
TEXT_LEFT = 240
TEXT_RIGHT = 2440
LETTER = 19
HALO = 2
ABOVE = 15
BENCHES = re.compile(r"c[tkpf]h|[cs]h")
OPENING = re.compile(r"^<%>([ptkf])")
UNCERTAIN = re.compile(r"\[([^:\]]*):([^:\]]*)(?::[^\]]*)?\]")


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    ink = inked(scan, DARKER)
    pale = inked(scan, PALE)
    middles = read_middles()
    sheet = scan.copy()
    pen = ImageDraw.Draw(sheet)

    print("| řádek | slov | mezer v inkoustu | nejužší mezera vzatá za mezeru | nejširší mezera uvnitř slova | čtení |")
    print("|---|---|---|---|---|---|")
    sign = None
    for locus, kind, words in read_loci():
        if kind == "L":
            sign = words[0]
            continue

        heights = np.interp(np.arange(TEXT_RIGHT), *middles[locus])
        start = TEXT_LEFT
        if sign is not None:
            start = sign_written(pen, ink, sign, round(heights[MARGIN[1]])) + 8
            sign = None

        line_written(pen, pale, locus, words, start, heights[start:])

    sheet.crop(SHOWN).save(PICTURE, quality=88)
    scan.resize((WHOLE_WIDE, round(scan.size[1] * WHOLE_WIDE / scan.size[0])), Image.LANCZOS).save(WHOLE, quality=85)


def sign_written(pen: ImageDraw.ImageDraw, ink: np.ndarray, sign: str, height: int) -> int:
    """
    One sign of the margin: its reading written to its left. Gives the right edge of its ink.
    """
    row = Row(sign, height, height - SIGN_TALL, height + SIGN_TALL)
    left, right = extent(ink, row, MARGIN, SIGN_ENDS)
    label(pen, sign, left - 14, height, 30, "rm", MARKED_INK, 26)
    return right


def line_written(pen: ImageDraw.ImageDraw, pale: np.ndarray, locus: str, words: list[str], start: int, heights: np.ndarray) -> None:
    """
    One line of the text: its words found in the ink and the reading of each written over it.
    """
    filled = inked_columns(pale, heights, start, TEXT_RIGHT)
    gaps = [(int(before), int(after)) for before, after in zip(filled, filled[1:]) if after - before > NARROWEST]
    taken = fitted(words, int(filled[0]), int(filled[-1]), gaps)
    edges = [int(filled[0])] + [edge for gap in taken for edge in gap] + [int(filled[-1])]
    for word, left, right in zip(words, edges[::2], edges[1::2]):
        middle = (left + right) // 2
        label(pen, word, start + middle, heights[middle] - ABOVE, right - left, "ms", NUMBERED if word.isdigit() else None, LETTER, HALO)

    narrowest = min((after - before - 1 for before, after in taken), default=0)
    widest = max((after - before - 1 for before, after in gaps if (before, after) not in taken), default=0)
    print(f"| {locus} | {len(words)} | {len(gaps)} | {narrowest} | {widest} | {' '.join(words)} |")


def read_middles() -> dict[str, tuple[list[int], list[float]]]:
    """
    The middle of the frame of every line of the leaf, as points across and their heights. A frame is one
    or more polygons, each its upper edge from the left and then its lower edge back from the right.
    """
    middles = {}
    for line in json.loads(FRAMES.read_text())["pages"][0]["lines"]:
        points = {}
        for polygon in line["polygons"]:
            half = len(polygon) // 2
            for (across, upper), (_, lower) in zip(polygon[:half], polygon[:half - 1:-1]):
                points.setdefault(across, (upper + lower) / 2)

        middles[line["locus"]] = (sorted(points), [points[across] for across in sorted(points)])

    return middles


def read_loci() -> list[tuple[str, str, list[str]]]:
    """
    The loci of the leaf in order, each as its name, its kind (P a line of a paragraph, L a sign of the
    margin) and its words in the notation of the paper transliteration.
    """
    found = []
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = re.match(rf"<({LEAF}\.\d+),[^A-Za-z]*([A-Za-z])[^>]*>\s+(.*)", raw)
        if locus:
            found.append((locus[1], locus[2], [word for word in noted(locus[3]).split(".") if word]))

    return found


def noted(text: str) -> str:
    text = OPENING.sub(r"|\1|", text.strip())
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"@(\d+);", r"\1", text).replace("{", "").replace("}", "")
    text = UNCERTAIN.sub(r"{\1/\2}", text)
    return BENCHES.sub(r"(\g<0>)", text)


if __name__ == "__main__":
    main()
