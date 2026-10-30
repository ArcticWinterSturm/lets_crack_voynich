"""
The script of the manuscript as a table to print on one A4 (RemoteFox, 9 Oct 2026): every sign of the
transliteration with its letter, one drawing of it in black for a printer without colour, and several
samples cut from the scans.

Samples   A sign is cut from a word in which it has a piece of ink to itself. The line comes from its box
          (data/line_boxes; a line a drawing interrupts has a box to every part, and its text is parted by
          `<->` the same way) and is laid straight, in a strip higher than the box by HIGHER of its height
          up and down, so that tall signs and tails are whole. Its text is taken when it holds nothing but
          letters and spaces (an uncertain space, a comma, is read as no space). Ink that only reaches into
          the strip from the line above or below (a piece touching its edge and shorter than REACHING of
          its height) is left out.
          Words: the columns with ink make runs, and the runs are dealt to the words in their order so that
          every word is as wide as its signs ask (WIDTHS, in the widths of `o`, a space SPACE) and the gaps
          between words are wide; the unit is tried at SCALES of the width of the line by what its text
          asks. A word is taken when its width is between WORD_NARROWER and WORD_WIDER of what it asks and
          a gap of SPACE_LEAST stands on either side of it.
          Signs: inside a word the pieces are the pieces of joined ink (two that stand over each other, as
          the plume of `sh` over its bench, are one). The strokes of the word (a sign is one, a run of n
          strokes `ii` is n) are dealt to the pieces the same way; a piece may hold two signs written
          together. The word is taken when every piece is between NARROWER and WIDER of what its strokes
          ask, and of its signs those are candidates whose pieces hold nothing else.
          Of the candidates the samples were chosen by eye (CHOSEN: locus, word, sign), from sheets written
          by --candidates.
Rare      The signs no such word holds are cut where alphabet_figure.py found them by eye (its SIGNS; some
          are pale, so their ink is what is darker than the parchment by PALE), the
          signs of the wheel of f57v from the second ring by the angles of data/f57v_prstence.tsv (ON_ROW:
          places of the row, cut a little higher than the ring; ink that touches a side of the cut or
          lies wholly in its upper or lower quarter belongs to a neighbour or to a circle and is left out), `f` from the old picture of the script (images/paralely/abeceda.png) and
          from the column of signs of f66r (data/f66r_sloupce.tsv; the largest piece of ink of
          the row and what stands over it).
Drawing   The first sample of a sign, enlarged ENLARGED times, its ink (darker than the parchment by
          TRACED of the limit of its ink, so that pale strokes hold together) traced into curves (potracer);
          pieces smaller than SPECKS points of the scan are left out.
Scale     One for the whole table, so the heights of the signs can be compared: the largest at which
          both columns fit the page and every row its column.

Writes ../images/pismo/abeceda_k_tisku.pdf and .png.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/figures/alphabet_sheet.py > alphabet_sheet_run.txt
The sheets of candidates to choose from (all pages, a few minutes):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/figures/alphabet_sheet.py --candidates FOLDER
"""

from __future__ import annotations

import io
import re
import csv
import cv2
import json
import math
import base64
import potrace
import argparse
import cairosvg
import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from PIL import ImageFilter
from dataclasses import dataclass
from figures import f57v_turntable as wheel
from figures import alphabet_figure as figure
from concurrent.futures import ProcessPoolExecutor

BOXES = Path("line_boxes")
SCANS = Path("scans")
TRANSLITERATION = Path("ZL3b-n.txt")
GLYPH = re.compile(r"cfh|ckh|cth|cph|ch|sh|i+|.")
LOCUS = re.compile(r"<(f\w+\.\d+),[^>]*>\s+(.*)")
WORKERS = 3
DARKER = 26
AROUND = 24
SPECK = 3
REACHING = 0.35
HIGHER = 0.3
OVER = 0.6
SMALLEST = 4
WIDTHS = {"i": 0.45, "e": 0.7, "n": 0.8, "r": 0.8, "l": 0.9, "s": 0.9, "q": 0.9, "k": 1.3, "t": 1.3, "p": 1.4, "f": 1.4, "m": 1.3, "g": 1.2, "ch": 1.9, "sh": 1.9, "ckh": 2.8, "cth": 2.8, "cph": 3.0, "cfh": 3.0}
SPACE = 0.8
SCALES = (0.85, 1.0, 1.15)
GAP_WORTH = 0.5
WIDEST = 2.5
WORD_NARROWER = 0.75
WORD_WIDER = 1.35
SPACE_LEAST = 0.3
NARROWER = 0.6
WIDER = 1.6
SIDE = 2
SHOWN = 12
PER_PAGE = 2
ENLARGED_SHEET = 3
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SHEET = Path("../images/pismo/abeceda_k_tisku")
COLUMN = Path("f66r_sloupce.tsv")
COLUMN_SCAN = "f66r.jpg"
COLUMN_ACROSS = (240, 375)
COLUMN_OVER = 8
ROW_RING = (965, 857)
ROW_MARGIN = 6
FROM_PICTURE = {"f": (687, 701, 953, 1031)}
ON_ROW = {"v": (22, 5, 39), "x": (6, 23), "c": (33,), "169": (27, 44), "170": (30, 13), "171": (14, 48), "172": (34, 51)}
ROW_FIRST = ("x",)
PALE = 15
SPECKS = 6
FROM_COLUMN = {"f": 2}
CHOSEN = {
    "o": (("f115r.4", 8, 2), ("f104v.34", 7, 0), ("f79v.37", 1, 0)),
    "a": (("f104v.34", 3, 2), ("f115r.8", 9, 0), ("f82v.11", 1, 1)),
    "y": (("f115r.2", 3, 3), ("f80r.41", 2, 3), ("f80r.41", 5, 3)),
    "d": (("f104v.19", 7, 5), ("f82v.21", 0, 0), ("f82v.12", 2, 0)),
    "l": (("f104v.18", 3, 0), ("f81v.9", 3, 1), ("f103v.6", 5, 0)),
    "r": (("f115r.7", 3, 4), ("f104v.27", 1, 2), ("f115r.8", 3, 6)),
    "s": (("f104v.26", 4, 3), ("f105r.11", 1, 5), ("f37v.6", 2, 0)),
    "i": (("f115r.15", 5, 4), ("f82v.8", 0, 4), ("f78r.29", 7, 2)),
    "n": (("f115r.15", 5, 5), ("f115r.17", 7, 5), ("f104v.34", 3, 4)),
    "m": (("f115r.8", 12, 4), ("f113v.36", 8, 4), ("f107v.12", 9, 3)),
    "e": (("f105v.27", 2, 0), ("f105v.10", 2, 1), ("f79v.13", 5, 1)),
    "q": (("f115r.12", 1, 0), ("f79v.12", 6, 0), ("f76r.19", 9, 0)),
    "g": (("f116r.22", 11, 1), ("f17v.3", 0, 5), ("f106r.11", 11, 2)),
    "k": (("f104v.21", 4, 2), ("f115r.6", 2, 2), ("f79v.40", 5, 2)),
    "t": (("f104v.19", 7, 2), ("f115r.9", 1, 2), ("f105r.22", 4, 1)),
    "p": (("f76r.2", 3, 2), ("f13r.1", 6, 1), ("f108r.29", 2, 2)),
    "ch": (("f76v.3", 3, 0), ("f115r.15", 6, 0), ("f105v.16", 9, 0)),
    "sh": (("f104v.19", 8, 0), ("f104v.27", 1, 0), ("f115r.4", 8, 0)),
    "ckh": (("f78r.14", 3, 1), ("f104v.24", 5, 2), ("f81v.9", 4, 2)),
    "cth": (("f76v.14", 4, 0), ("f115r.15", 2, 1), ("f111r.38", 5, 1)),
    "cph": (("f81v.8", 6, 0), ("f114v.17", 3, 1)),
    "ii": (("f82r.9", 1, 4), ("f104v.19", 11, 1), ("f105v.13", 0, 2)),
    "iii": (("f76v.31", 3, 1), ("f76v.31", 1, 4), ("f106v.14", 5, 1)),
}
ORDER = (
    ("o", "a", "y", "d", "l", "r", "s", "i", "n", "m", "e", "q", "k", "t", "p", "f", "ch", "sh"),
    ("ckh", "cth", "cph", "cfh", "ii", "iii", "x", "v", "z", "169", "170", "171", "172"),
)
ENLARGED = 8
TRACED = 0.75
EDGE = 4
PAGE = (210, 297)
LEFT = 10
TOP = 22
FOOT = 11
BETWEEN = 8
LETTER_ROOM = 12
COUNT_ROOM = 10
GAP = 2
ROOM = 2.4
LARGEST = 0.21

Span = tuple[int, int]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, help="write the sheets of candidates into this folder")
    arguments = parser.parse_args()
    if arguments.candidates:
        sheets_of_candidates(arguments.candidates)
        return

    samples = {sign: [trimmed(sample) for sample in those] for sign, those in samples_of_signs().items()}
    scale = scale_that_fits(samples)
    print(f"scale: {scale:.3f} mm to a point of the scan, the same for every sign")
    seen = figure.counted()
    print("sign   samples  written  the samples in points of the scan")
    for sign, those in samples.items():
        print(f"{sign:6} {len(those):7}  {seen[figure.code(sign)]:7}  {' '.join(f'{sample.mask.shape[1]}x{sample.mask.shape[0]}' for sample in those)}")

    drawn = sheet(samples, {sign: seen[figure.code(sign)] for sign in samples}, scale)
    cairosvg.svg2pdf(bytestring=drawn.encode(), write_to=str(SHEET.with_suffix(".pdf")))
    cairosvg.svg2png(bytestring=drawn.encode(), write_to=str(SHEET.with_suffix(".png")), dpi=200)
    print(f"written: {SHEET}.pdf and .png")


def scale_that_fits(samples: dict[str, list[Sample]]) -> float:
    """
    The largest scale (mm to a point of the scan, LARGEST at most) at which every column of the table is no
    higher than the page allows and every row no wider than its column.
    """
    wide = (PAGE[0] - 2 * LEFT - BETWEEN) / 2
    high = PAGE[1] - TOP - FOOT
    by_height = min((high - len(signs) * ROOM) / sum(max(sample.mask.shape[0] for sample in samples[sign]) for sign in signs) for signs in ORDER)
    by_width = min((wide - LETTER_ROOM - COUNT_ROOM - (len(those) + 1) * GAP) / (those[0].mask.shape[1] + sum(sample.mask.shape[1] for sample in those)) for those in samples.values())
    return min(by_height, by_width, LARGEST)


def samples_of_signs() -> dict[str, list[Sample]]:
    """
    The samples of every sign of the table in its order: those chosen of the candidates, then where
    alphabet_figure.py found the sign by eye (when no candidate was chosen), the wheel and the column.
    """
    chosen = chosen_candidates()
    samples: dict[str, list[Sample]] = {}
    for sign in (sign for column in ORDER for sign in column):
        samples[sign] = [Sample(np.asarray(candidate.tile), candidate.dark, candidate.mask) for candidate in chosen.get(sign, [])]
        if sign in FROM_PICTURE:
            samples[sign].append(from_picture(*FROM_PICTURE[sign]))
        by_eye = [from_box(*figure.SIGNS[sign])] if sign in figure.SIGNS and not samples[sign] else []
        on_row = [from_row(place) for place in ON_ROW.get(sign, ())]
        samples[sign] += on_row + by_eye if sign in ROW_FIRST else by_eye + on_row
        samples[sign] += from_column(sign, FROM_COLUMN.get(sign, 0))
    return samples


def chosen_candidates() -> dict[str, list[Candidate]]:
    files = {}
    for file in BOXES.glob("*.json"):
        for page in json.loads(file.read_text())["pages"]:
            files[page["page"]] = file.stem

    wanted = sorted({files[locus.split(".")[0]] for those in CHOSEN.values() for locus, _, _ in those})
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        found = {(candidate.sign, candidate.locus, candidate.word, candidate.place): candidate for page in pool.map(candidates_of_scan, wanted) for candidate in page}
    return {sign: [found[(sign, *address)] for address in those] for sign, those in CHOSEN.items()}


def from_box(scan: str, left: int, top: int, right: int, bottom: int) -> Sample:
    picture = Image.open(SCANS / scan).convert("RGB")
    dark = darkness(picture)[top:bottom, left:right]
    return Sample(np.asarray(picture)[top:bottom, left:right], dark, inked(dark, PALE), PALE)


def from_picture(left: int, top: int, right: int, bottom: int) -> Sample:
    """
    A sign cut from the old picture of the script (images/paralely/abeceda.png, the scan enlarged
    figure.ENLARGED times): made as small as the scan again; its ink is what is darker than the parchment
    of the cut (its 90th percentile of lightness), the largest piece of it.
    """
    cut = Image.open(figure.COMMON).convert("RGB").crop((left, top, right, bottom))
    small = cut.resize((cut.width // figure.ENLARGED, cut.height // figure.ENLARGED), Image.LANCZOS)
    grey = np.asarray(small.convert("L")).astype(int)
    dark = np.clip(np.percentile(grey, 90) - grey, 0, 255).astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(inked(dark).astype(np.uint8), connectivity=8)
    return Sample(np.asarray(small), dark, labels == 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA])))


def from_row(place: int) -> Sample:
    """
    The sign on that place of the second ring of the wheel of f57v, turned to the top of the wheel.
    """
    _, start, end = wheel.ring_items()["prstenec2"][place - 1]
    across, down = wheel.CENTRE
    outer, inner = ROW_RING
    span = (end - start) % 360
    half = round(math.radians(span) / 2 * (outer + inner) / 2) + ROW_MARGIN
    turned = Image.open(wheel.SCAN).convert("RGB").rotate(start + span / 2, center=(across, down), resample=Image.BICUBIC)
    cut = (slice(down - outer, down - inner), slice(across - half, across + half))
    dark = darkness(turned)[cut]
    ink = inked(dark)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(ink.astype(np.uint8), connectivity=8)
    beside = stats[:, cv2.CC_STAT_LEFT] == 0
    beside |= stats[:, cv2.CC_STAT_LEFT] + stats[:, cv2.CC_STAT_WIDTH] == ink.shape[1]
    beside |= stats[:, cv2.CC_STAT_TOP] > 0.75 * ink.shape[0]
    beside |= stats[:, cv2.CC_STAT_TOP] + stats[:, cv2.CC_STAT_HEIGHT] < 0.25 * ink.shape[0]
    return Sample(np.asarray(turned)[cut], dark, ink & ~np.isin(labels, np.flatnonzero(beside)))


def from_column(sign: str, wanted: int) -> list[Sample]:
    """
    The first `wanted` rows of the column of signs of f66r that hold the sign.
    """
    if not wanted:
        return []

    with COLUMN.open() as table:
        rows = [row for row in csv.DictReader(table, delimiter="\t") if row["druh"] == "znak" and row["text"] == sign][:wanted]

    picture = Image.open(SCANS / COLUMN_SCAN).convert("RGB")
    colour, dark = np.asarray(picture), darkness(picture)
    samples = []
    for row in rows:
        cut = (slice(int(row["y_horni"]) - COLUMN_OVER, int(row["y_dolni"]) + COLUMN_OVER), slice(*COLUMN_ACROSS))
        ink = inked(dark[cut])
        count, labels, stats, _ = cv2.connectedComponentsWithStats(ink.astype(np.uint8), connectivity=8)
        largest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        first, last = stats[largest, cv2.CC_STAT_LEFT], stats[largest, cv2.CC_STAT_LEFT] + stats[largest, cv2.CC_STAT_WIDTH]
        over = [piece for piece in range(1, count) if stats[piece, cv2.CC_STAT_LEFT] < last and stats[piece, cv2.CC_STAT_LEFT] + stats[piece, cv2.CC_STAT_WIDTH] > first]
        samples.append(Sample(colour[cut], dark[cut], np.isin(labels, over)))
    return samples


def inked(dark: np.ndarray, limit: int = DARKER) -> np.ndarray:
    return np.asarray(Image.fromarray(((dark > limit) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(SPECK))) > 0


def trimmed(sample: Sample) -> Sample:
    """
    The sample cut to its ink, with EDGE points above and below it and SIDE at the sides.
    """
    rows, columns = np.flatnonzero(sample.mask.any(axis=1)), np.flatnonzero(sample.mask.any(axis=0))
    cut = (slice(max(rows[0] - EDGE, 0), rows[-1] + 1 + EDGE), slice(max(columns[0] - SIDE, 0), columns[-1] + 1 + SIDE))
    return Sample(sample.colour[cut], sample.dark[cut], sample.mask[cut], sample.limit)


def sheet(samples: dict[str, list[Sample]], seen: dict[str, int], scale: float) -> str:
    """
    The table as an SVG of the size of the page, in mm. A row is as high as its highest sample; the drawing
    stands in a room as wide as the widest first sample, the samples follow one another.
    """
    wide = (PAGE[0] - 2 * LEFT - BETWEEN) / 2
    drawing_room = max(those[0].mask.shape[1] for those in samples.values()) * scale + GAP
    shapes = [
        f'<rect width="{PAGE[0]}" height="{PAGE[1]}" fill="#fff"/>',
        f'<text x="{LEFT}" y="12" font-family="DejaVu Sans" font-weight="bold" font-size="5">Písmo Voynichova rukopisu a jeho přepis (EVA)</text>',
    ]
    for column, signs in enumerate(ORDER):
        left = LEFT + column * (wide + BETWEEN)
        heads = (("písmeno", left), ("kresba", left + LETTER_ROOM), ("ukázky ze skenů", left + LETTER_ROOM + drawing_room))
        shapes += [f'<text x="{across:.2f}" y="{TOP - 2.2}" font-family="DejaVu Sans" font-size="2.3" fill="#555">{head}</text>' for head, across in heads]
        shapes.append(f'<text x="{left + wide}" y="{TOP - 2.2}" text-anchor="end" font-family="DejaVu Sans" font-size="2.3" fill="#555">v přepisu</text>')
        top = float(TOP)
        for sign in signs:
            high = max(sample.mask.shape[0] for sample in samples[sign]) * scale + ROOM
            middle = top + high / 2
            shapes.append(f'<line x1="{left}" y1="{top:.2f}" x2="{left + wide}" y2="{top:.2f}" stroke="#999" stroke-width="0.15"/>')
            shapes.append(f'<text x="{left + 1}" y="{middle + 1.8:.2f}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="5">{sign}</text>')
            first = samples[sign][0]
            shapes.append(traced(first, left + LETTER_ROOM, middle - first.mask.shape[0] * scale / 2, scale))
            across = left + LETTER_ROOM + drawing_room
            for sample in samples[sign]:
                shapes.append(picture(sample, across, middle - sample.mask.shape[0] * scale / 2, scale))
                across += sample.mask.shape[1] * scale + GAP
            shapes.append(f'<text x="{left + wide}" y="{middle + 1:.2f}" text-anchor="end" font-family="DejaVu Sans" font-size="2.6" fill="#333">{seen[sign]}×</text>')
            top += high
        shapes.append(f'<line x1="{left}" y1="{top:.2f}" x2="{left + wide}" y2="{top:.2f}" stroke="#999" stroke-width="0.15"/>')

    notes = (
        "Měřítko je v celé tabulce jedno. Kresba je obtažená první ukázka. Číslo vpravo: kolikrát znak stojí v celém přepisu.",
        "ii, iii: běh čárek je v přepisu jeden znak. 169 až 172 jsou znaky bez písmene; ty a v a x jsou z kola f57v, f i ze sloupce f66r.",
    )
    shapes += [f'<text x="{LEFT}" y="{PAGE[1] - 7 + 3.2 * line}" font-family="DejaVu Sans" font-size="2.3" fill="#333">{note}</text>' for line, note in enumerate(notes)]
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{PAGE[0]}mm" height="{PAGE[1]}mm" viewBox="0 0 {PAGE[0]} {PAGE[1]}">' + "".join(shapes) + "</svg>"


def picture(sample: Sample, left: float, top: float, scale: float) -> str:
    high, across = sample.mask.shape
    enlarged = Image.fromarray(sample.colour).resize((across * ENLARGED_SHEET, high * ENLARGED_SHEET), Image.LANCZOS)
    written = io.BytesIO()
    enlarged.save(written, format="PNG")
    return f'<image x="{left:.2f}" y="{top:.2f}" width="{across * scale:.2f}" height="{high * scale:.2f}" xlink:href="data:image/png;base64,{base64.b64encode(written.getvalue()).decode()}"/>'


def traced(sample: Sample, left: float, top: float, scale: float) -> str:
    """
    The ink of the sample as black curves: its darkness (a little around the ink too, so the edge is that of
    the scan and not of the mask) enlarged ENLARGED times, smoothed and traced.
    """
    around = cv2.dilate(sample.mask.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    soft = cv2.resize((sample.dark * around).astype(np.float32), None, fx=ENLARGED, fy=ENLARGED, interpolation=cv2.INTER_CUBIC)
    soft = cv2.GaussianBlur(soft, (0, 0), ENLARGED / 3)
    path = []
    for curve in potrace.Bitmap(soft <= TRACED * sample.limit).trace(turdsize=SPECKS * ENLARGED * ENLARGED):
        path.append(f"M{curve.start_point.x:.1f},{curve.start_point.y:.1f}")
        for segment in curve.segments:
            if segment.is_corner:
                path.append(f"L{segment.c.x:.1f},{segment.c.y:.1f}L{segment.end_point.x:.1f},{segment.end_point.y:.1f}")
            else:
                path.append(f"C{segment.c1.x:.1f},{segment.c1.y:.1f} {segment.c2.x:.1f},{segment.c2.y:.1f} {segment.end_point.x:.1f},{segment.end_point.y:.1f}")
        path.append("z")
    return f'<path transform="translate({left:.2f},{top:.2f}) scale({scale / ENLARGED:.5f})" fill="#000" fill-rule="evenodd" d="{"".join(path)}"/>'


def sheets_of_candidates(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    names = sorted(file.stem for file in BOXES.glob("*.json"))
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        found = [candidate for page in pool.map(candidates_of_scan, names) for candidate in page]

    print(f"scans {len(names)}, candidates {len(found)}")
    by_sign: dict[str, list[Candidate]] = {}
    for candidate in found:
        by_sign.setdefault(candidate.sign, []).append(candidate)

    listed = {}
    for sign, those in sorted(by_sign.items(), key=lambda item: -len(item[1])):
        shown = spread(sorted(those, key=lambda candidate: -candidate.darkness))
        listed[sign] = [[candidate.locus, candidate.word, candidate.place] for candidate in shown]
        contact_sheet(shown).save(folder / f"{sign}.png")
        print(f"  {sign:5} {len(those):5} candidates on {len({candidate.locus.split('.')[0] for candidate in those})} pages")

    (folder / "candidates.json").write_text(json.dumps(listed, indent=1))


def spread(ordered: list[Candidate]) -> list[Candidate]:
    """
    The first SHOWN of the candidates, no more than PER_PAGE from one page.
    """
    taken: list[Candidate] = []
    for candidate in ordered:
        page = candidate.locus.split(".")[0]
        if sum(1 for other in taken if other.locus.split(".")[0] == page) < PER_PAGE:
            taken.append(candidate)
    return taken[:SHOWN]


def contact_sheet(shown: list[Candidate]) -> Image.Image:
    font = ImageFont.truetype(BOLD, 15)
    tiles = [candidate.tile.resize((candidate.tile.width * ENLARGED_SHEET, candidate.tile.height * ENLARGED_SHEET), Image.LANCZOS) for candidate in shown]
    cell = (max(max(tile.width for tile in tiles) + 16, 150), max(tile.height for tile in tiles) + 26)
    across = 12
    sheet = Image.new("RGB", (cell[0] * across, cell[1] * ((len(tiles) + across - 1) // across)), "white")
    pen = ImageDraw.Draw(sheet)
    for place, (candidate, tile) in enumerate(zip(shown, tiles)):
        left, top = cell[0] * (place % across), cell[1] * (place // across)
        sheet.paste(tile, (left + 8, top + 22))
        pen.text((left + 8, top + 2), f"{place} {candidate.text}", fill="black", font=font)
    return sheet


def candidates_of_scan(name: str) -> list[Candidate]:
    stored = json.loads((BOXES / f"{name}.json").read_text())
    passed = [page for page in stored["pages"] if page["status"] == "ok"]
    if not passed:
        return []

    texts = clean_texts()
    scan = Image.open(SCANS / stored["scan"]).convert("RGB")
    colour = np.asarray(scan)
    dark = darkness(scan)
    found = []
    for page in passed:
        for line in page["lines"]:
            parts = texts.get(line["locus"], [])
            if len(parts) == len(line["polygons"]):
                first = 0
                for words, polygon in zip(parts, line["polygons"]):
                    found += candidates_of_line(line["locus"], first, words, straightened(colour, dark, polygon))
                    first += len(words)
    return found


def clean_texts() -> dict[str, list[list[str]]]:
    """
    The lines of the transliteration that hold nothing but letters and spaces, each as its parts between
    drawings and a part as its words. An uncertain space (a comma) is read as no space.
    """
    texts = {}
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = LOCUS.match(raw)
        if locus:
            parts = re.sub(r"<[%$]>|<!.*?>", "", locus[2]).strip().split("<->")
            if all(re.fullmatch(r"[a-z.,]+", part) for part in parts):
                texts[locus[1]] = [[word.replace(",", "") for word in part.split(".") if word.replace(",", "")] for part in parts]
    return texts


def darkness(scan: Image.Image) -> np.ndarray:
    """
    By how much every point of the scan is darker than the parchment around it (the scan blurred over
    AROUND points); nothing where it is lighter.
    """
    grey = scan.convert("L")
    around = np.asarray(grey.filter(ImageFilter.GaussianBlur(AROUND))).astype(int)
    return np.clip(around - np.asarray(grey).astype(int), 0, 255).astype(np.uint8)


def straightened(colour: np.ndarray, dark: np.ndarray, polygon: list[list[int]]) -> Strip:
    """
    The box of a line laid straight: every column of the box moved up or down so that its upper edge is at
    one height, with HIGHER of the height of the box added above and below. A polygon lists the upper edge
    from the left and then the lower one from the right.
    """
    half = len(polygon) // 2
    upper, lower = np.array(polygon[:half]), np.array(polygon[half:][::-1])
    across = np.arange(upper[0][0], upper[-1][0])
    tops = np.interp(across, upper[:, 0], upper[:, 1])
    height = int(np.median(np.interp(across, lower[:, 0], lower[:, 1]) - tops))
    over = round(HIGHER * height)
    rows = np.clip(np.round(tops)[None, :].astype(int) + np.arange(-over, height + over)[:, None], 0, colour.shape[0] - 1)
    columns = np.clip(across, 0, colour.shape[1] - 1)[None, :]
    spots = np.asarray(Image.fromarray(((dark[rows, columns] > DARKER) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(SPECK))) > 0
    return Strip(colour[rows, columns], dark[rows, columns], spots)


def candidates_of_line(locus: str, first: int, words: list[str], strip: Strip) -> list[Candidate]:
    own = own_ink(strip.ink)
    spans = words_among(runs_of(own.any(axis=0)), [sum(asked for _, asked in strokes_of(word)) for word in words])
    found = []
    for place, (word, span) in enumerate(zip(words, spans)):
        if span:
            found += candidates_of_word(locus, first + place, word, strip, own, span)
    return found


def candidates_of_word(locus: str, word: int, text: str, strip: Strip, own: np.ndarray, span: Span) -> list[Candidate]:
    start, end = span
    signs = GLYPH.findall(text)
    strokes = strokes_of(text)
    pieces = pieces_of(own[:, start:end])
    if not pieces or len(pieces) > len(strokes):
        return []

    unit = (end - start) / sum(asked for _, asked in strokes)
    groups, _ = dealt([(last - first, 0) for _, first, last in pieces], [asked for _, asked in strokes], unit, 0.0, parted=True)
    asked_of = [sum(asked for _, asked in strokes[first:last]) * unit for first, last in groups]
    if not all(NARROWER * asked <= piece[2] - piece[1] <= WIDER * asked for piece, asked in zip(pieces, asked_of)):
        return []

    found = []
    for place, sign in enumerate(signs):
        mine = [number for number, (first, last) in enumerate(groups) if any(owner == place for owner, _ in strokes[first:last])]
        if any(owner != place for number in mine for owner, _ in strokes[groups[number][0] : groups[number][1]]):
            continue

        mask = np.zeros(own.shape, dtype=bool)
        for number in mine:
            mask[:, start:end] |= pieces[number][0]

        if mask[0].any() or mask[-1].any():
            continue

        cut = slice(max(start + pieces[mine[0]][1] - SIDE, 0), start + pieces[mine[-1]][2] + SIDE)
        found.append(Candidate(sign, locus, word, place, text, Image.fromarray(strip.colour[:, cut]), float(strip.dark[mask].mean()), strip.dark[:, cut], mask[:, cut]))
    return found


def strokes_of(word: str) -> list[tuple[int, float]]:
    """
    The strokes of a word from the left, each as the place of its sign in the word and the width it asks, in
    the widths of `o`: a sign is one stroke, a run of n strokes is n.
    """
    return [(place, WIDTHS.get(sign[0] if sign[0] == "i" else sign, 1.0)) for place, sign in enumerate(GLYPH.findall(word)) for _ in range(len(sign) if sign[0] == "i" else 1)]


def words_among(runs: list[Span], asked: list[float]) -> list[Span | None]:
    """
    The words of a line as their columns, None for a word that is not to be trusted: the runs of ink dealt
    to the words at the scale of SCALES that fits best; a word is trusted when it is between WORD_NARROWER
    and WORD_WIDER of the width it asks and a gap of SPACE_LEAST stands on either side of it.
    """
    if len(runs) < len(asked):
        return [None] * len(asked)

    base = (runs[-1][1] - runs[0][0]) / (sum(asked) + SPACE * (len(asked) - 1))
    widths = [(last - first, first - before[1]) for (first, last), before in zip(runs, [(0, runs[0][0])] + runs)]
    unit, (groups, _) = min(((base * scale, dealt(widths, asked, base * scale, GAP_WORTH)) for scale in SCALES), key=lambda tried: tried[1][1])
    if not groups:
        return [None] * len(asked)

    spans: list[Span | None] = []
    for (first, last), width in zip(groups, asked):
        start, end = runs[first][0], runs[last - 1][1]
        before = start - runs[first - 1][1] if first else math.inf
        after = runs[last][0] - end if last < len(runs) else math.inf
        fits = WORD_NARROWER * width * unit <= end - start <= WORD_WIDER * width * unit and min(before, after) >= SPACE_LEAST * unit
        spans.append((start, end) if fits else None)
    return spans


def dealt(things: list[tuple[int, int]], asked: list[float], unit: float, gap_worth: float, parted: bool = False) -> tuple[list[Span], float]:
    """
    Two rows dealt to each other in their order, by widths, at the least cost.

    things are (width, gap before it) and asked the widths asked for, in units. Unless parted, the things
    are dealt to the asked ones: every asked one gets a run of things, as wide as it asks (the things and
    the gaps between them), and a wide gap before a run is worth gap_worth. When parted, it is the other
    way round: every thing gets a run of the asked ones and should be as wide as they ask together.

    Returns:
        For every asked one its things (or, parted, for every thing its asked ones) as the first place and
        the place behind the last, and the cost; no runs when it cannot be dealt.
    """
    many, few = (asked, things) if parted else (things, asked)
    best = [[math.inf] * (len(many) + 1) for _ in range(len(few) + 1)]
    back = [[0] * (len(many) + 1) for _ in range(len(few) + 1)]
    best[0][0] = 0.0
    for group in range(1, len(few) + 1):
        for last in range(group, len(many) - (len(few) - group) + 1):
            for first in range(last - 1, group - 2, -1):
                if best[group - 1][first] == math.inf:
                    continue

                if parted:
                    have, want = things[group - 1][0], sum(asked[first:last]) * unit
                else:
                    have, want = sum(width for width, _ in things[first:last]) + sum(gap for _, gap in things[first + 1 : last]), asked[group - 1] * unit
                    if have > WIDEST * want:
                        break

                cost = best[group - 1][first] + math.log(max(have, 1) / want) ** 2
                if not parted and first:
                    cost -= gap_worth * min(things[first][1] / unit, 1.5)
                if cost < best[group][last]:
                    best[group][last], back[group][last] = cost, first

    if best[len(few)][len(many)] == math.inf:
        return [], math.inf

    groups, last = [], len(many)
    for group in range(len(few), 0, -1):
        groups.append((back[group][last], last))
        last = back[group][last]
    return groups[::-1], best[len(few)][len(many)]


def pieces_of(ink: np.ndarray) -> list[tuple[np.ndarray, int, int]]:
    """
    The pieces of joined ink of a word from the left, each as its mask, its first column and the column
    behind its last. Two pieces of which one stands over OVER of the width of the other are one piece;
    specks under SMALLEST points are left out.
    """
    count, labels, stats, _ = cv2.connectedComponentsWithStats(ink.astype(np.uint8), connectivity=8)
    spans = sorted((int(stats[piece, cv2.CC_STAT_LEFT]), int(stats[piece, cv2.CC_STAT_LEFT] + stats[piece, cv2.CC_STAT_WIDTH]), piece) for piece in range(1, count) if stats[piece, cv2.CC_STAT_AREA] >= SMALLEST)
    joined: list[tuple[np.ndarray, int, int]] = []
    for first, last, piece in spans:
        mask = labels == piece
        if joined and min(last, joined[-1][2]) - first >= OVER * min(last - first, joined[-1][2] - joined[-1][1]):
            joined[-1] = (joined[-1][0] | mask, joined[-1][1], max(last, joined[-1][2]))
        else:
            joined.append((mask, first, last))
    return joined


def own_ink(ink: np.ndarray) -> np.ndarray:
    """
    The ink of a strip without the pieces that only reach into it from the line above or below: a piece
    that touches the upper or the lower edge and is shorter than REACHING of the height of the strip.
    """
    count, labels, stats, _ = cv2.connectedComponentsWithStats(ink.astype(np.uint8), connectivity=8)
    reaching = [piece for piece in range(1, count) if (stats[piece, cv2.CC_STAT_TOP] == 0 or stats[piece, cv2.CC_STAT_TOP] + stats[piece, cv2.CC_STAT_HEIGHT] == ink.shape[0]) and stats[piece, cv2.CC_STAT_HEIGHT] < REACHING * ink.shape[0]]
    return ink & ~np.isin(labels, reaching)


def runs_of(inked: np.ndarray) -> list[Span]:
    """
    The runs of columns with ink, each as its first column and the column behind its last.
    """
    edges = np.flatnonzero(np.diff(np.concatenate([[0], inked.astype(np.int8), [0]])))
    return [(int(first), int(last)) for first, last in zip(edges[::2], edges[1::2])]


@dataclass
class Strip:
    colour: np.ndarray
    dark: np.ndarray
    ink: np.ndarray


@dataclass
class Sample:
    colour: np.ndarray
    dark: np.ndarray
    mask: np.ndarray
    limit: int = DARKER


@dataclass
class Candidate:
    sign: str
    locus: str
    word: int
    place: int
    text: str
    tile: Image.Image
    darkness: float
    dark: np.ndarray
    mask: np.ndarray


if __name__ == "__main__":
    main()
