"""
Do the two leaves with a column of signs point at one place of the row of f57v more than a wheel laid out
anew lets them? (the opponent's check after f49v.py: all five groups of the column of f49v count under 171,
the place of f66r)

Drawn     For every place of the row the words of f66r and the groups of f49v that count there.
Laid out  The rings turned by an angle, by whole places, with their items in a new order, and with the
          single signs dealt among the spots of single signs of their ring, DEALS times each: how often
          some place of the row has six or more words of f66r, how often some place has all five groups of
          f49v, and how often one and the same place has both. Twice for f49v: 192 a sign of its own, and
          read r.
Core      The same asked of the two commonest signs alone: how often some place of the row has y and o
          under it in different quarters.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/both_leaves.py
"""

from __future__ import annotations

import core
import f49v
import random
import shuffled_wheel as laid

DEALS = 20000
SEED = 20261009
WORDS = 6
GROUPS = 5


def main() -> None:
    row, rings = core.drawn_wheel()
    pairs = core.pairs_of(core.column_of_leaf())
    others = {"192 a sign of its own": f49v.pairs_of(list(f49v.COLUMN)), "192 read r": f49v.pairs_of([(group, ["r" if sign == "192" else sign for sign in signs]) for group, signs in f49v.COLUMN])}
    core_pair = [[("o", "y")]]

    print("== the wheel as drawn ==")
    cells = core.cells_by_place(row, core.singles_of(rings))
    for place in range(core.QUARTER):
        words = core.counts_by_place(pairs, cells)[place][0]
        groups = [core.counts_by_place(of_groups, cells)[place][0] for of_groups in others.values()]
        print(f"  {place + 1:>2} {laid.said(row, place):<7} words of f66r {words}   groups of f49v {groups[0]} ({groups[1]} with 192 read r)   y and o in different quarters: {'yes' if core.across(core_pair[0], cells[place], None) else 'no'}")
    print()

    ways = (("angle", laid.angle_turned), ("places", laid.place_turned), ("order", laid.reordered), ("in ring", laid.relabelled_in_ring))
    for way, laid_out in ways:
        rng = random.Random(SEED)
        leaf = some_core = 0
        other = dict.fromkeys(others, 0)
        both = dict.fromkeys(others, 0)
        for _ in range(DEALS):
            again = core.cells_by_place(row, core.singles_of(laid_out(rings, rng)))
            words = [found for found, _ in core.counts_by_place(pairs, again)]
            leaf += max(words) >= WORDS
            some_core += any(core.across(core_pair[0], place, None) for place in again)
            for name, of_groups in others.items():
                groups = [found for found, _ in core.counts_by_place(of_groups, again)]
                other[name] += max(groups) >= GROUPS
                both[name] += any(found >= WORDS and of_other >= GROUPS for found, of_other in zip(words, groups))

        print(f"== {way}, {DEALS} wheels ==")
        print(f"  some place with {WORDS} or more words of f66r: {leaf}")
        for name in others:
            print(f"  f49v with {name}: some place with all {GROUPS} groups {other[name]}; one place with both {both[name]}")
        print(f"  some place with y and o under it in different quarters: {some_core}\n")


if __name__ == "__main__":
    main()
