"""
Which lines of f66r carry the first three words of ring 3 of the wheel (daiin otey ofchey) in order?

For every line the most of the three words it has in order, each at least CLOSE alike
(f66r_along_rings.likeness), with other words between allowed; and the same for the three words of ring 1
that stand round the 171 of the second quarter (daiir otey dshdy).

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/opening_triple.py
"""

from __future__ import annotations

import common
import itertools
import f66r_along_rings as along

CLOSE = 0.75
TRIPLES = {"ring 3 from its start": ("daiin", "otey", "ofchey"), "ring 1 round the 171 of quarter 2": ("daiir", "otey", "dshdy")}


def main() -> None:
    lines = [line for line in common.lines_of_leaf() if line.number]
    for said, triple in TRIPLES.items():
        print(f"== {said}: {' '.join(triple)} ==")
        for line in lines:
            count, how = in_order(line.words, triple)
            if count >= 2:
                print(f"  line {line.number:>2} {line.sign:<4} {count} of 3   {how}")
        print()


def in_order(words: list[str], triple: tuple[str, ...]) -> tuple[int, str]:
    best = (0, "")
    for size in range(len(triple), 0, -1):
        for chosen in itertools.combinations(range(len(triple)), size):
            for places in itertools.combinations(range(len(words)), size):
                if all(along.likeness(words[place], triple[item]) >= CLOSE for place, item in zip(places, chosen)):
                    return size, "  ".join(f"{words[place]}={triple[item]}" for place, item in zip(places, chosen))
    return best


if __name__ == "__main__":
    main()
