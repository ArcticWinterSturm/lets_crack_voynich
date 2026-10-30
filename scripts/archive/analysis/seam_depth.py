"""
How deep into the next word does the seam reach?

The seam as measured so far is the bond between the last glyph of a word and the first glyph of the next one.
scripts/class_seam.py shows that the text as written has more order than a null that keeps exactly that bond
(words permuted inside a page among places with the same first and the same last glyph). Two looks at what the
rest is made of, both against that null:
- pairs: the pairs of neighbouring words that stand together most above and most below the null,
- tall: how often the next word has a tall glyph (k, t, p, f, also inside the bench), by the last glyph of the
  word before it; for all next words and for next words with a given first glyph, where the null has the same
  first glyphs after the same last glyphs by construction.

Text: paragraph lines by hand, spaces made regular and free variants merged as in scripts/order_beyond_seam.py.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_depth.py > seam_depth_run.txt
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from collections import defaultdict
from order_beyond_seam import merge
from order_beyond_seam import voynich
from order_beyond_seam import respace
from order_beyond_seam import seam_shuffle

HANDS = ("1", "2", "3")
SHUFFLES = 60
SHOWN = 14
LEAST_PAIR = 6
LEAST_PLACES = 40
TALL = {"k", "p", "ckh", "cph"}
LAST = ("y", "n", "l", "r", "s", "o", "m", "d")
FIRST = (None, "ch", "o", "q")

Word = tuple[str, ...]
Page = list[list[Word]]


def main() -> None:
    hands = voynich()
    for hand in HANDS:
        pages = [[[merge(w) for w in line] for line in page] for page in respace(hands[hand])]
        rng = random.Random(hand)
        nulls = [seam_shuffle(pages, rng) for _ in range(SHUFFLES)]
        print(f"\nhand {hand}")
        pairs(pages, nulls)
        tall(pages, nulls)


def pairs(pages: list[Page], nulls: list[list[Page]]) -> None:
    real = neighbours(pages)
    null = Counter()
    for shuffled in nulls:
        null.update(neighbours(shuffled))
    expected = {pair: count / len(nulls) for pair, count in null.items()}

    above = sorted(((weight(c, expected.get(pair, 0.0)), pair) for pair, c in real.items() if c >= LEAST_PAIR), reverse=True)[:SHOWN]
    below = sorted(((weight(e, real[pair]), pair) for pair, e in expected.items() if e >= LEAST_PAIR), reverse=True)[:SHOWN]
    for label, rows in (("most above the null", above), ("most below the null", below)):
        print(f"  {label}: " + "; ".join(f"{a} {b} {real[a, b]} ({expected.get((a, b), 0.0):.1f})" for _, (a, b) in rows))


def neighbours(pages: list[Page]) -> Counter:
    return Counter(("".join(a), "".join(b)) for page in pages for line in page for a, b in zip(line, line[1:]))


def weight(more: float, fewer: float) -> float:
    return 2 * more * math.log((more + 0.5) / (fewer + 0.5))


def tall(pages: list[Page], nulls: list[list[Page]]) -> None:
    for first in FIRST:
        real = tall_after(pages, first)
        null = [tall_after(shuffled, first) for shuffled in nulls]
        cells = []
        for glyph in LAST:
            with_tall, places = real[glyph]
            if places < LEAST_PLACES:
                continue

            shares = [n[glyph][0] / max(n[glyph][1], 1) for n in null]
            z = (with_tall / places - statistics.fmean(shares)) / max(statistics.stdev(shares), 1e-9)
            cells.append(f"-{glyph} {with_tall / places:.0%} (null {statistics.fmean(shares):.0%}, z {z:+.1f}, {places} places)")
        print(f"  next word {'any' if first is None else 'begins with ' + first}, share with a tall glyph after a word ending in: " + "; ".join(cells))


def tall_after(pages: list[Page], first: str | None) -> dict[str, list[int]]:
    seen = defaultdict(lambda: [0, 0])
    for page in pages:
        for line in page:
            for a, b in zip(line, line[1:]):
                if first and b[0] != first:
                    continue

                seen[a[-1]][0] += any(g in TALL for g in b)
                seen[a[-1]][1] += 1
    return seen


if __name__ == "__main__":
    main()
