"""
Does the column of single glyphs on f66r run in the order of the ring of f57v? (RemoteFox, 2 Oct 2026)

The ring of f57v is seventeen single glyphs four times round: o l d r v x k m f/p @169 t r @170 @171 y c @172.
The column of 34 single glyphs on f66r shares its rare glyphs. Every glyph of the column that stands on the ring
gets its place there (r has two places, the nearer one ahead is taken) and the column is read as passes round
the ring: a step back starts a new pass. Counted: the steps back, the steps of one to three places ahead, the
longest run that only goes ahead, and how many passes begin at the first place of the ring. The same for the
column of f49v and for both columns with their glyphs shuffled. The words of the second column of f66r are
listed with their counts in the rest of the manuscript.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/column_f66r.py
"""

from __future__ import annotations

import random
from collections import Counter
from label_pages import read

RING = ["o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
SAME = {"f": "p", "e": "c", "@140;": "@172;", "@192;": "r"}
COLUMNS = {
    "f66r": "y o s sh y d o f @169; x air d sh y f f y o d s f c @172; x t o @195; l r t o x p d".split(),
    "f49v": "f o r y e @140; k s p o @192; y e @140; @164; p o @192; y e @140; d y e k y".split(),
}
WORDS = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()
RUNS = 20000


def main() -> None:
    rng = random.Random(1)
    for page, column in COLUMNS.items():
        glyphs = [SAME.get(g, g) if page == "f49v" else {"f": "p"}.get(g, g) for g in column]
        known = [g for g in glyphs if g in RING]
        real = measure(known)
        print(f"\n  {page}: {len(column)} glyphs, {len(known)} of them stand on the ring of f57v; not on the ring: {' '.join(g for g in glyphs if g not in RING) or 'none'}")
        print("     passes round the ring: " + " | ".join(" ".join(p) for p in passes(known)))
        mixed = []
        for _ in range(RUNS):
            order = known[:]
            rng.shuffle(order)
            mixed.append(measure(order))
        names = ("steps back (fewer = more in order)", "steps of 1 to 3 places ahead", "longest run going only ahead", "passes that begin at the first place of the ring")
        for k, name in enumerate(names):
            values = [m[k] for m in mixed]
            better = sum(v <= real[k] for v in values) if k == 0 else sum(v >= real[k] for v in values)
            print(f"     {name:<50}{real[k]:>3}   shuffled mean {sum(values) / RUNS:5.2f}   as good or better in {better} of {RUNS}")
    seen = Counter("".join(w) for p in read().values() if p.name != "f66r" for line in p.lines for w in line.words)
    print("\n  the column of words on f66r, with the count of each word elsewhere in the manuscript:")
    print("     " + "  ".join(f"{w} {seen[w]}" for w in WORDS))
    endings = Counter(w[-3:] for w in WORDS)
    starts = Counter(w[:3] for w in WORDS)
    print(f"     shared last three glyphs: {dict(e for e in endings.items() if e[1] > 1)}; shared first three: {dict(s for s in starts.items() if s[1] > 1)}")


def places(order: list[str]) -> list[int]:
    out, at = [], -1
    for glyph in order:
        options = [i for i, g in enumerate(RING) if g == glyph]
        at = min(options, key=lambda i: (i - at - 1) % len(RING))
        out.append(at)
    return out


def passes(order: list[str]) -> list[list[str]]:
    out, last = [[]], -1
    for glyph, at in zip(order, places(order)):
        if at <= last:
            out.append([])
        out[-1].append(glyph)
        last = at
    return out


def measure(order: list[str]) -> tuple[int, int, int, int]:
    at = places(order)
    back = sum(b <= a for a, b in zip(at, at[1:]))
    near = sum(1 <= b - a <= 3 for a, b in zip(at, at[1:]))
    longest = max(len(p) for p in passes(order))
    first = sum(p[0] == RING[0] for p in passes(order))
    return back, near, longest, first


if __name__ == "__main__":
    main()
