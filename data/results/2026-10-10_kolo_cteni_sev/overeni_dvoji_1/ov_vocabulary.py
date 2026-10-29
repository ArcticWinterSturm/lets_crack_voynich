"""
Is f66r's share of the wheel's rarer word classes more than a page gets from any set of classes of that kind?

Seen in ov_more.py (b): of the loose classes of the wheel's words that the book writes at most 300 times, f66r
holds 40 words where its size gives 15.8, the lowest chance of all pages. A page of an odd hand could stand first
for many sets of rare classes, so:
Null      SETS sets of classes drawn from the book, one class for every class of the wheel's set with a count
          within a quarter of its count (the class itself left out). For every set the same count: words of
          the set on every page against the page's share, Poisson tail, the rank of the page.
Counted   for f66r, f86v5, f86v6: how often the page stands first, among the first four, and how often its tail
          is as small as with the wheel's set. Three ceilings (20, 100, 300).

Text      form clean, level loose, f57v left out of the book.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > ov_vocabulary_run.txt
"""

from __future__ import annotations

import math
import random
from collections import Counter
from collections import defaultdict

import ov_base as base

LEVEL = "loose"
CEILINGS = (20, 100, 300)
SETS = 1000
SEED = 20261014
NEAR = 0.25


def main() -> None:
    lines = [line for line in base.book("clean") if next(word for word in line if word is not None).page != "f57v"]
    words = [word for line in lines for word in line if word is not None]
    counts = Counter(base.key(word.text, LEVEL) for word in words)
    per_page = Counter(word.page for word in words)
    on_page = defaultdict(Counter)
    for word in words:
        on_page[base.key(word.text, LEVEL)][word.page] += 1
    wheel = {base.key(word.text, LEVEL) for items in base.wheel().values() for word in items if not word.mark} | {base.key("dairal", LEVEL)}
    rng = random.Random(SEED)
    for ceiling in CEILINGS:
        mine = sorted(name for name in wheel if 0 < counts[name] <= ceiling)
        real = ranked(mine, counts, per_page, on_page, len(words))
        print(f"\nclasses written at most {ceiling} times: {len(mine)} of the wheel")
        for page in base.NAMED:
            print(f"   real {page}: rank {real[page][0]} of {len(per_page)}, tail {real[page][1]:.2e}, words {real[page][2]}")
        tally = Counter()
        for _ in range(SETS):
            drawn = []
            for name in mine:
                near = [other for other, times in counts.items() if other not in wheel and other not in drawn and abs(times - counts[name]) <= max(1, NEAR * counts[name])]
                drawn.append(rng.choice(near))
            found = ranked(drawn, counts, per_page, on_page, len(words))
            for page in base.NAMED:
                tally[page, "first"] += found[page][0] == 1
                tally[page, "among the first four"] += found[page][0] <= 4
                tally[page, "tail as small as real"] += found[page][1] <= real[page][1]
                tally[page, "rank as high as real"] += found[page][0] <= real[page][0]
        for page in base.NAMED:
            print(f"   {SETS} drawn sets, {page}: " + "; ".join(f"{name} {tally[page, name]}" for name in ("first", "among the first four", "rank as high as real", "tail as small as real")))


def ranked(names: list[str], counts: Counter, per_page: Counter, on_page: dict, size: int) -> dict[str, tuple[int, float, int]]:
    total = sum(counts[name] for name in names)
    seen = Counter()
    for name in names:
        seen.update(on_page[name])
    tails = {page: tail(seen[page], total * per_page[page] / size) for page in per_page}
    order = sorted(per_page, key=lambda page: tails[page])
    return {page: (order.index(page) + 1, tails[page], seen[page]) for page in base.NAMED}


def tail(seen: int, expected: float) -> float:
    if seen == 0:
        return 1.0
    return max(0.0, 1.0 - sum(math.exp(-expected) * expected**k / math.factorial(k) for k in range(seen)))


if __name__ == "__main__":
    main()
