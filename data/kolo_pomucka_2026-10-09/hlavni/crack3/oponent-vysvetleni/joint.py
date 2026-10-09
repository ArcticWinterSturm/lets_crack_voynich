"""
Two more checks of the simpler explanation of trial 7 (nine common single signs stand under 171, and any
column of such signs pairs up there).

Both      The nine spots under 171 kept and their signs drawn anew from the single signs of the wheel, DEALS
          times: how often the column of f66r gets six or more words and the column of f49v all its five
          groups, each by itself and both from the same draw. Twice for f49v: 192 a sign of its own, and
          read r.
Share     How many of the single signs of the wheel, of ring 4, and of the signs of each column are signs of
          a kind that stands under 171.
Above     Line starts of the book seldom repeat the sign of the line above. The column of f66r repeats a
          sign right below itself once (f f). The signs dealt among the lines, DEALS times, and of the deals
          with no more such repeats than written: how many give six or more words under 171.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/joint.py
"""

from __future__ import annotations

import core
import f49v
import random
import shuffled_wheel as laid
import f66r_signs_under_numbers as under

DEALS = 4000
MANY = 40000
SEED = 20261009
INDEX = 13
RING_4 = "prstenec4"


def main() -> None:
    row, rings = core.drawn_wheel()
    singles = core.singles_of(rings)
    cells = core.cells_by_place(row, singles)
    column = core.column_of_leaf()
    pairs = core.pairs_of(column)
    other = {"192 a sign of its own": list(f49v.COLUMN), "192 read r": [(group, ["r" if sign == "192" else sign for sign in signs]) for group, signs in f49v.COLUMN]}

    print(f"== the nine spots under 171 kept, their signs drawn anew, {DEALS} times ==")
    spots = [quarter for quarters in cells[INDEX].values() for quarter in sorted(quarters)]
    texts = [item[0] for item in singles]
    for name, groups in other.items():
        of_groups = f49v.pairs_of(groups)
        real = sum(core.across(group, cells[INDEX], None) for group in of_groups)
        rng = random.Random(SEED)
        leaf_enough = other_enough = both = 0
        for _ in range(DEALS):
            again: core.Cells = {}
            for text, quarter in zip(rng.sample(texts, len(spots)), spots):
                again.setdefault(text, set()).add(quarter)

            words = sum(core.across(word, again, None) for word in pairs) >= 6
            found = sum(core.across(group, again, None) for group in of_groups) >= real
            leaf_enough += words
            other_enough += found
            both += words and found
        print(f"  f49v with {name}: f66r six or more words {leaf_enough}; f49v {real} or more groups {other_enough}; both {both} of {DEALS}")
    print()

    print("== signs of a kind that stands under 171 ==")
    kinds = set(cells[INDEX])
    leaf_signs = [sign for _, signs in column for sign in under.letters_of(signs)]
    other_signs = [sign for _, signs in f49v.COLUMN for sign in signs if sign not in f49v.NUMBERED]
    listed = (
        ("single signs of rings 1, 3 and 4", texts),
        ("single signs of ring 4", [item[0] for item in rings[RING_4] if under.is_single(item[0])]),
        ("signs of the column of f66r (numbered ones left out)", leaf_signs),
        ("signs of the column of f49v (numbered ones left out)", other_signs),
    )
    print(f"  kinds under 171: {' '.join(sorted(kinds))}")
    for name, signs in listed:
        print(f"  {name}: {sum(sign in kinds for sign in signs)} of {len(signs)}")
    print()

    print(f"== the signs of f66r dealt among the lines with no more repeats right below than written, {MANY} deals ==")
    written = repeats_below(column)
    print(f"  as written: a sign repeated right below itself {written} time(s)")
    for name, paragraphs in (("the whole leaf", None), ("inside paragraphs", laid.paragraphs_of_signs())):
        kept = enough = enough_of_all = 0
        for number in range(MANY):
            again = under.deal(column, random.Random(SEED + number), paragraphs)
            words = core.counts_by_place(core.pairs_of(again), cells)[INDEX][0] >= 6
            enough_of_all += words
            if repeats_below(again) > written:
                continue

            kept += 1
            enough += words
        print(f"  {name}: six or more words under 171 in {enough_of_all} of {MANY} deals; of the {kept} deals with no more repeats than written in {enough}")


def repeats_below(column: core.Groups) -> int:
    signs = [sign for _, group in column for sign in group]
    return sum(one == other for one, other in zip(signs, signs[1:]))


if __name__ == "__main__":
    main()
