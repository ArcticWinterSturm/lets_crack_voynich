"""
Three small counts for the ledger: (1) claim (a) with x taken as a written mark (the book writes x); (2) first
words of paragraphs that carry a paragraph sign and a line sign both on the word (p t k f, then y or d, then
the stem), for hypothesis 4; (3) the lines of f76r beside a sign of the margin against the other lines of the
page, and the same split for the pages of the same hand taken whole, for hypothesis 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python h_small.py
"""

from __future__ import annotations

import math
import random
import corpus
import common
import a_wheel_words
from collections import Counter

FIVE = ("d", "y", "s", "t", "p")


def fisher(a: int, b: int, c: int, d: int) -> float:
    whole = a + b + c + d
    return sum(math.comb(a + b, x) * math.comb(c + d, a + c - x) / math.comb(whole, a + c) for x in range(a, min(a + b, a + c) + 1))


def main() -> None:
    kept = set(common.NOT_WRITTEN)
    common.NOT_WRITTEN = kept - {"x"}
    print("=== x taken as a written mark (v, 172, vo, 170, 171 stay 'nothing') ===")
    a_wheel_words.account(False, True)
    common.NOT_WRITTEN = kept

    rows = [row for row in corpus.tokens() if row.kind == "P" and row.place == 1 and row.noise == "-" and row.length > 1]
    openers = [row for row in rows if row.opens]
    both = [row for row in openers if len(common.glyphs(row.written)) > 2 and common.glyphs(row.written)[0] in ("p", "t", "k", "f") and common.glyphs(row.written)[1] in ("y", "d")]
    bench = [row for row in openers if len(common.glyphs(row.written)) > 1 and common.glyphs(row.written)[0] in ("p", "t", "k", "f") and common.glyphs(row.written)[1] in ("ch", "sh")]
    print(f"\nfirst words of paragraphs {len(openers)}: with a paragraph sign and then y or d on the word {len(both)}: {Counter(row.written for row in both).most_common(12)}")
    print(f"   with a paragraph sign and then a bench at once {len(bench)}; second glyph after p t k f: {Counter(common.glyphs(row.written)[1] for row in openers if common.glyphs(row.written)[0] in ('p', 't', 'k', 'f') and len(common.glyphs(row.written)) > 1).most_common(10)}")
    inside = [row for row in corpus.tokens() if row.kind == "P" and row.place > 1 and row.noise == "-"]
    pd = [row for row in inside if common.glyphs(row.written)[:2] in (("p", "d"), ("t", "d"), ("p", "y"), ("t", "y"))]
    print(f"   words inside lines that begin p or t and then d or y: {len(pd)}; pdaiin anywhere: {[(row.page, row.locus, row.place, row.opens) for row in corpus.tokens() if row.written == 'pdaiin']}")

    later = [row for row in rows if not row.opens]
    f76r = [row for row in later if row.page == "f76r"]
    beside = {"5", "8", "11", "15", "19", "23", "28", "32", "38"}
    with_sign = [row for row in f76r if row.locus in beside]
    without = [row for row in f76r if row.locus not in beside]
    a, b = sum(common.glyphs(row.written)[0] in FIVE for row in with_sign), sum(common.glyphs(row.written)[0] in FIVE for row in without)
    print(f"\nf76r: lines beside a sign of the margin begin with d y s t p {a} of {len(with_sign)}; the other lines {b} of {len(without)}; chance of so few beside the signs when the lines are dealt anew: {fisher(len(with_sign) - a, a, len(without) - b, b):.3f}")
    print("   beside a sign: " + " ".join(f"{row.locus}:{row.written}" for row in with_sign))
    rng = random.Random(9)
    as_few = 0
    flags = [common.glyphs(row.written)[0] in FIVE for row in f76r]
    for _ in range(20000):
        as_few += sum(rng.sample(flags, len(with_sign))) <= a
    print(f"   nine lines of the page drawn at random have as few or fewer in {as_few} of 20000")
    for page in ("f49v", "f66r"):
        here = [row for row in later if row.page == page]
        print(f"   {page}: every line stands beside a sign; {sum(common.glyphs(row.written)[0] in FIVE for row in here)} of {len(here)} begin with d y s t p")


if __name__ == "__main__":
    main()
