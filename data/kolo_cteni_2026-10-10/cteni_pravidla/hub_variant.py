"""
The hub count once more with vs and ar taken as one group of four signs, and with ring 1 and ring 3 apart.
Usage: hub_variant.py
"""

import random

SETS = {"o or the hook (r, s)": {"o", "r", "s"}, "o, a or y": {"o", "a", "y"}}
CASES = {
    "vs and ar apart (15 groups)": ["o d", "l o", "y f", "s y", "v o", "v s", "a r", "o d", "l m", "f o", "s y", "a r", "v r", "d o l", "o k"],
    "vs ar as one group (14 groups)": ["o d", "l o", "y f", "s y", "v o", "v s a r", "o d", "l m", "f o", "s y", "a r", "v r", "d o l", "o k"],
    "ring 1 alone, vs and ar apart (10 groups)": ["v s", "a r", "o d", "l m", "f o", "s y", "a r", "v r", "d o l", "o k"],
    "ring 3 alone (5 groups)": ["o d", "l o", "y f", "s y", "v o"],
}
rng = random.Random(4)
for case, listed in CASES.items():
    groups = [g.split() for g in listed]
    signs = [s for g in groups for s in g]
    for name, hub in SETS.items():
        real = sum(sum(s in hub for s in g) == 1 for g in groups)
        as_good = 0
        for _ in range(20000):
            dealt = signs[:]
            rng.shuffle(dealt)
            at = one = 0
            for g in groups:
                one += sum(s in hub for s in dealt[at : at + len(g)]) == 1
                at += len(g)
            as_good += one >= real
        print(f"{case}; {name}: exactly one in {real} of {len(groups)}; dealt anew as many in {as_good / 20000:.4f}")
