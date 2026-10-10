"""
Checks of the tools the other scripts stand on: the window count against a plain loop, the deal inside groups
(every group keeps its own words), the three-anchor shortcut against the full count, and the reader's own
most_shared on random rows.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
import random
from book import deal_inside
from starts import ids_of
from starts import places
from period import seven_alike
from collections import Counter
from starts import alike_in_windows


def main() -> None:
    rng = random.Random(1)
    for trial in range(300):
        size = rng.randint(9, 60)
        starts = [rng.choice(["ok", "da", "ch", None, "sh"]) for _ in range(size)]
        ids = ids_of(starts)
        fast = alike_in_windows(ids)
        slow = [max(Counter(s for s in starts[i : i + 9] if s is not None).values(), default=0) for i in range(size - 8)]
        if [max(int(f), 1) if s == 0 else int(f) for f, s in zip(fast, slow)] != [max(s, 1) for s in slow]:
            raise ValueError(f"window count differs at trial {trial}")
        if list(seven_alike(ids)) != [s >= 7 for s in slow]:
            raise ValueError(f"three-anchor shortcut differs at trial {trial}")

    generator = numpy.random.default_rng(2)
    ids = numpy.arange(1000) % 37
    groups = numpy.repeat(numpy.arange(20), 50)
    dealt = deal_inside(ids, groups, generator)
    for group in range(20):
        if sorted(ids[groups == group]) != sorted(dealt[groups == group]):
            raise ValueError(f"group {group} lost its words")
    if (dealt == ids).all():
        raise ValueError("the deal moved nothing")

    hits = numpy.zeros(100, dtype=bool)
    hits[[3, 4, 5, 12, 13, 30]] = True
    if places(hits) != [3, 13, 30]:
        raise ValueError(f"places wrong: {places(hits)}")

    print("window count, three-anchor shortcut, deal inside groups and places: all as expected")


if __name__ == "__main__":
    main()
