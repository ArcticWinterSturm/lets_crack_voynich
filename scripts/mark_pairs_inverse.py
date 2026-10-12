"""
The pairs of marks on the wheel read as rewrite rules, through the lexicon (RemoteFox, 12 Oct 2026: "upřímně si
myslím, že to jsou ty rewrite rules"; and 11 Oct: a rule is a pair, and the replaced side is not in the text).

For two signs x, y and an edge of the word (first sign, last sign) take the rests R of the words of the book:
A = {R : x+R is a word}, B = {R : y+R is a word}. Two signatures are possible for a rule x <-> y:
  - the two edges alternate on the same rests (a replacement that depends on a state: both x+R and y+R are
    written, as `okeey lkeey`): overlap of A and B ABOVE what the sizes of A and B give;
  - one edge replaced the other everywhere (as `b` and `n`, P50): overlap BELOW expectation, the rests are
    complementary.
Measure: the overlap |A and B| against its expectation under independence (hypergeometric over the N rests
that occur with any edge sign), as a z-score, for every pair among the 18 commonest edge signs, at the word start
and at the word end. The pairs written on the wheel as marks (`o d`, `l o`, `s y`, `a r`, `o k`, `l m`, `f o`,
`d o`, `o l`, `vs`, `yf`, `vo`, `ar`) are placed in that distribution.
Text: paragraph words of all hands (label_pages, kind P), glyphs of lines.GLYPHS, words with `?` dropped, words of
two glyphs and more. No merging of free variants.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/mark_pairs_inverse.py > mark_pairs_inverse_run.txt
"""

from __future__ import annotations

import math
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402

WHEEL_PAIRS = [("o", "d"), ("l", "o"), ("s", "y"), ("a", "r"), ("o", "k"), ("l", "m"), ("f", "o"), ("d", "o"), ("o", "l"), ("v", "s"), ("y", "f"), ("v", "o"), ("a", "r")]


def words() -> Counter:
    counts: Counter = Counter()
    for page in read_pages().values():
        for line in page.lines:
            if line.kind.startswith("P"):
                for w in line.words:
                    if "?" not in "".join(w) and len(w) >= 2:
                        counts[tuple(w)] += 1
    return counts


def z_overlap(a: set, b: set, universe: int) -> tuple[int, float, float]:
    k = len(a & b)
    n, m = len(a), len(b)
    exp = n * m / universe
    var = exp * (1 - m / universe) * (universe - n) / max(universe - 1, 1)
    return k, exp, (k - exp) / math.sqrt(var) if var > 0 else 0.0


def main() -> None:
    vocab = words()
    print(f"{len(vocab)} different words, {sum(vocab.values())} tokens\n")
    for edge in ("start", "end"):
        rests: dict = defaultdict(set)
        for w in vocab:
            sign, rest = (w[0], w[1:]) if edge == "start" else (w[-1], w[:-1])
            rests[sign].add(rest)
        universe = len({r for s in rests.values() for r in s})
        top = [s for s, _ in sorted(rests.items(), key=lambda kv: -len(kv[1]))[:18]]
        rows = []
        for x, y in combinations(top, 2):
            k, exp, z = z_overlap(rests[x], rests[y], universe)
            rows.append((z, x, y, k, exp, len(rests[x]), len(rests[y])))
        rows.sort()
        print(f"== {edge} of the word: {universe} rests, 18 commonest edge signs: {top}")
        print("   all pairs by z (overlap of rests against independence); most complementary first, most alternating last:")
        for block in (rows[:8], rows[-8:]):
            for z, x, y, k, exp, nx, ny in block:
                print(f"   {x:>3} {y:<3} overlap {k:4d} expected {exp:7.1f}  z {z:+6.1f}   (rests with {x}: {nx}, with {y}: {ny})")
            if block is rows[:8]:
                print("   ...")
        print("   pairs of marks on the wheel:")
        ranks = {(x, y): i for i, (_, x, y, *_r) in enumerate(rows)}
        for x, y in WHEEL_PAIRS:
            key = (x, y) if (x, y) in ranks else (y, x)
            if key not in ranks:
                print(f"   {x:>3} {y:<3} not among the 18 commonest edge signs")
                continue
            i = ranks[key]
            z, _, _, k, exp, nx, ny = rows[i]
            print(f"   {x:>3} {y:<3} overlap {k:4d} expected {exp:7.1f}  z {z:+6.1f}   rank {i+1} of {len(rows)} (1 = most complementary)")
        print()


if __name__ == "__main__":
    main()
