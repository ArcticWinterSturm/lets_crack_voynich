"""
Opponent's check of candidate K3 (the mirror of the row across its ninth place says which signs may be
written before a line: d and y, k and t face a letter, p and f stand on the axis; o, l, r, m face a sign the
book does not write and are never written before a line).

1  The row and its mirror, from the wheel.
2  Which glyphs stand before a line in the book: (a) the letters the corpus takes off the first word of a
   line (column letter: L a line, P a paragraph), by glyph; (b) my own count: the share of a glyph among the
   first glyphs of first words of lines (not opening a paragraph) against its share among the first glyphs of
   words inside a line, for hands 1, 2, 3 and language B.
3  The rule run over the things of the set that ARE signs written before lines: the column of f66r (T1) and
   the column of f49v (T5).
4  qo after y and d only: how many times more often q opens the next word after every end, by hand.
5  How often the letters of the row dealt anew among its letter places give the same picture.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import corpus
import op_k1
import op_lib
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from collections import Counter

ALLOWED = set("dyktpf")
NEVER = set("olrm")
F49V = "f o r y e 140 k s p o 192 y e 140 164 p o 192 y e 140 d y e k y".split()
LOOKED = ("d", "y", "s", "t", "k", "p", "f", "o", "l", "r", "m", "q", "ch", "sh", "a", "e")


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = [item.shown for item in wheel.standing("prstenec2")][:17]
    print("# 1 the row and its mirror across the ninth place")
    for place in range(8):
        print(f"  {place + 1:>2} {row[place]:<5} <-> {17 - place:>2} {row[16 - place]}")
    print(f"   9 {row[8]} (p in quarters 3 and 4)")

    print("\n# 2a letters the corpus takes off the first word of a line (L) or of a paragraph (P)")
    for chosen, said in ((None, "whole book"), ("B", "language B"), ("A", "language A")):
        letters = Counter(token.letter for token in corpus.tokens() if token.kind == "P" and token.letter not in ("-", "") and (chosen is None or token.language == chosen))
        lines = Counter({name.split(":")[1]: count for name, count in letters.items() if name.startswith("L")})
        paragraphs = Counter({name.split(":")[1]: count for name, count in letters.items() if name.startswith("P")})
        print(f"  {said}: before a line  " + " ".join(f"{glyph} {count}" for glyph, count in lines.most_common()))
        print(f"  {said}: before a paragraph  " + " ".join(f"{glyph} {count}" for glyph, count in paragraphs.most_common()))
        total = sum(lines.values())
        print(f"    of {total} letters before a line: d or y {lines['d'] + lines['y']}, s {lines['s']}, t {lines['t']}, o l r m {sum(lines[glyph] for glyph in NEVER)}")

    print("\n# 2b my own count: share of a glyph among first glyphs of lines (not opening a paragraph) / among first glyphs inside a line")
    found = op_lib.rows()
    for said, chosen in (("hand 1", {"hands": "1"}), ("hand 2", {"hands": "2"}), ("hand 3", {"hands": "3"}), ("language B", {"language": "B"})):
        lines = op_lib.lines_of(found, **chosen)
        first = Counter(op_lib.glyphs(row_.words[0])[0] for row_ in lines if row_.words and not row_.opens and "?" not in row_.words[0])
        opening = Counter(op_lib.glyphs(row_.words[0])[0] for row_ in lines if row_.words and row_.opens and "?" not in row_.words[0])
        inside = Counter(op_lib.glyphs(word)[0] for row_ in lines for word in row_.words[1:] if "?" not in word)
        cells = []
        for glyph in LOOKED:
            a, b = first[glyph] / sum(first.values()), inside[glyph] / sum(inside.values())
            cells.append(f"{glyph} {a * 100:.1f}/{b * 100:.1f}" + (f"={a / b:.1f}x" if b else ""))
        print(f"  {said} ({sum(first.values())} lines): " + "  ".join(cells))
        print(f"  {said}, lines opening a paragraph ({sum(opening.values())}): " + " ".join(f"{glyph} {count}" for glyph, count in opening.most_common(10)))

    print("\n# 3 the rule over the signs that stand before lines in the set")
    for said, signs in (("f66r column (T1)", op_k1.SIGNS), ("f49v column (T5)", F49V)):
        allowed = [sign for sign in signs if sign in ALLOWED]
        never = [sign for sign in signs if sign in NEVER]
        other = [sign for sign in signs if sign not in ALLOWED and sign not in NEVER]
        print(f"  {said}: {len(signs)} signs; the rule allows {len(allowed)} ({' '.join(allowed)}); the rule forbids {len(never)} ({' '.join(never)}); neither {len(other)} ({' '.join(other)})")

    print("\n# 4 q opening the next word after every end: times chance (liked from 1.3)")
    for said, chosen in (("language B", {"language": "B"}), ("hand 1", {"hands": "1"}), ("hand 2", {"hands": "2"}), ("hand 3", {"hands": "3"})):
        table = op_lib.seam_of(found, **chosen)
        cells = []
        for last in ("y", "d", "n", "l", "r", "s", "o", "m"):
            times = table.times(last, "q")
            cells.append(f"{last} {'?' if times is None else f'{times:.1f}'}")
        print(f"  {said}: " + "  ".join(cells))

    print("\n# 5 the eight letters of the row dealt anew")
    rng = random.Random(3)
    letters = ["o", "l", "d", "r", "k", "m", "t", "y"]
    places = [1, 2, 3, 4, 7, 8, 11, 15]
    hits = 0
    tries = 20000
    for _ in range(tries):
        dealt = dict(zip(places, rng.sample(letters, 8)))
        facing = {dealt[place] for place in places if 18 - place in dealt}
        hits += facing == {"d", "y", "k", "t"}
    print(f"  among the eight letter places of the row: the four letters facing a letter are d y k t in {hits} of {tries} deals (1 in {tries / max(hits, 1):.0f})")
    hits = 0
    free = [place for place in range(1, 18) if place != 9]
    for _ in range(tries):
        dealt = dict(zip(rng.sample(free, 8), letters))
        facing = {letter for place, letter in dealt.items() if 18 - place in dealt}
        hits += facing == {"d", "y", "k", "t"}
    print(f"  among all sixteen places beside the axis: {hits} of {tries} deals (1 in {tries / max(hits, 1):.0f})")
    print("  with s in the row on the twelfth place: s faces x, a sign the book does not write, and s is written before a line")


if __name__ == "__main__":
    main()
