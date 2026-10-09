"""
The check of both_leaves.py with "under" taken as a fixed reach from the middle of the sign of the row
(2.5 and 3 degrees), so that the width of 171 gives it no more room than any other place has.

Drawn     Under 171: the words of f66r and the groups of f49v (192 a sign of its own, and read r).
Laid out  The rings turned by an angle and with their items in a new order, DEALS times each: some place
          with six or more words of f66r, some place with all five groups of f49v, one place with both.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/both_leaves_reach.py
"""

from __future__ import annotations

import core
import f49v
import random
import tolerance
import shuffled_wheel as laid

DEALS = 10000
SEED = 20261009
INDEX = 13
WORDS = 6
GROUPS = 5
REACHES = (2.5, 3.0)


def main() -> None:
    row, rings = core.drawn_wheel()
    pairs = core.pairs_of(core.column_of_leaf())
    others = {"192 a sign of its own": f49v.pairs_of(list(f49v.COLUMN)), "192 read r": f49v.pairs_of([(group, ["r" if sign == "192" else sign for sign in signs]) for group, signs in f49v.COLUMN])}

    for reach in REACHES:
        standing = tolerance.within(reach)
        cells = tolerance.cells_by_place(row, core.singles_of(rings), standing)
        print(f"== within {reach} degrees ==")
        print(f"  as drawn under 171: words of f66r {core.counts_by_place(pairs, cells)[INDEX][0]}; groups of f49v " + ", ".join(f"{core.counts_by_place(of_groups, cells)[INDEX][0]} ({name})" for name, of_groups in others.items()))
        for way, laid_out in (("angle", laid.angle_turned), ("order", laid.reordered)):
            rng = random.Random(SEED)
            leaf = 0
            other = dict.fromkeys(others, 0)
            both = dict.fromkeys(others, 0)
            for _ in range(DEALS):
                again = tolerance.cells_by_place(row, core.singles_of(laid_out(rings, rng)), standing)
                words = [found for found, _ in core.counts_by_place(pairs, again)]
                leaf += max(words) >= WORDS
                for name, of_groups in others.items():
                    groups = [found for found, _ in core.counts_by_place(of_groups, again)]
                    other[name] += max(groups) >= GROUPS
                    both[name] += any(found >= WORDS and of_other >= GROUPS for found, of_other in zip(words, groups))

            print(f"  {way}, {DEALS} wheels: six or more words of f66r at some place {leaf}; " + "; ".join(f"f49v {name}: all five groups {other[name]}, one place with both {both[name]}" for name in others))
        print()


if __name__ == "__main__":
    main()
