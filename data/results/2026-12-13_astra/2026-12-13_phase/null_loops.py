"""Rescan both rings and all 68 shifts on each matched deal."""

import sys
from collections import Counter
from itertools import pairwise
from random import Random

from box.wheel import dealt_items
from loops import Discs, cut, fragments, layout, outcomes, pieces


def draw(d, seed, atom=cut.UNIT, runs=True):
    items = {k: cut.items(k) for k in (1, 3, 4)}
    if seed is not None:
        items = dealt_items.dealt_rings(items, Random(seed), matched=True)
    inscription = {k: [cut.atoms_of(item, atom) for item in lst] for k, lst in items.items()}
    return layout(d, atom, runs, inscriptions=inscription)


def score(rings, repeats):
    best = [0] * 6
    for k in (3, 4):
        for shift in range(68):
            table = pieces(rings, k, shift)
            loops = {w for w in repeats if outcomes(table, w) & {0, 17, 34, 51}}
            values = [
                int("qokeedy" in loops),
                len(loops),
                sum(repeats[w] for w in loops),
                sum("q" not in w for w in loops),
                len(loops) if "qokeedy" in loops else 0,
                int("qokeedy" in loops and "qokedy" in loops),
            ]
            best = [max(i, j) for i, j in zip(best, values)]
    return best


def main():
    reps = Counter(a for _, s in fragments() for a, b in pairwise(s) if a == b)
    d = Discs.drawn()
    orig = draw(d, None)
    assert orig == layout(d, cut.UNIT, True)
    base = score(orig, reps)
    print("observed", *base, flush=True)
    for i in range(int(sys.argv[1])):
        result = score(draw(d, 17100 + i), reps)
        print(i, *result, flush=True)


if __name__ == "__main__":
    main()
