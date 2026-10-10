"""
A guess at the kind of thing, tried: are the rests like marks of a count (units that repeat and keep an order)?

If a rest were a unit of an additive count (as I, V, X in Roman numbers), the same rest would follow itself more
often than chance, and two different rests would stand in one order much more often than in the other.
Counted, on the TOP commonest loose rests, neighbours inside a line:
   itself    the share of neighbouring pairs of these rests that are the same rest twice
   order     for pairs of different rests: the share of pairs standing in the commoner of their two orders
             (0.5 = no order, 1 = always the same order), every pair of rests weighing by its number of places
   in turn   whether the orders fit one ranking: the share of pairs that agree with the best ranking found by
             sorting the rests by how often they stand first
Null      the seam kept (dvoji_count_runs.seam_shuffle), SHUFFLES deals. The seam itself makes order (the end of
          a word sets the start of the next), which is why the null keeps it.
Halves    hands 1 and 2+3 apart, to see the same thing twice.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_order_run.txt
"""

from __future__ import annotations

import random
import statistics
from collections import Counter

import dvoji_base as base
from dvoji_count_runs import cached_key
from dvoji_count_runs import seam_shuffle

TOP = 12
SHUFFLES = 20
SEED = 20261019


def main() -> None:
    lines = base.read("clean")
    rng = random.Random(SEED)
    dealt = [seam_shuffle(lines, rng) for _ in range(SHUFFLES)]
    for name, hands in (("all hands", "12345-"), ("hand 1", "1"), ("hands 2 and 3", "23")):
        mine = [line for line in lines if next(unit for unit in line if unit is not None).hand in hands]
        counts = Counter(cached_key(unit.text, "loose") for line in mine for unit in line if unit is not None and not unit.mark)
        top = [rest for rest, _ in counts.most_common(TOP)]
        real = measured(mine, top)
        null = [measured([line for line in deal if next(unit for unit in line if unit is not None).hand in hands], top) for deal in dealt]
        print(f"\n########## {name}: the {TOP} commonest rests: {' '.join(top)}")
        for key in real:
            values = [found[key] for found in null]
            mean, spread = statistics.fmean(values), statistics.pstdev(values)
            print(f"   {key:58} {real[key]:8.3f} | null {mean:8.3f} ± {spread:6.3f} | {(real[key] - mean) / spread if spread else float('nan'):+5.1f}")


def measured(lines: list[base.Line], top: list[str]) -> dict[str, float]:
    pairs = Counter()
    for line in lines:
        keys = [None if unit is None or unit.mark else cached_key(unit.text, "loose") for unit in line]
        for one, two in zip(keys, keys[1:]):
            if one in top and two in top:
                pairs[one, two] += 1
    total = sum(pairs.values())
    same = sum(times for (one, two), times in pairs.items() if one == two)
    different = total - same
    commoner = sum(max(pairs[one, two], pairs[two, one]) for at, one in enumerate(top) for two in top[at + 1 :])
    first = Counter()
    for (one, two), times in pairs.items():
        if one != two:
            first[one] += times
            first[two] -= times
    ranking = {rest: at for at, (rest, _) in enumerate(sorted(first.items(), key=lambda item: -item[1]))}
    in_turn = sum(times for (one, two), times in pairs.items() if one != two and ranking[one] < ranking[two])
    return {
        "pairs of neighbours among these rests": float(total),
        "the same rest twice (share of the pairs)": same / total,
        "different rests in the commoner of their two orders": commoner / different,
        "different rests in the order of one ranking": in_turn / different,
    }


if __name__ == "__main__":
    main()
