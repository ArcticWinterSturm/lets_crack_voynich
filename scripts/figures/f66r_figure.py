"""
The leaf f66r with its transliteration written over the scan, for remotefox_analyza_kola.md
(images/teorie/f66r_sken_s_prepisem.jpg): over every word of the text its reading in Latin letters, over every
word of the column of words its reading, and beside every sign of the column of signs its reading.

Read      The sign of the column by the line f66r.70, the twenty-second (`c` in the transliteration and in the
          table of heights), is read `e` (READ; RemoteFox, 11 Oct 2026, as the sixteenth place of the row of
          the wheel: one bow, the same as `e`). Every script that takes the column through read_rows()
          gets that reading.
Where     The rows of the leaf (the words and the signs of the two columns, the lines of the text) come with
          their heights from data/f66r_sloupce.tsv, measured on the scan. Where a word stands along its line
          is found here from the ink: the band of a line is followed along the line (the lines of this leaf
          sink to the right; the slope is that of the start of the line, evened with the lines around it,
          and the band then moves with the ink), the ink of the band is laid down on the line, and of its
          gaps one fewer than the line has words is taken for the spaces: the choice at which every word is
          about as wide as its letters ask and the gaps taken are wide.
Reading   The lines of the text as RemoteFox read them himself from paper (papir_prepis.txt, the page
          remotefox_f66r_alt_prepis.md; since 11 Oct 2026), in his notation: a bench and a gallows in a bench
          in round brackets, an uncertain reading in braces, a comma for an uncertain space, |p| for the tall
          letter that opens a paragraph. The words of a line are his words, so the line is cut where he cuts
          it. The label by the drawing at the foot is not in his transliteration and stays as
          data/ZL3b-n.txt has it, with its g read m (the sign g is a m; RemoteFox, 12 Oct 2026). The two columns are read as the table has them (sals and qor, as he reads
          them). read_lines() still gives the lines of ZL to the scripts that measure.
Colours   Words blue, single signs red, signs written by a number violet, as on the pictures of the wheel.
Ink       A point of the scan is ink when it is darker by DARKER than the parchment around it. A line is
          followed and its gaps are looked for in a paler ink (darker by PALE), because parts of some lines
          have faded.
Text      Behind the table of checks the paper transliteration is printed as a table for the page: a row
          for each row of the file, with the number of the line of text, the word of the first column, the
          sign of the second and a cell for each word of the line. The notes of the file (#) are left to the
          file.
Checks    For every line the narrowest gap taken for a space and the widest gap left inside a word are
          printed; where the two are close the line may be cut wrongly and has to be looked at on the picture.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_figure.py > f66r_figure_run.txt
"""

from __future__ import annotations

import re
import csv
import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from PIL import ImageFilter
from dataclasses import dataclass
from f57v_reading import NUMBERED
from figures.theory_page_figures import MONO
from figures.theory_page_figures import single
from figures.theory_page_figures import WORD_INK
from figures.theory_page_figures import MARKED_INK

SCAN = Path("scans/f66r.jpg")
ROWS = Path("f66r_sloupce.tsv")
TRANSLITERATION = Path("ZL3b-n.txt")
PAPER = Path("../papir_prepis.txt")
PAPER_SIGN = 8
PAPER_TEXT = 14
NOTATION = re.compile(r"[(){}|/]")
PICTURE = Path("../images/teorie/f66r_sken_s_prepisem.jpg")
LEAF = "f66r"
READ = {("znak", 22): "e"}
DARKER = 26
PALE = 15
AROUND = 24
SPECK = 5
FILLED = 3
SHOWN = (40, 170, 2420, 3560)
WORDS_COLUMN = (75, 268)
WORD_ENDS = 22
SIGNS_COLUMN = (235, 380)
TEXT_LEFT = 335
TEXT_RIGHT = 2340
BAND = 11
CORE = 6
STEP = 120
SWAY = 4
REACH = 17
SPAN = 700
FLOOR = 400
CLOSE = 34
NEIGHBOURS = 2
SLOPES = tuple(step * 0.002 for step in range(-5, 21))
NARROWEST = 5
GAP_WORTH = 1.2
WIDTHS = {"i": 0.5, "e": 0.7, "n": 0.8, "r": 0.8, "l": 0.9, "k": 1.25, "t": 1.25, "p": 1.25, "f": 1.25, "m": 1.3, ",": 0.8, "'": 0.0, **dict.fromkeys("(){}|/", 0.0)}
SIGN_ENDS = 10
LINE_ENDS = 60
AFTER = 60
SPECK_GAP = 15
SPECKS = 20
SPOT = 6
LETTER = 26
WIDE = 0.602
FOOT = (150, 3040, 1100, 3220)
ALONE = 45


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    ink = inked(scan, DARKER)
    pale = inked(scan, PALE)
    rows = read_rows()
    readings = read_lines()
    paper = read_paper()
    if len(paper) != len(readings):
        raise ValueError(f"{PAPER} has {len(paper)} lines of text, the transliteration {len(readings)}")

    sheet = scan.copy()
    pen = ImageDraw.Draw(sheet)

    words = []
    for row in rows["slovo"]:
        left, right = extent(ink, row, WORDS_COLUMN, WORD_ENDS, widest=True)
        words.append((row, right))
        label(pen, row.text, left, row.top - 5, right - left, "ls", WORD_INK)

    signs = []
    for row in rows["znak"]:
        beside = [right for word, right in words if word.top <= row.bottom and word.bottom >= row.top]
        left, right = extent(ink, row, (max([SIGNS_COLUMN[0]] + [edge + 6 for edge in beside]), SIGNS_COLUMN[1]), SIGN_ENDS)
        signs.append((row, right))
        colour = NUMBERED if "@" in row.text else MARKED_INK
        if beside and left - max(beside) < CLOSE:
            label(pen, row.text, (left + right) / 2, row.top - 3, 20, "ms", colour)
        else:
            label(pen, row.text, left - 7, row.middle, 30, "rm", colour)

    print("| řádek | slov | mezer v inkoustu | nejužší mezera vzatá za mezeru | nejširší mezera uvnitř slova | čtení |")
    print("|---|---|---|---|---|---|")
    starts = [max([TEXT_LEFT] + [right + 8 for sign, right in signs if sign.top <= row.bottom and sign.bottom >= row.top]) for row in rows["radek"]]
    slopes = [slope_of(pale, start, row.middle) for row, start in zip(rows["radek"], starts)]
    for place, (row, start, (locus, _), words) in enumerate(zip(rows["radek"], starts, readings, paper)):
        around = slopes[max(place - NEIGHBOURS, 0) : place + NEIGHBOURS + 1]
        written(pen, ink, pale, locus, words, start, TEXT_RIGHT, row.middle, float(np.median(around)))

    locus, words = foot_reading()
    left, top, right, bottom = FOOT
    height = top + int(np.argmax(ink[top:bottom, left:right].sum(axis=1)))
    written(pen, ink, pale, locus, words, left, right, height, slope_of(pale, left, height))

    sheet.crop(SHOWN).save(PICTURE, quality=88)
    paper_table()


def transcript(rows: dict[str, list[Row]], readings: list[tuple[str, list[str]]], foot: str) -> None:
    """
    The leaf as plain text in three columns, the word of the first column, the sign of the second and the
    line of the text, as they stand on the scan. A sign and a line go on one row when they pair off in
    height (paired_off); a word of the first column goes on the row of the sign nearest to it. An empty row
    parts the paragraphs; the label by the drawing at the foot of the leaf comes last.
    """
    signs = rows["znak"]
    beside = {min(range(len(signs)), key=lambda place: abs(signs[place].middle - word.middle)): word.text for word in rows["slovo"]}
    ends = paragraph_ends()
    print("### Přepis listu\n")
    print("```")
    for sign, line in paired_off(rows):
        word = beside.get(sign, "") if sign is not None else ""
        shown = signs[sign].text.replace("@", "").replace(";", "") if sign is not None else ""
        written = " ".join(readings[line][1]) if line is not None else ""
        print(f"{word:<8}{shown:<5}{written}".rstrip())
        if line is not None and readings[line][0] in ends:
            print()
    print(f"{'':<13}{foot}")
    print("```\n")


def paired_off(rows: dict[str, list[Row]]) -> list[tuple[int | None, int | None]]:
    """
    The signs of the second column and the lines of the text paired off in height, from the top of the leaf
    down: the pairing of the two columns in their order with the least sum of distances, a sign or a line
    left alone costing ALONE points. A pair is the place of the sign and the place of the line, None for the
    one that is missing.
    """
    signs, lines = rows["znak"], rows["radek"]
    cost = [[0.0] * (len(lines) + 1) for _ in range(len(signs) + 1)]
    for sign in range(len(signs) + 1):
        for line in range(len(lines) + 1):
            if sign or line:
                ways = []
                if sign:
                    ways.append(cost[sign - 1][line] + ALONE)
                if line:
                    ways.append(cost[sign][line - 1] + ALONE)
                if sign and line:
                    ways.append(cost[sign - 1][line - 1] + abs(signs[sign - 1].middle - lines[line - 1].middle))
                cost[sign][line] = min(ways)

    paired, sign, line = [], len(signs), len(lines)
    while sign or line:
        if sign and line and cost[sign][line] == cost[sign - 1][line - 1] + abs(signs[sign - 1].middle - lines[line - 1].middle):
            sign, line = sign - 1, line - 1
            paired.append((sign, line))
        elif sign and cost[sign][line] == cost[sign - 1][line] + ALONE:
            sign -= 1
            paired.append((sign, None))
        else:
            line -= 1
            paired.append((None, line))

    return paired[::-1]


def paragraph_ends() -> set[str]:
    """
    The loci of the leaf whose line ends a paragraph.
    """
    ends = set()
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = re.match(rf"<({LEAF}\.\d+),", raw)
        if locus and "<$>" in raw:
            ends.add(locus[1])

    return ends


def inked(scan: Image.Image, darker: int) -> np.ndarray:
    """
    Where the scan holds ink: a point darker by `darker` than the parchment around it (the scan blurred over
    AROUND points). The ink of this leaf is pale in places, so one limit of darkness for the whole leaf loses
    the ends of some lines. Single dark points of the parchment are taken out (a median over SPECK points).
    """
    grey = scan.convert("L")
    around = np.asarray(grey.filter(ImageFilter.GaussianBlur(AROUND))).astype(int)
    dark = Image.fromarray((np.asarray(grey).astype(int) < around - darker).astype(np.uint8) * 255)
    return np.asarray(dark.filter(ImageFilter.MedianFilter(SPECK))) > 0


def written(pen: ImageDraw.ImageDraw, ink: np.ndarray, pale: np.ndarray, locus: str, words: list[str], start: int, end: int, height: float, slope: float) -> None:
    """
    One line of the text: its words found in the ink and the reading of each written over it.
    """
    heights = followed(pale, start, end, height, slope)
    filled = inked_columns(pale, heights, start, end)
    gaps = [(int(before), int(after)) for before, after in zip(filled, filled[1:]) if after - before > NARROWEST]
    taken = fitted(words, int(filled[0]), int(filled[-1]), gaps)
    edges = [int(filled[0])] + [edge for gap in taken for edge in gap] + [int(filled[-1])]
    for word, left, right in zip(words, edges[::2], edges[1::2]):
        middle = (left + right) // 2
        label(pen, word, start + middle, heights[middle] - BAND - 9, right - left, "ms")

    narrowest = min((after - before - 1 for before, after in taken), default=0)
    widest = max((after - before - 1 for before, after in gaps if (before, after) not in taken), default=0)
    print(f"| {locus} | {len(words)} | {len(gaps)} | {narrowest} | {widest} | {' '.join(words)} |")


def inked_columns(pale: np.ndarray, heights: np.ndarray, start: int, end: int) -> np.ndarray:
    """
    The points along a line, counted from `start`, where its band holds ink. The line ends at the first gap
    behind which too little ink is left to be writing: under AFTER points behind a gap wider than LINE_ENDS
    (the tail of a line below), under SPECKS points behind a gap wider than SPECK_GAP (the grain of the
    parchment by the right edge, which the pale ink takes for ink).
    """
    columns = np.array([pale[round(heights[place]) - BAND : round(heights[place]) + BAND + 1, start + place].sum() for place in range(end - start)])
    filled = np.flatnonzero(columns >= FILLED)
    wide = np.diff(filled)
    for place in np.flatnonzero(wide > SPECK_GAP):
        left = len(filled) - place - 1
        if left < SPECKS or (wide[place] > LINE_ENDS and left < AFTER):
            return filled[: place + 1]

    return filled


def fitted(words: list[str], first: int, last: int, gaps: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """
    The gaps of a line that part its words: of all the ways to take one gap fewer than there are words, the
    one where every word is about as wide as its letters ask and the gaps taken are wide. A word is as wide
    as the sum of WIDTHS of its letters, scaled to the ink of the whole line.
    """
    if len(words) == 1:
        return []

    if len(gaps) < len(words) - 1:
        raise ValueError(f"{len(gaps)} gaps for {len(words)} words: {' '.join(words)}")

    asked = [sum(WIDTHS.get(letter, 1.0) for letter in word) for word in words]
    scale = (last - first - sum(after - before for before, after in gaps) * 0.5) / sum(asked)
    best: dict[tuple[int, int], tuple[float, list[int]]] = {(0, -1): (0.0, [])}
    for word in range(len(words) - 1):
        reached: dict[tuple[int, int], tuple[float, list[int]]] = {}
        for (_, before), (cost, path) in best.items():
            left = gaps[before][1] if before >= 0 else first
            for place in range(before + 1, len(gaps) - (len(words) - 2 - word)):
                wide = gaps[place][0] - left
                gap = gaps[place][1] - gaps[place][0]
                total = cost + ((wide - asked[word] * scale) / scale) ** 2 - GAP_WORTH * gap / scale
                if (word + 1, place) not in reached or total < reached[(word + 1, place)][0]:
                    reached[(word + 1, place)] = (total, path + [place])
        best = reached

    closing = {key: (cost + ((last - gaps[key[1]][1] - asked[-1] * scale) / scale) ** 2, path) for key, (cost, path) in best.items()}
    return [gaps[place] for place in min(closing.values())[1]]


def followed(ink: np.ndarray, start: int, end: int, height: float, slope: float) -> np.ndarray:
    """
    The height of the middle of a line at every point from `start` to `end`: the line runs at its slope, and
    from window to window the band moves up or down by SWAY points at most, toward the middle of the ink
    that lies within REACH points above and below it. A window with under FLOOR points of ink there moves
    nothing (the line has ended, and the ink is the tails of the lines above and below).
    """
    across = np.arange(start, end)
    heights = height + slope * (across - start)
    reach = np.arange(-REACH, REACH + 1)
    marks = []
    moved = 0
    for left in range(0, end - start, STEP):
        window = slice(left, left + STEP)
        rows = np.rint(heights[window]).astype(int) + moved
        weights = np.array([ink[rows + shift, across[window]].sum() for shift in reach])
        if weights.sum() >= FLOOR:
            moved += int(np.clip(round(float((weights * reach).sum() / weights.sum())), -SWAY, SWAY))
        marks.append((left + STEP / 2, float(heights[window].mean()) + moved))

    return np.interp(np.arange(end - start), [place for place, _ in marks], [mark for _, mark in marks])


def slope_of(ink: np.ndarray, start: int, height: float) -> float:
    """
    The slope of a line over its first SPAN points: the one of SLOPES along which the narrow middle band
    holds the most ink. Only the start of the line is used, because a short line has no ink further on.
    """
    across = np.arange(start, start + SPAN)
    return max(SLOPES, key=lambda slope: held(ink, np.rint(height + slope * (across - start)).astype(int), across))


def held(ink: np.ndarray, rows: np.ndarray, across: np.ndarray) -> int:
    return int(sum(ink[rows + core, across].sum() for core in range(-CORE, CORE + 1)))


def extent(ink: np.ndarray, row: Row, column: tuple[int, int], ends: int, widest: bool = False) -> tuple[int, int]:
    """
    Where the ink of a row of a column starts and ends between the edges of the column. Spots of ink
    narrower than SPOT points do not count (specks), and a gap `ends` points wide parts the ink into pieces:
    the first piece is taken (what stands behind it belongs to the next column or to the text), or the
    widest one (a word of the first column, which has the shadow of the fold before it).
    """
    filled = np.flatnonzero(ink[row.top : row.bottom + 1, column[0] : column[1]].sum(axis=0))
    spots = [spot for spot in np.split(filled, np.flatnonzero(np.diff(filled) > 2) + 1) if len(spot) >= SPOT]
    pieces = [[spots[0]]]
    for spot in spots[1:]:
        if spot[0] - pieces[-1][-1][-1] > ends:
            pieces.append([])
        pieces[-1].append(spot)

    piece = max(pieces, key=lambda piece: sum(len(spot) for spot in piece)) if widest else pieces[0]
    return column[0] + int(piece[0][0]), column[0] + int(piece[-1][-1])


def label(pen: ImageDraw.ImageDraw, text: str, across: float, down: float, room: float, anchor: str, colour: str | None = None, letter: int = LETTER, halo: int = 4) -> None:
    shown = text.replace("@", "").replace(";", "")
    colour = colour or (MARKED_INK if single(NOTATION.sub("", text)) else WORD_INK)
    size = min(letter, max(14, (room + 24) / (WIDE * len(shown))))
    pen.text((across, down), shown, font=ImageFont.truetype(MONO, round(size)), fill=colour, anchor=anchor, stroke_width=halo, stroke_fill="#ffffff")


def read_rows() -> dict[str, list[Row]]:
    """
    The rows of the leaf from the table of heights, the text of a sign of the column replaced where READ says
    the project reads it otherwise than the transliteration.
    """
    rows: dict[str, list[Row]] = {}
    with ROWS.open() as table:
        for row in csv.DictReader(table, delimiter="\t"):
            text = READ.get((row["druh"], int(row["poradi"])), row["text"])
            rows.setdefault(row["druh"], []).append(Row(numbered(text) if row["druh"] == "znak" else text, int(row["y_stred"]), int(row["y_horni"]), int(row["y_dolni"])))

    return rows


def numbered(text: str) -> str:
    return f"@{text};" if text.isdigit() else text


def read_lines() -> list[tuple[str, list[str]]]:
    """
    The lines of paragraphs of the leaf, each as its locus and its words; a word ends at a certain space.
    """
    return [(locus, words) for locus, kind, words in loci() if kind == "P"]


def paper_table() -> None:
    """
    The paper transliteration as a table of Markdown: a row of the file with a sign and no line gives a row
    with no number.
    """
    rows = [(row[:PAPER_SIGN].strip(), row[PAPER_SIGN:PAPER_TEXT].strip(), row[PAPER_TEXT:].split()) for row in PAPER.read_text(encoding="utf-8").splitlines() if row.strip() and not row.startswith("#")]
    wide = max(len(words) for _, _, words in rows)
    print("### Přepis listu\n")
    print("| ř. | slovo | znak | " + " | ".join(str(place) for place in range(1, wide + 1)) + " |")
    print("|---|---|---|" + "---|" * wide)
    line = 0
    for word, sign, words in rows:
        line += bool(words)
        cells = [str(line) if words else "", word, sign] + words + [""] * (wide - len(words))
        print("| " + " | ".join(cell if cell.isdigit() or not cell else "`" + cell.replace("|", "\\|") + "`" for cell in cells) + " |")
    print()


def read_paper() -> list[list[str]]:
    """
    The lines of the text as the paper transliteration has them, each as its words in the notation of the
    file. A row of the file holds the word of the first column, the sign of the second and, from the
    PAPER_TEXT-th character on, the line; a row with a sign and no line, an empty row and a note (#) hold no
    line.
    """
    rows = [row[PAPER_TEXT:].split() for row in PAPER.read_text(encoding="utf-8").splitlines() if not row.startswith("#")]
    return [words for words in rows if words]


def foot_reading() -> tuple[str, list[str]]:
    locus, words = next((locus, words) for locus, kind, words in reversed(loci()) if kind == "L")
    return locus, [word.replace("g", "m") for word in words]


def loci() -> list[tuple[str, str, list[str]]]:
    found = []
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = re.match(rf"<({LEAF}\.\d+),[^A-Za-z]*([A-Za-z])[^>]*>\s+(.*)", raw)
        if locus:
            text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", re.sub(r"<[^>]*>", "", locus[3]))
            text = re.sub(r"@(\d+);", r"\1", text).replace("{", "").replace("}", "")
            found.append((locus[1], locus[2], [word for word in text.strip().split(".") if word]))

    return found


@dataclass
class Row:
    text: str
    middle: int
    top: int
    bottom: int


if __name__ == "__main__":
    main()
