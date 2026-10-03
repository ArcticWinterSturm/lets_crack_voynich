"""
Shared measures of how unevenly words and word parts are spread through a text.
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter

MINIMUM = 4


def block_counts(words: list, size: int, low: int, high: int, top: int = 100) -> list[list[int]]:
    """
    Counts of every type in the frequency band, one row per type, one column per block.
    """
    types = [w for w, _ in Counter(words).most_common(top)][low:high]
    blocks = [Counter(words[i : i + size]) for i in range(0, len(words) - size + 1, size)]
    return [[block[t] for block in blocks] for t in types]


def adjacent(words: list, size: int, low: int, high: int) -> float:
    """
    Mean of (c1 - c2)^2 / (c1 + c2) over neighbouring blocks and types of the band; 1 = coin toss.
    """
    terms = [
        (a - b) ** 2 / (a + b)
        for row in block_counts(words, size, low, high)
        for a, b in zip(row, row[1:])
        if a + b >= MINIMUM
    ]
    return statistics.fmean(terms) if terms else float("nan")


def overall(words: list, size: int, low: int, high: int) -> float:
    rows = [row for row in block_counts(words, size, low, high) if sum(row)]
    return statistics.fmean(statistics.variance(row) / statistics.fmean(row) for row in rows)


def page_information(pages: list[list]) -> float:
    """
    Plug-in mutual information (bits) between the page and the value.
    """
    total = sum(map(len, pages))
    overall_counts = Counter(v for page in pages for v in page)
    information = 0.0
    for page in pages:
        for value, count in Counter(page).items():
            information += count / total * math.log2(count * total / (len(page) * overall_counts[value]))
    return information


def reshuffle(pages: list[list], rng: random.Random) -> list[list]:
    flat = [v for page in pages for v in page]
    rng.shuffle(flat)
    feed = iter(flat)
    return [[next(feed) for _ in page] for page in pages]


def block_information(stream: list, size: int, rng: random.Random, shuffles: int = 10) -> float:
    """
    Bits a block of `size` consecutive items tells about the item, above the same items shuffled.
    """
    blocks = [stream[i : i + size] for i in range(0, len(stream) - size + 1, size)]
    nulls = [page_information(reshuffle(blocks, rng)) for _ in range(shuffles)]
    return page_information(blocks) - statistics.fmean(nulls)
