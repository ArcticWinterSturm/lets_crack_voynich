"""
Do the signs of the column of f49v, the other leaf with a column of signs, have a place of the row under
which they stand in different quarters? (the opponent's check, point 3)

The column is taken as ZNACKY.md has it, with its six groups (the cycle of six signs three times, the two
insertions and the rest): f o r y e 140 | k s | p o 192 y e 140 | 164 | p o 192 y e 140 | d y e k y. The
leaf has no column of words; a group stands for the word. Twice: with 192 (the second shape of r) as a sign
of its own, and read r as scripts/column_f49v.py reads it.

Places    For every place of the row: the signs of the column that stand under it as single signs of rings
          1, 3 and 4, with their quarters; the groups that have two different ones in different quarters;
          how many of the twenty-six signs of the column are signs that stand under the place.
Laid out  The rings turned by an angle, by whole places, and with their items in a new order, DEALS times
          each: how often some place of the row has as many groups as the best place of the wheel as drawn.
Kept      The nine spots under 171 kept and their signs drawn anew from the single signs of the wheel:
          how many groups 171 then gets.
Walk      The column replaced by twenty-six single signs of ring 4 one after another, from every start.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/f49v.py
"""

from __future__ import annotations

import core
import random
import collections
import shuffled_wheel as laid
import f66r_signs_under_numbers as under

DEALS = 4000
SEED = 20261009
INDEX = 13
RING_4 = "prstenec4"
COLUMN = (
    ("cycle 1", ["f", "o", "r", "y", "e", "140"]),
    ("insertion 1", ["k", "s"]),
    ("cycle 2", ["p", "o", "192", "y", "e", "140"]),
    ("insertion 2", ["164"]),
    ("cycle 3", ["p", "o", "192", "y", "e", "140"]),
    ("rest", ["d", "y", "e", "k", "y"]),
)
NUMBERED = ("140", "164", "192")


def main() -> None:
    row, rings = core.drawn_wheel()
    singles = core.singles_of(rings)
    cells = core.cells_by_place(row, singles)

    for name, column in (("192 a sign of its own", list(COLUMN)), ("192 read r", [(group, ["r" if sign == "192" else sign for sign in signs]) for group, signs in COLUMN])):
        print(f"==== {name} ====\n")
        pairs = pairs_of(column)
        signs = [sign for _, group in column for sign in group]

        print("== the wheel as drawn, place by place of the row ==")
        counts = core.counts_by_place(pairs, cells)
        for place, (found, opposite) in enumerate(counts):
            standing = "  ".join(f"{sign} q{','.join(str(quarter) for quarter in sorted(quarters))}" for sign, quarters in sorted(cells[place].items()) if sign in signs)
            groups = ", ".join(group for (group, _), of_group in zip(column, pairs) if core.across(of_group, cells[place], None))
            covered = sum(sign in cells[place] for sign in signs)
            print(f"  {place + 1:>2} {laid.said(row, place):<7} groups {found} opposite {opposite}  signs of the column that are under it {covered:>2} of {len(signs)}   {standing:<34} {groups}")
        best = max(found for found, _ in counts)
        print()

        print(f"== the wheel laid out anew, {DEALS} times each way: some place with {best} or more groups ==")
        for way, laid_out in (("angle", laid.angle_turned), ("places", laid.place_turned), ("order", laid.reordered), ("in ring", laid.relabelled_in_ring)):
            rng = random.Random(SEED)
            largest = [max(found for found, _ in core.counts_by_place(pairs, core.cells_by_place(row, core.singles_of(laid_out(rings, rng))))) for _ in range(DEALS)]
            spread = collections.Counter(largest)
            print(f"  {way}: usually {sorted(largest)[DEALS // 2]}; {best} or more in {sum(found >= best for found in largest)} of {DEALS}   ({'  '.join(f'{found}: {spread[found]}' for found in sorted(spread))})")
        print()

        print(f"== the nine spots under 171 kept, their signs drawn anew from the single signs of the wheel, {DEALS} times ==")
        spots = [quarter for quarters in cells[INDEX].values() for quarter in sorted(quarters)]
        texts = [item[0] for item in singles]
        rng = random.Random(SEED)
        found = []
        for _ in range(DEALS):
            again: core.Cells = {}
            for text, quarter in zip(rng.sample(texts, len(spots)), spots):
                again.setdefault(text, set()).add(quarter)

            found.append(sum(core.across(group, again, None) for group in pairs))

        spread = collections.Counter(found)
        print(f"  groups under 171: usually {sorted(found)[DEALS // 2]}; {counts[INDEX][0]} or more in {sum(groups >= counts[INDEX][0] for groups in found)} of {DEALS}   ({'  '.join(f'{groups}: {spread[groups]}' for groups in sorted(spread))})\n")

        print("== the column replaced by a walk along ring 4 ==")
        walk = [item[0] for item in rings[RING_4] if under.is_single(item[0])]
        walks = [cut(column, walk[start:] + walk[:start]) for start in range(len(walk))] + [cut(column, walk[start::-1] + walk[:start:-1]) for start in range(len(walk))]
        walked = [core.counts_by_place(pairs_of(again), cells)[INDEX][0] for again in walks]
        spread = collections.Counter(walked)
        print(f"  groups under 171: usually {sorted(walked)[len(walked) // 2]}   ({'  '.join(f'{groups}: {spread[groups]}' for groups in sorted(spread))})\n")


def pairs_of(column: list[tuple[str, list[str]]]) -> list[list[tuple[str, str]]]:
    """
    The pairs of different signs of every group, numbered signs left out.
    """
    return core.pairs_of([(group, [sign for sign in signs if sign not in NUMBERED]) for group, signs in column])


def cut(column: list[tuple[str, list[str]]], signs: list[str]) -> list[tuple[str, list[str]]]:
    out, at = [], 0
    for group, of_group in column:
        out.append((group, signs[at : at + len(of_group)]))
        at += len(of_group)

    return out


if __name__ == "__main__":
    main()
