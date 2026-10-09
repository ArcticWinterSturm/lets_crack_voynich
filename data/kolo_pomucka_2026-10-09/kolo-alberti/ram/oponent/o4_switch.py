"""
A second control for the candidate K4 (f in the first half of the wheel of f57v, p in the second). Dealing
the items of a ring anew breaks the order in which they were written; here the order is kept and only the
place where the hand changes the gallows is dealt: on every ring the one-legged gallows before a place
chosen at random round the ring (from its start) is f and after it p, as if the scribe changed the shape
once on the way round. Counted: how many of the nine gallows of rings 1, 3 and 4 then agree with the half
of the wheel they stand in.

And the order of f and p in every sequence of signs of the set that has both: all f before all p?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import olib
import random
from math import comb
from collections import Counter

DEALS = 400
SEED = 20261009
SEQUENCES = {
    "row of the wheel (ninth place, four quarters)": "ffpp",
    "ring 1 of the wheel, by the transliteration": "ffffpp",
    "ring 1 of the wheel, pchchy taken as the shape of soefchees": "fffffp",
    "column of signs of f66r": "ffffp",
    "column of signs of f49v": "fpp",
    "centre of the wheel clockwise (oparairdly, ocfhor)": "pf",
}


def main() -> None:
    wheel = olib.new_wheel()
    bounds = olib.quarter_bounds(wheel)
    rng = random.Random(SEED)
    gallows = {}
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        ring = wheel.standing(name)
        start = ring[0].start
        gallows[name] = [((item.middle - start) % 360, olib.quarter_of(item.middle, bounds) >= 3, item.text) for item in ring if any(glyph in ("f", "p") for glyph in olib.glyphs(item.text))]
        print(f"{name}, degrees from its start: " + "  ".join(f"{text} {along:.0f} ({'second' if late else 'first'} half)" for along, late, text in gallows[name]))

    dealt = Counter()
    for _ in range(DEALS):
        fits = 0
        for found in gallows.values():
            switch = rng.uniform(0, 360)
            fits += sum(1 for along, late, _ in found if (along > switch) == late)
        dealt[fits] += 1
    print(f"one change of the gallows per ring at a place dealt at random ({DEALS} deals): fits -> deals {dict(sorted(dealt.items()))}")
    print()

    print("sequences of the set with both f and p: are all f before all p?")
    chance = 1.0
    for name, order in SEQUENCES.items():
        sorted_so = "".join(sorted(order)) == order
        ways = comb(len(order), order.count("p"))
        print(f"  {name:<62} {' '.join(order):<12} {'yes' if sorted_so else 'no'} (1 order of {ways})")
    outside = ("row of the wheel (ninth place, four quarters)", "ring 1 of the wheel, by the transliteration", "column of signs of f66r", "column of signs of f49v")
    for name in outside:
        order = SEQUENCES[name]
        chance *= 1 / comb(len(order), order.count("p"))
    print(f"  the four sequences outside the centre sorted this way together: 1 deal of {1 / chance:.0f}, when the places of the gallows in each are dealt anew")
    sorted_ones = Counter()
    for _ in range(DEALS):
        count = 0
        for name in outside:
            order = list(SEQUENCES[name])
            rng.shuffle(order)
            count += order == sorted(order)
        sorted_ones[count] += 1
    print(f"  the gallows of each of the four dealt anew among their places ({DEALS} deals): sequences with all f before all p -> deals {dict(sorted(sorted_ones.items()))}; real 4 of 4")


if __name__ == "__main__":
    main()
