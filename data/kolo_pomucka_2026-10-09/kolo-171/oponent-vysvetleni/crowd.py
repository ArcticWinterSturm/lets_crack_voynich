"""
Is it the crowd of single signs under 171 that carries trial 7? (the opponent's check; follows from
shuffled_wheel.py, where dealing the signs among the spots of single signs gave six words one time in eight)

Crowd     How many single signs of rings 1, 3 and 4 stand under each place of the row as drawn, and how wide
          the four copies of the place are together.
Laid out  The rings turned by an angle, by whole places, and with their items in a new order, DEALS times
          each: how often some place of the row has as many single signs under it as 171 has, and how often
          it is the place of 171 that has most.
Given     Six or more words at some place, split by how many single signs stand under that place: the share
          of wheels with a crowd of CROWD or more that reach six words, and of those without.
Kept      The spots under 171 kept and only their signs drawn anew from all single signs of the wheel
          (without putting back): how many words 171 then gets.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/crowd.py
"""

from __future__ import annotations

import core
import random
import collections
import shuffled_wheel as laid

DEALS = 4000
SEED = 20261009
ENOUGH = 6
INDEX = 13


def main() -> None:
    row, rings = core.drawn_wheel()
    pairs = core.pairs_of(core.column_of_leaf())
    singles = core.singles_of(rings)

    print("== single signs under each place of the row, the wheel as drawn ==")
    drawn = core.cells_by_place(row, singles)
    crowd = [sum(len(quarters) for quarters in place.values()) for place in drawn]
    for place, size in enumerate(crowd):
        width = sum((row[place + quarter * core.QUARTER][2] - row[place + quarter * core.QUARTER][1]) % 360 for quarter in range(core.QUARTERS))
        print(f"  {place + 1:>2} {laid.said(row, place):<7} width of the four copies {width:5.1f}°  single signs under it {size}  different {len(drawn[place])}")
    print(f"  single signs on the three rings: {len(singles)}; standing under some sign of the row: {sum(crowd)}\n")

    real = crowd[INDEX]
    ways = (("angle", laid.angle_turned), ("places", laid.place_turned), ("order", laid.reordered))
    for name, laid_out in ways:
        rng = random.Random(SEED)
        largest, at_index, with_crowd, without = [], 0, [0, 0], [0, 0]
        for _ in range(DEALS):
            cells = core.cells_by_place(row, core.singles_of(laid_out(rings, rng)))
            sizes = [sum(len(quarters) for quarters in place.values()) for place in cells]
            counts = core.counts_by_place(pairs, cells)
            largest.append(max(sizes))
            at_index += sizes[INDEX] == max(sizes)
            words = max(found for found, _ in counts)
            tally = with_crowd if max(sizes) >= real else without
            tally[0] += 1
            tally[1] += words >= ENOUGH

        spread = collections.Counter(largest)
        print(f"== {name}, {DEALS} wheels ==")
        print(f"  the largest crowd under one place: usually {sorted(largest)[DEALS // 2]}; {real} or more in {sum(size >= real for size in largest)} of {DEALS}; the place of 171 has the largest crowd in {at_index}")
        print("  largest crowd: " + "  ".join(f"{size}: {spread[size]}" for size in sorted(spread)))
        print(f"  wheels with a crowd of {real} or more: {with_crowd[0]}, of them with {ENOUGH} or more words at some place {with_crowd[1]}")
        print(f"  wheels without: {without[0]}, of them with {ENOUGH} or more words at some place {without[1]}\n")

    print(f"== the nine spots under 171 kept, their signs drawn anew from the single signs of the wheel, {DEALS} times ==")
    spots = [(sign, quarter) for sign, quarters in drawn[INDEX].items() for quarter in sorted(quarters)]
    texts = [item[0] for item in singles]
    rng = random.Random(SEED)
    found = []
    for _ in range(DEALS):
        cells: core.Cells = {}
        for text, (_, quarter) in zip(rng.sample(texts, len(spots)), spots):
            cells.setdefault(text, set()).add(quarter)

        found.append(sum(core.across(word, cells, None) for word in pairs))

    spread = collections.Counter(found)
    print(f"  words under 171: usually {sorted(found)[DEALS // 2]}; {ENOUGH} or more in {sum(words >= ENOUGH for words in found)} of {DEALS}")
    print("  words: " + "  ".join(f"{words}: {spread[words]}" for words in sorted(spread)))


if __name__ == "__main__":
    main()
