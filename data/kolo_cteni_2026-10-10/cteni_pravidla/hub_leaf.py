"""
Unseen part for the hub reading of the mark groups: the sign groups next to the fifteen column words of
the leaf. Does each hold exactly one of o / r / s?  And: per line of the leaf, how many of its words begin
with the same two signs (as written; with q dropped and t as k, f as p).
Usage (from data/): hub_leaf.py <folder of this script>
"""

import sys
import random
from collections import Counter

sys.path.insert(0, sys.argv[1])
import wheel
from lines import GLYPHS

HUB = {"o", "r", "s"}
groups = [[line["sign"] for line in block["lines"]] for block in wheel.LEAF]
real = sum(sum(s in HUB for s in g) == 1 for g in groups if len(g) >= 2)
many = sum(len(g) >= 2 for g in groups)
signs = [s for g in groups for s in g]
rng = random.Random(5)
as_good = 0
for _ in range(20000):
    dealt = signs[:]
    rng.shuffle(dealt)
    at = 0
    one = 0
    for g in groups:
        if len(g) >= 2:
            one += sum(s in HUB for s in dealt[at : at + len(g)]) == 1
        at += len(g)
    as_good += one >= real
print("groups:", " | ".join(" ".join(g) for g in groups))
print(f"exactly one of o, r, s in {real} of {many} groups of two or three; dealt anew as many in {as_good / 20000:.3f}")

FOLD = {"t": "k", "f": "p", "cth": "ckh", "cfh": "cph", "sh": "ch"}
print()
print("words of a line that begin with the same two signs")
for column, sign, locus, words in wheel.leaf_lines():
    raw = Counter(tuple(GLYPHS.findall(w)[:2]) for w in words if len(GLYPHS.findall(w)) >= 2)
    folded = Counter(tuple(FOLD.get(g, g) for g in [x for x in GLYPHS.findall(w) if x != "q"][:2]) for w in words)
    top_raw, n_raw = raw.most_common(1)[0]
    top_fold, n_fold = folded.most_common(1)[0]
    print(f"  {locus} {sign:4s} {len(words):2d} words; as written {n_raw} begin {''.join(top_raw)}; q dropped, t as k, f as p, sh as ch: {n_fold} begin {''.join(top_fold)}")
