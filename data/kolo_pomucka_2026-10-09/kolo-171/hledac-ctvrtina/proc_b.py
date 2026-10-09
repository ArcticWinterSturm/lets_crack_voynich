"""
Procedure (b): is what a quarter of the wheel of f57v has of its own more common in the lines of f66r whose
sign names that quarter (the hypothesis of trial 7)?

Variants  The forms the book changes without a rule (ch or sh, k or t, p or f, one e or more): which of the
          two the quarter writes more often on rings 1, 3 and 4 (words and marks; words alone beside it),
          and which the line writes more often. A line fits when both lean the same way; a line or a
          quarter that leans neither way is left out.
Profile   The glyphs of the quarter (rings 1, 3 and 4) as a profile: which quarter's profile makes the
          glyphs of the line likeliest (counts smoothed by SMOOTH); the same with pairs of glyphs inside a
          word. A line fits when its own quarter is the likeliest of the four.
Ring 4    The words of ring 4 in the quarter (aiin; ar; dar, teodar, otodal; sheky, oteeody): a line fits
          when it has a word at least CLOSE alike to one of its quarter and to none of another.
Marks     The pairs of marks of rings 1 and 3 in the quarter (o d, l o, f o, s y, a r, d o l, o k and so
          on): how many times the line writes the pair, inside a word and across a gap between words. A
          line fits when its own quarter gives the most.
Under     The single signs of ring 4 under the row in the quarter read clockwise as pairs of neighbours
          (s y, y l, y t and so on): how many gaps between words of the line (last glyph, first glyph) are
          such a pair. A line fits when its own quarter gives the most.
Sign      The sign of the line and the first glyph of the line as a pair of neighbours on a ring of the
          quarter.

Every count against the quarters dealt again among the lines (common.dealt_again).

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_b.py
"""

from __future__ import annotations

import re
import math
import common
import f66r_along_rings as along
from collections import Counter

VARIANTS = {"ch or sh": (r"ch", r"sh"), "k or t": (r"k", r"t"), "p or f": (r"p", r"f"), "one e or more": (r"(?<!e)e(?!e)", r"ee+")}
BENCHED = ("ckh", "cth", "cph", "cfh")
SMOOTH = 0.5
CLOSE = 0.75
RING_4 = "prstenec4"
MARK_RINGS = ("prstenec1", "prstenec3")
QUARTERS = range(1, common.QUARTERS + 1)


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    lines = common.determined(common.lines_of_leaf())

    variants(found, lines)
    profile(found, lines)
    ring_4_words(found, lines)
    marks(found, lines)
    under_the_row(found, lines)
    sign_and_first(found, lines)


def variants(found: list[common.Item], lines: list[common.TextLine]) -> None:
    for said, (one, other) in VARIANTS.items():
        for with_marks in (True, False):
            leans = {quarter: leaning(texts_of_quarter(found, quarter, with_marks), one, other) for quarter in QUARTERS}
            print(f"== {said}, the wheel read {'with its marks' if with_marks else 'by words alone'} ==")
            print("  the wheel: " + "   ".join(f"q{quarter}: {first} to {second}" for quarter, (first, second) in leans.items()))
            for line in lines:
                first, second = leaning(line.words, one, other)
                own = leans[line.quarters[0]]
                mark = "fits" if leans_alike((first, second), own) else "-" if first == second or own[0] == own[1] else "no"
                print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  line {first} to {second}   quarter {own[0]} to {own[1]}   {mark}")
            decided = sum(1 for line in lines if undecided(leaning(line.words, one, other), leans[line.quarters[0]]) is False)
            fits = lambda line, quarter, leans=leans, one=one, other=other: leans_alike(leaning(line.words, one, other), leans[quarter])
            print(f"  lines that lean and whose quarter leans: {decided}; {common.said(lines, fits)}\n")


def texts_of_quarter(found: list[common.Item], quarter: int, with_marks: bool) -> list[str]:
    return [item.text for item in found if item.quarter == quarter and not item.text[0].isdigit() and (with_marks or item.is_word)]


def leaning(texts: list[str], one: str, other: str) -> tuple[int, int]:
    bare = [re.sub("|".join(BENCHED), "", text) for text in texts]
    return sum(len(re.findall(one, text)) for text in bare), sum(len(re.findall(other, text)) for text in bare)


def leans_alike(line: tuple[int, int], quarter: tuple[int, int]) -> bool:
    return (line[0] - line[1]) * (quarter[0] - quarter[1]) > 0


def undecided(line: tuple[int, int], quarter: tuple[int, int]) -> bool:
    return line[0] == line[1] or quarter[0] == quarter[1]


def profile(found: list[common.Item], lines: list[common.TextLine]) -> None:
    for said, pieces in (("single glyphs", singles), ("pairs of glyphs inside a word", pairs)):
        counts = {quarter: Counter(piece for item in found if item.quarter == quarter and not item.text[0].isdigit() for piece in pieces(item.glyphs)) for quarter in QUARTERS}
        kinds = {piece for line in lines for word in line.written for piece in pieces(word)} | {piece for count in counts.values() for piece in count}
        table = {}
        print(f"== the profile of the quarter, {said} ==")
        for line in lines:
            written = Counter(piece for word in line.written for piece in pieces(word))
            for quarter in QUARTERS:
                whole = sum(counts[quarter].values()) + SMOOTH * len(kinds)
                table[line.number, quarter] = sum(count * math.log((counts[quarter][piece] + SMOOTH) / whole) for piece, count in written.items())
            best = max(QUARTERS, key=lambda quarter: table[line.number, quarter])
            print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  likeliest q{best}  {'fits' if best == line.quarters[0] else ''}   " + " ".join(f"{table[line.number, quarter]:7.1f}" for quarter in QUARTERS))
        print(f"  {common.said(lines, likeliest(table))}\n")


def singles(word: common.Glyphs) -> list[common.Glyphs]:
    return [(glyph,) for glyph in word]


def pairs(word: common.Glyphs) -> list[common.Glyphs]:
    return [word[at : at + 2] for at in range(len(word) - 1)]


def likeliest(table: dict[tuple[int, int], float]) -> common.Fits:
    return lambda line, quarter: all(table[line.number, quarter] > table[line.number, other] for other in QUARTERS if other != quarter)


def ring_4_words(found: list[common.Item], lines: list[common.TextLine]) -> None:
    words = {quarter: [item.text for item in found if item.quarter == quarter and item.ring == RING_4 and len(item.glyphs) > 1 and not item.text[0].isdigit()] for quarter in QUARTERS}
    print("== the words of ring 4 in the quarter ==")
    print("  " + "   ".join(f"q{quarter}: {' '.join(here) or '-'}" for quarter, here in words.items()))
    alike = {(line.number, quarter): [f"{word}~{item}" for word in line.words for item in words[quarter] if along.likeness(word, item) >= CLOSE] for line in lines for quarter in QUARTERS}
    for line in lines:
        print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  " + "   ".join(f"q{quarter}: {' '.join(alike[line.number, quarter]) or '-'}" for quarter in QUARTERS))

    def fits(line: common.TextLine, quarter: int) -> bool:
        return bool(alike[line.number, quarter]) and not any(alike[line.number, other] for other in QUARTERS if other != quarter)

    def has(line: common.TextLine, quarter: int) -> bool:
        return bool(alike[line.number, quarter])

    print(f"  a word of its quarter and of no other: {common.said(lines, fits)}")
    print(f"  a word of its quarter: {common.said(lines, has)}\n")


def marks(found: list[common.Item], lines: list[common.TextLine]) -> None:
    pairs_of = {quarter: sorted(set(mark_pairs(found, quarter, MARK_RINGS))) for quarter in QUARTERS}
    print("== the pairs of marks of rings 1 and 3 in the quarter ==")
    print("  " + "   ".join(f"q{quarter}: {' '.join(''.join(pair) for pair in here)}" for quarter, here in pairs_of.items()))
    for said, written in (("inside a word", inside_words), ("across a gap between words", across_gaps), ("either", either)):
        table = {(line.number, quarter): sum(written(line).count(pair) for pair in pairs_of[quarter]) for line in lines for quarter in QUARTERS}
        print(f"  -- written {said} --")
        for line in lines:
            print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  " + " ".join(f"{table[line.number, quarter]:>2}" for quarter in QUARTERS) + f"  {'fits' if common.best_of_four(table)(line, line.quarters[0]) else ''}")
        print(f"  {common.said(lines, common.best_of_four(table))}")
    print()


def mark_pairs(found: list[common.Item], quarter: int, rings: tuple[str, ...]) -> list[tuple[str, str]]:
    """
    Two marks side by side on a ring of the quarter (items of one or two glyphs that are not numbered), and
    the two glyphs of a mark of two glyphs.
    """
    out = []
    for name in rings:
        ring = [item for item in found if item.ring == name]
        for item, after in zip(ring, ring[1:] + ring[:1]):
            if item.quarter != quarter or item.is_word or item.text[0].isdigit():
                continue

            if len(item.glyphs) == 2:
                out.append((item.glyphs[0], item.glyphs[1]))
            if not after.is_word and not after.text[0].isdigit():
                out.append((item.glyphs[-1], after.glyphs[0]))
    return out


def inside_words(line: common.TextLine) -> list[tuple[str, str]]:
    return [(word[at], word[at + 1]) for word in line.written for at in range(len(word) - 1)]


def across_gaps(line: common.TextLine) -> list[tuple[str, str]]:
    return [(word[-1], after[0]) for word, after in zip(line.written, line.written[1:])]


def either(line: common.TextLine) -> list[tuple[str, str]]:
    return inside_words(line) + across_gaps(line)


def under_the_row(found: list[common.Item], lines: list[common.TextLine]) -> None:
    pairs_of = {quarter: sorted(set(mark_pairs(found, quarter, (RING_4,)))) for quarter in QUARTERS}
    print("== the single signs of ring 4 in the quarter as pairs of neighbours, against the gaps of the line ==")
    print("  " + "   ".join(f"q{quarter}: {' '.join(''.join(pair) for pair in here)}" for quarter, here in pairs_of.items()))
    table = {(line.number, quarter): sum(across_gaps(line).count(pair) for pair in pairs_of[quarter]) for line in lines for quarter in QUARTERS}
    for line in lines:
        print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  " + " ".join(f"{table[line.number, quarter]:>2}" for quarter in QUARTERS) + f"  {'fits' if common.best_of_four(table)(line, line.quarters[0]) else ''}   gaps: {' '.join(''.join(pair) for pair in across_gaps(line))}")
    print(f"  {common.said(lines, common.best_of_four(table))}\n")


def sign_and_first(found: list[common.Item], lines: list[common.TextLine]) -> None:
    print("== the sign of the line and the first glyph of the line as neighbours on a ring of the quarter ==")
    pairs_of = {quarter: set(mark_pairs(found, quarter, common.TEXT_RINGS)) for quarter in QUARTERS}
    for line in lines:
        pair = (line.sign, line.written[0][0])
        where = [quarter for quarter in QUARTERS if pair in pairs_of[quarter] or pair[::-1] in pairs_of[quarter]]
        print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  {pair[0]} {pair[1]}   stands in: {' '.join(f'q{quarter}' for quarter in where) or '-'}")
    fits = lambda line, quarter: (line.sign, line.written[0][0]) in pairs_of[quarter] or (line.written[0][0], line.sign) in pairs_of[quarter]
    print(f"  {common.said(lines, fits)}")


if __name__ == "__main__":
    main()
