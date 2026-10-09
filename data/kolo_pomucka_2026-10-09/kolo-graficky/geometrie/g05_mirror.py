"""
Play: the mirror over the axis of a quarter (the ninth place of the row). The pairs of places, what the
rings carry under the two places of a pair in every quarter, the marks of rings 1 and 3 and the signs of
the column of f66r taken through the mirror, and the mirror done on the words of the leaf f66r: every
sign of the row replaced by its partner; does a word of the book come out?

Free forms are not merged; a word "is in the book" when the transliteration has it anywhere.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import geo
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

WRITTEN = set("oldrkmfpty")
PARTNER = {"o": "172", "l": "c", "d": "y", "r": "171", "v": "170", "x": "r?", "k": "t", "m": "169", "f": "f", "p": "p", "169": "m", "t": "k", "r?": "x", "170": "v", "171": "r", "y": "d", "c": "l", "172": "o"}
SWAPS = {"k and t": {"k": "t", "t": "k"}, "d and y": {"d": "y", "y": "d"}, "k and t, d and y": {"k": "t", "t": "k", "d": "y", "y": "d"}, "f and p": {"f": "p", "p": "f"}}
LINE_STARTS = ("y", "d", "t", "s", "p", "k", "f")


def glyphs(word: str) -> list[str]:
    return GLYPHS.findall(word)


def swapped(word: str, table: dict[str, str]) -> str:
    return "".join(table.get(glyph, glyph) for glyph in glyphs(word))


def main() -> None:
    made = geo.wheel()
    print("== the row and its mirror over the ninth place")
    for place in range(1, 9):
        left, right = geo.cell(made, 1, place).sign, geo.cell(made, 1, geo.mirrored(place)).sign.replace("v", "") if geo.mirrored(place) == 10 else geo.cell(made, 1, geo.mirrored(place)).sign
        told = lambda sign: "written by the book" if sign.strip("?") in WRITTEN else "not written"
        print(f"  place {place:2d} {left:4s} ({told(left)})   <->   place {geo.mirrored(place):2d} {right:4s} ({told(right)})")
    print("  place  9 f / p on the axis")
    print(f"  signs the book adds before the first word of a line: {' '.join(LINE_STARTS)}")
    print()
    print("== what the rings carry under the two places of a pair (ring 1 | ring 3 | ring 4)")
    for quarter in range(1, 5):
        print(f"  quarter {quarter}")
        for place in range(1, 9):
            sides = []
            for at in (place, geo.mirrored(place)):
                low, high = geo.cell_span(made, quarter, at)
                sides.append(" | ".join(geo.said(geo.within(made, name, low, high, 0.35)) for name in ("prstenec1", "prstenec3", "prstenec4")))
            print(f"    {geo.cell(made, quarter, place).sign:4s} {sides[0]:34s} <->  {geo.cell(made, quarter, geo.mirrored(place)).sign:5s} {sides[1]}")
    print()
    print("== T2: marks before a word; is a mark, or its partner over the axis, a letter of the word?")
    for name, pairs in geo.MARKED.items():
        for marks, word in pairs:
            letters = glyphs(word)
            direct = [mark for mark in marks.split() if mark in letters]
            through = [f"{mark}>{PARTNER[mark]}" for mark in marks.split() if mark in PARTNER and PARTNER[mark] in letters and PARTNER[mark] != mark]
            print(f"  ring {name[-1]}  ({marks:6s}) {word:10s} direct: {' '.join(direct) or '-':8s} mirror: {' '.join(through) or '-'}")
    print()
    print("== T1: signs beside a word of the column of f66r; the same")
    for word, signs in geo.LEAF.items():
        letters = glyphs(word)
        direct = [sign for sign in signs.split() if sign in letters]
        through = [f"{sign}>{PARTNER[sign]}" for sign in signs.split() if sign in PARTNER and PARTNER[sign] in letters and PARTNER[sign] != sign]
        pairs = [f"{a}/{b}" for a in signs.split() for b in signs.split() if a < b and PARTNER.get(a) == b]
        print(f"  {word:7s} [{signs:9s}] direct: {' '.join(direct) or '-':6s} mirror: {' '.join(through) or '-':8s} signs that are partners of each other: {' '.join(pairs) or '-'}")
    print()
    book = read_lines(Path("ZL3b-n.txt"))
    known = {word.replace(",", "") for line in book for word in line.words}
    leaf = [line for line in book if line.page == "f66r" and line.locus_type.startswith("P")]
    words = [word.replace(",", "") for line in leaf for word in line.words]
    print(f"== the mirror done on the words of the text of f66r ({len(words)} words, {len(set(words))} different)")
    for name, table in SWAPS.items():
        touched = sorted({word for word in words if swapped(word, table) != word})
        there = [word for word in touched if swapped(word, table) in known]
        print(f"  {name}: {len(there)} of {len(touched)} different words give a word of the book")
        print("     give: " + " ".join(f"{word}>{swapped(word, table)}" for word in there[:40]))
        print("     do not: " + " ".join(f"{word}>{swapped(word, table)}" for word in touched if word not in there)[:600])
    print()
    print("== the same on the fifteen words of the column and on the words of the rings")
    column = list(geo.LEAF)
    ring_words = sorted({item.text for item in geo.items(made, ("prstenec1", "prstenec3", "prstenec4")) if len(glyphs(item.text)) > 2 and not item.text[0].isdigit()})
    for label, group in (("column of f66r", column), ("rings 1, 3, 4", ring_words)):
        for name, table in SWAPS.items():
            touched = [word for word in group if swapped(word, table) != word]
            there = [word for word in touched if swapped(word, table) in known]
            print(f"  {label}, {name}: {len(there)} of {len(touched)}: " + " ".join(f"{word}>{swapped(word, table)}" for word in there))
    print()
    print("== T1 text: lines of f66r whose sign is d or y, and their k and t")
    signs = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 172 l r t o x p d".split()
    for line, sign in zip(leaf, signs):
        if sign not in ("d", "y", "t", "x", "f", "p"):
            continue
        letters = [glyph for word in line.words for glyph in glyphs(word)]
        print(f"  line {line.number:>3} sign {sign:3s} k {letters.count('k') + letters.count('ckh'):2d} t {letters.count('t') + letters.count('cth'):2d} p {letters.count('p') + letters.count('cph'):2d} f {letters.count('f') + letters.count('cfh'):2d}   {' '.join(line.words)[:80]}")


if __name__ == "__main__":
    main()
