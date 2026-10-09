"""
Opponent: how much the two good turns of ring 3 (as drawn and +63) lean on choices of mine: vo read as two
marks (beak and loop) as yf is, and the tolerance. For every variant: the count as drawn, the best count over
the 720 turns and where, and how many of DEALT rings (units and gaps dealt again) have a turn as good.
"""

from __future__ import annotations

import numpy
import random
import o02_k1_nulls as nulls
import o02c_best_turn as turns
import opp

DEALT = 200
VARIANTS = (
    ("yf split, vo one item, 1.0 deg", {"yf": nulls.SPLIT["yf"]}, 1.0),
    ("yf and vo split, 1.0 deg", {"yf": nulls.SPLIT["yf"], "vo": (("v", 173.20, 176.90), ("o", 177.40, 179.45))}, 1.0),
    ("nothing split, 1.0 deg", {}, 1.0),
    ("yf split, vo one item, 0.75 deg", {"yf": nulls.SPLIT["yf"]}, 0.75),
    ("yf split, vo one item, 1.5 deg", {"yf": nulls.SPLIT["yf"]}, 1.5),
    ("yf and vo split, 0.75 deg", {"yf": nulls.SPLIT["yf"], "vo": (("v", 173.20, 176.90), ("o", 177.40, 179.45))}, 0.75),
)


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    middles = numpy.array([nulls.middle(sign) for sign in row])
    special = numpy.array([sign[0] in opp.SPECIAL for sign in row])
    for name, split, tight in VARIANTS:
        nulls.SPLIT, nulls.TIGHT = split, tight
        firsts, every = turns.best(third, middles, special)
        signs = sum(1 for item in nulls.split(third) if item[0] in nulls.MARKS)
        rng = random.Random(66)
        dealt_first, dealt_every, dealt_drawn = [], [], []
        for _ in range(DEALT):
            one, other = turns.best(nulls.shuffled(third, rng), middles, special)
            dealt_first.append(int(one.max()))
            dealt_every.append(int(other.max()))
            dealt_drawn.append(int(other[0]))
        print(f"== {name} ({signs} mark signs)")
        print(f"   first marks: drawn {firsts[0]}, best {firsts.max()} at {[float(turn) for turn in turns.TURNS[firsts == firsts.max()]]}; dealt rings with a turn as good as the best: {sum(1 for count in dealt_first if count >= firsts.max())} of {DEALT}")
        print(f"   all marks:   drawn {every[0]}, best {every.max()} at {[float(turn) for turn in turns.TURNS[every == every.max()]]}; dealt rings with a turn as good as the best: {sum(1 for count in dealt_every if count >= every.max())} of {DEALT}; dealt rings as good as the drawn count without turning: {sum(1 for count in dealt_drawn if count >= every[0])} of {DEALT}")


if __name__ == "__main__":
    main()
