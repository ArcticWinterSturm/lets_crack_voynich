"""
If the sign before a line of f66r names a quarter of the wheel, what should the line show? (the opponent's
play with the hypothesis of trial 7, points 4 and 5; nothing is dealt, only "fits at k of n")

Own       For every line whose sign stands under 171 in one quarter only: the words of the line like a word
          of rings 1, 3 and 4 standing in each quarter (f66r_along_rings.likeness at least LIKE, and at least
          STRICT), and whether the quarter the sign names gives the most.
Halves    The row has f in quarters 1 and 2 and p in quarters 3 and 4; trial 9 of the page reads the f or p
          of a paragraph as that half. For every sign that names one quarter: the f or p of the lines round
          it (the nearest line above and the nearest below that write one, inside the paragraph) and whether
          the quarter lies in that half.
Same      Lines with the same sign should be written with the same setting. For every sign with more than
          one line: the pairs of its lines that share a word; beside it the same for pairs of lines with
          different signs.
First     The first glyph of every line beside its sign: the book's extra first letter (y, d, s, o) and the
          sign of the column on one line.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/quarter_play.py
"""

from __future__ import annotations

import core
import itertools
import f66r_figure as leaf
import f66r_along_rings as along
import f66r_line_decoding as decoding
from lines import GLYPHS

INDEX = 13
LIKE = 0.6
STRICT = 0.75
WORD = 3
F_LIKE = ("f", "cfh")
P_LIKE = ("p", "cph")
F_HALF = (1, 2)
EXTRA = ("y", "d", "s", "o")


def main() -> None:
    row, rings = core.drawn_wheel()
    cells = core.cells_by_place(row, core.singles_of(rings))[INDEX]
    blocks = decoding.blocks_of_leaf()
    lines = [line for block in blocks for line in block.lines]
    words_of_quarter = quarters_of_words(row, rings)

    print("== the words of the wheel by quarter ==")
    for quarter, words in sorted(words_of_quarter.items()):
        print(f"  quarter {quarter}: {' '.join(words)}")
    print()

    for floor in (LIKE, STRICT):
        print(f"== lines whose sign names one quarter: words of the line like a word of each quarter (likeness {floor}) ==")
        own_best = alone = total = 0
        for line in lines:
            quarters = sorted(cells.get(line.sign, ()))
            if len(quarters) != 1 or not line.locus:
                continue

            words = ["".join(glyphs) for glyphs in line.written]
            alike = {quarter: sum(any(along.likeness(word, item) >= floor for item in items) for word in words) for quarter, items in sorted(words_of_quarter.items())}
            best = max(alike.values())
            is_best = alike[quarters[0]] == best
            total += 1
            own_best += is_best
            alone += is_best and list(alike.values()).count(best) == 1
            print(f"  {line.locus}  sign {line.sign:<3} names quarter {quarters[0]}   like quarter 1: {alike[1]}  2: {alike[2]}  3: {alike[3]}  4: {alike[4]}   {'own quarter gives most' if is_best else 'another quarter gives more'}")
        print(f"  the named quarter gives the most at {own_best} of {total} lines (alone at {alone})\n")

    print("== the quarter a sign names against the f or p round its line ==")
    ends = leaf.paragraph_ends()
    paragraphs = paragraphs_of(lines, ends)
    letters = [f_or_p(line, first) for line, first in zip(lines, firsts_of_paragraphs(lines, ends))]
    fits = judged = 0
    for place, line in enumerate(lines):
        quarters = sorted(cells.get(line.sign, ()))
        if len(quarters) != 1:
            continue

        around = nearest_letters(place, letters, paragraphs)
        wanted = "f" if quarters[0] in F_HALF else "p"
        if not around:
            print(f"  paragraph {paragraphs[place] + 1}  {line.locus or '(no line)':<9} sign {line.sign:<3} quarter {quarters[0]} wants {wanted}   no f or p in the paragraph")
            continue

        judged += 1
        fits += set(around) == {wanted}
        print(f"  paragraph {paragraphs[place] + 1}  {line.locus or '(no line)':<9} sign {line.sign:<3} quarter {quarters[0]} wants {wanted}   round it: {' '.join(around)}   {'fits' if set(around) == {wanted} else 'does not fit'}")
    print(f"  fits at {fits} of {judged}\n")

    print("== lines with the same sign against lines with different signs: pairs that share a word ==")
    with_line = [line for line in lines if line.locus]
    same = [(one, other) for one, other in itertools.combinations(with_line, 2) if one.sign == other.sign]
    different = [(one, other) for one, other in itertools.combinations(with_line, 2) if one.sign != other.sign]
    for name, couples in (("same sign", same), ("different signs", different)):
        sharing = sum(bool(set(one.written) & set(other.written)) for one, other in couples)
        print(f"  {name}: {sharing} of {len(couples)} pairs of lines share a word")
    for sign in dict.fromkeys(line.sign for line in with_line):
        own = [line for line in with_line if line.sign == sign]
        if len(own) < 2:
            continue

        couples = list(itertools.combinations(own, 2))
        shared = [" ".join("".join(word) for word in sorted(set(one.written) & set(other.written))) for one, other in couples]
        print(f"    {sign:<3} lines {' '.join(line.locus.split('.')[-1] for line in own)}: {sum(bool(words) for words in shared)} of {len(couples)} pairs share a word ({'; '.join(words for words in shared if words) or '-'})")
    print()

    print("== the sign of the column and the first glyph of its line ==")
    both = agree = 0
    for line in with_line:
        first = line.written[0][0]
        extra = first in EXTRA and len(line.written[0]) > 1
        named = sorted(cells.get(line.sign, ()))
        of_first = sorted(cells.get(first, ())) if extra else []
        if named and of_first:
            both += 1
            agree += bool(set(named) & set(of_first))
        print(f"  {line.locus}  sign {line.sign:<4} quarter {core_said(named):<4} first word {''.join(line.written[0]):<12} first glyph {first:<3} {'one of y d s o, quarter ' + core_said(of_first) if extra else ''}")
    print(f"  lines where the sign and a first glyph y, d, s or o both stand under 171: {both}; naming a common quarter: {agree}")


def quarters_of_words(row: core.Ring, rings: dict[str, core.Ring]) -> dict[int, list[str]]:
    """
    The words of rings 1, 3 and 4 (WORD glyphs or more) by the quarter of the sign of the row nearest to
    their middle.
    """
    middles = [core.middle(sign) for sign in row]
    out: dict[int, list[str]] = {quarter: [] for quarter in range(1, core.QUARTERS + 1)}
    for ring in rings.values():
        for item in ring:
            if len(GLYPHS.findall(item[0])) < WORD or item[0].isdigit():
                continue

            nearest = min(range(len(row)), key=lambda at: abs((core.middle(item) - middles[at] + 180) % 360 - 180))
            out[nearest // core.QUARTER + 1].append(item[0])

    return out


def paragraphs_of(lines: list[decoding.Line], ends: set[str]) -> list[int]:
    paragraphs, paragraph, closed = [], 0, False
    for line in lines:
        if line.locus and closed:
            paragraph += 1
            closed = False

        paragraphs.append(paragraph)
        closed = closed or line.locus in ends

    return paragraphs


def firsts_of_paragraphs(lines: list[decoding.Line], ends: set[str]) -> list[bool]:
    firsts, first = [], True
    for line in lines:
        firsts.append(first and bool(line.locus))
        if line.locus:
            first = line.locus in ends

    return firsts


def f_or_p(line: decoding.Line, first_of_paragraph: bool) -> str:
    """
    Whether the line writes f or p ("f", "p", "both" or nothing); the first glyph of the first word of a
    paragraph is left out, as on the page.
    """
    words = [list(word) for word in line.written]
    if first_of_paragraph and words:
        words[0] = words[0][1:]

    glyphs = [glyph for word in words for glyph in word]
    has_f = any(glyph in F_LIKE for glyph in glyphs)
    has_p = any(glyph in P_LIKE for glyph in glyphs)
    return "both" if has_f and has_p else "f" if has_f else "p" if has_p else ""


def nearest_letters(place: int, letters: list[str], paragraphs: list[int]) -> list[str]:
    """
    The f or p of the line itself, or else of the nearest line above and the nearest below in its paragraph.
    """
    if letters[place]:
        return [letters[place]]

    inside = [at for at in range(len(letters)) if paragraphs[at] == paragraphs[place] and letters[at]]
    above = [letters[at] for at in inside if at < place][-1:]
    below = [letters[at] for at in inside if at > place][:1]
    return above + below


def core_said(quarters: list[int]) -> str:
    return ",".join(str(quarter) for quarter in quarters) or "-"


if __name__ == "__main__":
    main()
