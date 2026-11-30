"""
Shared pieces of the second reading of three descriptive findings about the wheel of f57v (30 Nov 2026).

Everything is read in the alphabet of the wheel (box.sources, canon): `ch` and `sh` are signs of the wheel, one unit
each, a bench with a gallows (`ckh`, `cth`, `cph`, `cfh`) is one unit as written, the family of `a` (`aiin`, `ar`,
`al` ...) one unit. A word is the tuple of the units of its first (canonical) reading.

The run of `e` and the ending
    A run is a maximal row of consecutive units `e`. The split takes the LAST run of the word: the ending is every
    unit after it, so an ending never holds an `e`. A word whose last run stands at its end has no ending and is
    left out. `ch`, `sh` and the benches are not `e`.
"""

from __future__ import annotations

import math
import random
from collections import Counter
from collections.abc import Callable
from collections.abc import Iterable
from collections.abc import Sequence

from box import sources
from box.wheel import cut

Units = tuple[str, ...]
GALLOWS = ("k", "t", "f", "p")
BENCH_SIGNS = ("ch", "sh", "ckh", "cth", "cph", "cfh")
INSCRIBED_RINGS = (1, 3, 4)
MIN_WORD_UNITS = 2


def units_of(word: sources.Word) -> Units:
    return tuple(word.readings()[0])


def is_written(units: Units) -> bool:
    """Every unit is a sign that is written in the text: no mark of the row, no unreadable sign."""
    return bool(units) and all(unit.isalpha() and unit not in ("v", "x") for unit in units)


def book_words(pages: Iterable, min_units: int = 1) -> list[Units]:
    words = (units_of(word) for page in pages for word in page.words())
    return [units for units in words if is_written(units) and len(units) >= min_units]


def wheel_items(rings: Sequence[int] = INSCRIBED_RINGS, min_units: int = 1) -> list[tuple[int, Units]]:
    """The items of the rings as (ring, units), without the items that hold a mark of the row."""
    found = []
    for ring in rings:
        for item in cut.items(ring):
            units = tuple(unit.eva for unit in item.units)
            if is_written(units) and len(units) >= min_units:
                found.append((ring, units))

    return found


def split_at_last_run(units: Units) -> tuple[int, Units] | None:
    """(length of the last run of `e`, the ending after it), or None when there is no run or nothing after it."""
    last = max((k for k, unit in enumerate(units) if unit == "e"), default=None)
    if last is None or last == len(units) - 1:
        return None

    first = last
    while first > 0 and units[first - 1] == "e":
        first -= 1

    return last - first + 1, units[last + 1 :]


def endings_by_run(words: Iterable[Units]) -> dict[int, Counter[Units]]:
    """The endings after the last run of `e`, counted by the length of the run (3 stands for three and more)."""
    counted: dict[int, Counter[Units]] = {1: Counter(), 2: Counter(), 3: Counter()}
    for units in words:
        split = split_at_last_run(units)
        if split is None:
            continue

        run, ending = split
        counted[min(run, 3)][ending] += 1

    return counted


def last_units(count: int) -> Callable[[Units], Units]:
    def ending(units: Units) -> Units:
        return units[-count:]

    return ending


def first_unit(units: Units) -> Units:
    return units[:1]


def profile(words: Iterable[Units], feature: Callable[[Units], Units]) -> Counter[Units]:
    return Counter(feature(units) for units in words)


def jensen_shannon(left: Counter, right: Counter) -> float:
    """The Jensen-Shannon divergence of two profiles in bits (0 the same, 1 nothing shared)."""
    n_left = sum(left.values())
    n_right = sum(right.values())
    total = 0.0
    for key in left.keys() | right.keys():
        p = left[key] / n_left
        q = right[key] / n_right
        middle = (p + q) / 2
        if p:
            total += 0.5 * p * math.log2(p / middle)
        if q:
            total += 0.5 * q * math.log2(q / middle)

    return total


def by_length(words: Iterable[Units]) -> dict[int, list[Units]]:
    pools: dict[int, list[Units]] = {}
    for units in words:
        pools.setdefault(len(units), []).append(units)

    return pools


def sample_of_lengths(pools: dict[int, list[Units]], lengths: Sequence[int], rng: random.Random) -> list[Units]:
    """One word of the pool for every length asked; a length the pool does not have takes the nearest it has."""
    drawn = []
    for length in lengths:
        nearest = length if length in pools else min(pools, key=lambda have: (abs(have - length), have))
        drawn.append(rng.choice(pools[nearest]))

    return drawn


def share_at_least(draws: Sequence[float], value: float) -> float:
    return sum(x >= value for x in draws) / len(draws)


def share_at_most(draws: Sequence[float], value: float) -> float:
    return sum(x <= value for x in draws) / len(draws)


def mean(xs: Sequence[float]) -> float:
    return sum(xs) / len(xs)


def spread(xs: Sequence[float]) -> float:
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def text_of(units: Units) -> str:
    return "".join(units)
