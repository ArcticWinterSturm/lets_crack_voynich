"""
Are the pairs of marks in the rings of f57v a substitution? (RemoteFox, 6 Oct 2026)

In rings 1 and 3 of f57v single glyphs stand in twos and threes between the words (`o d soefchees`,
`l g sos`, `f o rkedam`, `s y daiir`, `a r opaiin`). Two questions about them, asked of the running text of
the manuscript, and one picture.

Where do the glyphs of the marks stand in words: at the start, at the end, inside? A pair read as "a glyph of
the start, a glyph of the end" would show here.

Is a pair a rule "write the second in place of the first"? Then words that differ only by that swap should
be common: of the kinds of word beginning (or ending) with the first glyph, the share that have a twin with
the second glyph in its place, against the same share for every ordered pair of glyphs that begin (or end)
at least KINDS kinds of word. Counted in both directions.

All five forms of the text; paragraph text only, f57v left out. The picture marks the groups on the scan.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_mark_pairs.py > f57v_mark_pairs_run.txt
"""

from __future__ import annotations

import csv
import math
import corpus
import metrics
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter

RINGS_TABLE = Path("f57v_prstence.tsv")
SCAN = Path("scans/f57v.jpg")
PICTURE = Path("../images/znacky/f57v_dvojice.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CENTRE = (1728.0, 1459.0)
BANDS = {1: (1066, 1190), 3: (672, 788)}
FRAME = 1290
WIDTH = 1800
MARK = (210, 30, 30, 95)
WORD = (240, 170, 0, 70)
SHARED = (0, 60, 190, 255)
KINDS = 20
PAGE = "f57v"

Word = tuple[str, ...]
Group = tuple[int, tuple[str, ...], float, float, list[tuple[str, float, float]]]


def main() -> None:
    groups = mark_groups()
    print("groups of single glyphs and the words after them")
    for ring, marks, start, end, words in groups:
        print(f"  ring {ring}  [{' '.join(marks)}]  {start:5.1f}-{end:5.1f}  {' '.join(word for word, _, _ in words)}")

    pairs = sorted({pair for _, marks, _, _, _ in groups for pair in zip(marks, marks[1:])})
    glyphs = sorted({glyph for _, marks, _, _, _ in groups for glyph in marks})
    for stack, layers in metrics.STACKS.items():
        text = Counter(
            tuple(word)
            for token in corpus.tokens()
            if token.kind == "P" and token.page != PAGE
            for word in corpus.words_of(token, layers)
        )
        print(f"\n=== {stack}: {sum(text.values())} words, {len(text)} kinds")
        report_places(glyphs, text)
        report_pairs(pairs, text)

    draw(groups)


def mark_groups() -> list[Group]:
    groups: list[Group] = []
    for ring in BANDS:
        items = [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in ring_rows() if int(row["prstenec"]) == ring]
        for i, (text, start, _) in enumerate(items):
            if not single(text) or (i and single(items[i - 1][0])):
                continue

            j = i
            while j + 1 < len(items) and single(items[j + 1][0]):
                j += 1
            k = j + 1
            while k < len(items) and not single(items[k][0]):
                k += 1
            groups.append((ring, tuple(item[0] for item in items[i : j + 1]), start, items[j][2], items[j + 1 : k]))

    return groups


def ring_rows() -> list[dict[str, str]]:
    with RINGS_TABLE.open() as table:
        return list(csv.DictReader(table, delimiter="\t"))


def single(text: str) -> bool:
    return len(text) == 1 or text.startswith("@")


def report_places(glyphs: list[str], text: Counter) -> None:
    print("  where the glyph stands in words (share of its occurrences)")
    print("  glyph     times   start     end  inside   alone")
    for glyph in glyphs:
        places: Counter = Counter()
        for word, times in text.items():
            for i, other in enumerate(word):
                if other == glyph:
                    places[place(i, len(word))] += times
        total = sum(places.values())
        if not total:
            print(f"  {glyph:8}      0")
            continue

        print(f"  {glyph:8} {total:6}  {places['start'] / total:6.1%}  {places['end'] / total:6.1%}  {places['inside'] / total:6.1%}  {places['alone'] / total:6.1%}")


def place(i: int, length: int) -> str:
    if length == 1:
        return "alone"
    if i == 0:
        return "start"
    if i == length - 1:
        return "end"
    return "inside"


def report_pairs(pairs: list[tuple[str, str]], text: Counter) -> None:
    print("  the pair as a swap: kinds with a twin / kinds, and the place among all ordered pairs of common glyphs")
    print("  pair      as a word  start a>b            start b>a            end a>b              end b>a")
    for a, b in pairs:
        cells = [told_swap(text, x, y, at) for at in (0, -1) for x, y in ((a, b), (b, a))]
        print(f"  {a + ' ' + b:8}  {text[(a, b)]:9}  " + "  ".join(f"{cell:19}" for cell in cells))


def told_swap(text: Counter, a: str, b: str, at: int) -> str:
    twins, kinds = swapped(text, a, b, at)
    if kinds < KINDS:
        return f"{twins}/{kinds} (few)"

    common = sorted({word[at] for word in text if len(word) > 2})
    shares = []
    for x in common:
        for y in common:
            if x != y:
                other_twins, other_kinds = swapped(text, x, y, at)
                if other_kinds >= KINDS:
                    shares.append(other_twins / other_kinds)
    above = sum(1 for share in shares if share > twins / kinds)
    return f"{twins}/{kinds} {above + 1}. of {len(shares)}"


def swapped(text: Counter, a: str, b: str, at: int) -> tuple[int, int]:
    kinds = [word for word in text if len(word) > 2 and word[at] == a]
    twins = sum(1 for word in kinds if with_glyph(word, b, at) in text)
    return twins, len(kinds)


def with_glyph(word: Word, glyph: str, at: int) -> Word:
    return (glyph, *word[1:]) if at == 0 else (*word[:-1], glyph)


def draw(groups: list[Group]) -> None:
    scan = Image.open(SCAN).convert("RGBA")
    layer = Image.new("RGBA", scan.size, (0, 0, 0, 0))
    pen = ImageDraw.Draw(layer)
    font = ImageFont.truetype(FONT, 44)
    for ring, marks, start, end, words in groups:
        inner, outer = BANDS[ring]
        pen.polygon(band(inner, outer, start - 0.6, end + 0.6), fill=MARK, outline=(170, 0, 0, 255))
        if words:
            pen.polygon(band(inner, outer, words[0][1] - 0.3, words[0][2] + 0.3), fill=WORD)
        if len(marks) > 1:
            pen.text(point(outer + 62 if ring == 1 else inner - 40, middle(start, end)), " ".join(marks), fill=(170, 0, 0, 255), font=font, anchor="mm")

    shared = Counter(marks for _, marks, _, _, _ in groups if len(marks) > 1)
    for ring, marks, start, end, _ in groups:
        if shared[marks] > 1 and ring == 1:
            pen.line([point(BANDS[3][0] - 20, middle(start, end)), point(BANDS[1][1] + 20, middle(start, end))], fill=SHARED, width=5)

    box = (int(CENTRE[0] - FRAME), int(CENTRE[1] - FRAME), int(CENTRE[0] + FRAME), int(CENTRE[1] + FRAME))
    picture = Image.alpha_composite(scan, layer).crop(box).convert("RGB")
    picture = picture.resize((WIDTH, WIDTH), Image.LANCZOS)
    picture.save(PICTURE, quality=88)


def middle(start: float, end: float) -> float:
    return start + (end - start) % 360 / 2


def band(inner: float, outer: float, start: float, end: float) -> list[tuple[float, float]]:
    span = (end - start) % 360
    steps = max(2, int(span) + 2)
    angles = [start + span * i / (steps - 1) for i in range(steps)]
    return [point(outer, angle) for angle in angles] + [point(inner, angle) for angle in reversed(angles)]


def point(radius: float, angle: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return CENTRE[0] + radius * math.sin(turn), CENTRE[1] - radius * math.cos(turn)


if __name__ == "__main__":
    main()
