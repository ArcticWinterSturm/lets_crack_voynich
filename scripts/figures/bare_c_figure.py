"""
Where the book writes a bare c (a c that is not part of ch, sh, cth, ckh, cph, cfh): ten random places in
the paragraph text, cut from the scans with their neighbours, for the eye (RemoteFox, 11. 10. 2026: "dej mi
10 náhodných výskytů"). Only loci of paragraph text (P); labels and ring texts are left out, because a c
on an illustrated page beside a drawing says something else than a c inside a line of text.

Cut       The line from its box (data/line_boxes, as alphabet_sheet reads it) laid straight; the words of
          the line found as runs of ink dealt to the words (alphabet_sheet.words_among); the word with the
          bare c cut with MARGIN of the strip height to both sides, so its neighbours show, and underlined
          in red. A line the finder cannot part into words is skipped and another place is drawn.
Picture   images/teorie/c_v_textu.jpg: one row per place, the locus and the word on the left (the bare c in
          capitals), the cut on the right at one height. The run file lists the places with the address
          of the scan page in the gallery.

No null: a sample for the eye. Nothing is merged; uncertain readings ([c:?]) are read as the first reading,
so those lines may be left out by the cleaner of alphabet_sheet.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/figures/bare_c_figure.py > bare_c_figure_run.txt
"""

from __future__ import annotations

import re
import json
import random
import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from q_marker import read_lines
from figures import alphabet_sheet as sheet

PICTURE = Path("../images/teorie/c_v_textu.jpg")
GALLERY = "http://kitakitsune.org/sync/tmp/voynich/site/g/i/data/scans"
BARE = re.compile(r"c(?!h)(?![ktpf]h)")
WANTED = 10
SEED = 20261011
MARGIN = 1.1
HEIGHT = 150
LEFT = 330
PAD = 14
TITLE = 30
NARROWEST = 1180


def main() -> None:
    files = {}
    scan_of = {}
    for file in sheet.BOXES.glob("*.json"):
        stored = json.loads(file.read_text())
        for page in stored["pages"]:
            files[page["page"]] = file.stem
            scan_of[page["page"]] = stored["scan"]
    texts = {}
    places = []
    for line in read_lines(sheet.TRANSLITERATION):
        if line.locus_type != "P" or line.page not in files or not all(re.fullmatch(r"[a-z]+", word) for word in line.words):
            continue

        locus = f"{line.page}.{line.number}"
        texts[locus] = [list(line.words)]
        words = list(line.words)
        for at, word in enumerate(words):
            if BARE.search(word):
                places.append((line.page, locus, at, word, words))
    print(f"{len(places)} words with a bare c in paragraph lines that have a box and a clean text")

    rng = random.Random(SEED)
    rng.shuffle(places)
    scans: dict[str, tuple[np.ndarray, np.ndarray, dict]] = {}
    cuts = []
    used_pages = set()
    for page, locus, at, word, words in places:
        if page in used_pages:
            continue

        cut = cut_word(files[page], locus, at, texts[locus], scans)
        if cut is None:
            continue

        cuts.append((locus, at, word, words, cut))
        used_pages.add(page)
        if len(cuts) == WANTED:
            break

    draw(cuts)
    print(f"\n{len(cuts)} places cut, {PICTURE}\n")
    for locus, at, word, words, _ in cuts:
        page = locus.split(".")[0]
        print(f"{locus:<10} word {at + 1:>2}: {shown(word):<10} line: {' '.join(shown(w) if n == at else w for n, w in enumerate(words))}")
        print(f"           {GALLERY}/{scan_of[page]}.html#{locus}")


def cut_word(file: str, locus: str, at: int, parts: list[list[str]], scans: dict) -> Image.Image | None:
    if file not in scans:
        stored = json.loads((sheet.BOXES / f"{file}.json").read_text())
        scan = Image.open(sheet.SCANS / stored["scan"]).convert("RGB")
        scans[file] = (np.asarray(scan), sheet.darkness(scan), stored)
    colour, dark, stored = scans[file]
    for page in stored["pages"]:
        if page["status"] != "ok":
            continue

        for line in page["lines"]:
            if line["locus"] != locus or len(parts) != len(line["polygons"]):
                continue

            first = 0
            for words, polygon in zip(parts, line["polygons"]):
                if first <= at < first + len(words):
                    strip = sheet.straightened(colour, dark, polygon)
                    own = sheet.own_ink(strip.ink)
                    spans = sheet.words_among(sheet.runs_of(own.any(axis=0)), [sum(asked for _, asked in sheet.strokes_of(w)) for w in words])
                    span = spans[at - first]
                    if span is None:
                        return None

                    height = strip.colour.shape[0]
                    margin = int(MARGIN * height)
                    left, right = max(0, span[0] - margin), min(strip.colour.shape[1], span[1] + margin)
                    picture = Image.fromarray(strip.colour[:, left:right])
                    pen = ImageDraw.Draw(picture)
                    pen.line([(span[0] - left, height - 2), (span[1] - left, height - 2)], fill="#d32f2f", width=3)
                    return picture
                first += len(words)
    return None


def shown(word: str) -> str:
    return BARE.sub("C", word)


def draw(cuts: list) -> None:
    letters = ImageFont.truetype(sheet.BOLD, 22)
    small = ImageFont.truetype(sheet.BOLD, 17)
    scaled = []
    for locus, at, word, words, cut in cuts:
        scale = HEIGHT / cut.height
        scaled.append(cut.resize((int(cut.width * scale), HEIGHT)))
    width = max(NARROWEST, LEFT + max(picture.width for picture in scaled) + PAD)
    sheet_height = TITLE + PAD + len(scaled) * (HEIGHT + PAD) + PAD
    page = Image.new("RGB", (width, sheet_height), "white")
    pen = ImageDraw.Draw(page)
    pen.text((PAD, 6), "Holé c v odstavcovém textu: deset náhodných míst (C = holé c, červeně podtržené slovo)", font=small, fill="black")
    top = TITLE + PAD
    for (locus, at, word, words, _), picture in zip(cuts, scaled):
        pen.text((PAD, top + 10), locus, font=letters, fill="black")
        pen.text((PAD, top + 44), shown(word), font=letters, fill="#d32f2f")
        page.paste(picture, (LEFT, top))
        top += HEIGHT + PAD
    page.save(PICTURE, quality=92)


if __name__ == "__main__":
    main()
