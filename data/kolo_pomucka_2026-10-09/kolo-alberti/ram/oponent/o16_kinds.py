"""
The candidate K4 (f in the first half of the wheel of f57v, p in the second) with the words left where they
stand and only the kind of the one-legged gallows dealt anew among the places: every way of putting the p
among the places is counted, and how many ways agree with the halves as well as the real wheel or better.

Four countings: the nine gallows of rings 1, 3 and 4 or the eleven with the two of the centre (the p of
oparairdly at 128 degrees, in the first half; the f of ocfhor at 225.5 degrees, in the second), and pchchy
of ring 1 read p (the transliteration) or f (its shape on the scan).

Nothing here is a test; it says "the real wheel k of n, so many ways of the dealing do as well".

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

from math import comb
from itertools import combinations

RINGS = [("soefchees", 1, "f"), ("defo", 1, "f"), ("f", 1, "f"), ("ofol", 1, "f"), ("pchchy", 2, "p"), ("opaiin", 2, "p"), ("ofchey", 1, "f"), ("yf", 1, "f"), ("f of ring 4", 1, "f")]
CENTRE = [("oparairdly", 1, "p"), ("ocfhor", 2, "f")]


def main() -> None:
    for said, gallows in (("rings 1, 3 and 4", RINGS), ("rings 1, 3 and 4 and the centre", RINGS + CENTRE)):
        for reading, shape in (("pchchy read p", "p"), ("pchchy read f, as its shape", "f")):
            kinds = [shape if name == "pchchy" else kind for name, _, kind in gallows]
            halves = [half for _, half, _ in gallows]
            real = agreeing(halves, [place for place, kind in enumerate(kinds) if kind == "p"])
            ways = [agreeing(halves, chosen) for chosen in combinations(range(len(gallows)), kinds.count("p"))]
            print(f"{said}, {reading}: the real wheel {real} of {len(gallows)}; the {kinds.count('p')} p put on any places: {comb(len(gallows), kinds.count('p'))} ways, {sum(1 for count in ways if count >= real)} of them agree as well or better")


def agreeing(halves: list[int], with_p: list[int] | tuple[int, ...]) -> int:
    """
    How many gallows agree with their half when the p stand on the given places: f in the first half, p in
    the second.
    """
    return sum(1 for place, half in enumerate(halves) if (place in with_p) == (half == 2))


if __name__ == "__main__":
    main()
