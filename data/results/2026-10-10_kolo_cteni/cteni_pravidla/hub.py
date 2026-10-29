"""
The mark groups of rings 1 and 3 that hold two or three signs: in how many does exactly one sign belong to
a small set (o with the hook sign read r or s; or the vowel-like o a y), and how often do the same signs
dealt anew among the same group sizes do as well?  Usage: hub.py
"""

import random

GROUPS = ["o d", "l o", "y f", "s y", "v o", "v s", "a r", "o d", "l m", "f o", "s y", "a r", "v r", "d o l", "o k"]
SETS = {"o or the hook (r, s)": {"o", "r", "s"}, "o, a or y": {"o", "a", "y"}, "o alone": {"o"}}
DEALS = 20000

rng = random.Random(3)
groups = [g.split() for g in GROUPS]
signs = [s for g in groups for s in g]
sizes = [len(g) for g in groups]
for name, hub in SETS.items():
    real_one = sum(sum(s in hub for s in g) == 1 for g in groups)
    real_two = sum(sum(s in hub for s in g) >= 2 for g in groups)
    as_good = 0
    for _ in range(DEALS):
        dealt = signs[:]
        rng.shuffle(dealt)
        one = two = 0
        at = 0
        for size in sizes:
            n = sum(s in hub for s in dealt[at : at + size])
            at += size
            one += n == 1
            two += n >= 2
        as_good += one >= real_one
    print(f"{name}: exactly one in {real_one} of {len(groups)} groups, two in {real_two}; {sum(s in hub for s in signs)} of {len(signs)} signs belong; dealt anew as many in {as_good / DEALS:.4f}")
