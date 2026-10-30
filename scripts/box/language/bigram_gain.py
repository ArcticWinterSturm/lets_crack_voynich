"""
Held-out bits per symbol a bigram at a distance gains over the unigram (gain; even lines train, odd lines test).
Taken verbatim from ending_channel.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import math
from collections import Counter
from collections import defaultdict

ALPHA = 0.5


def gain(lines: list[list[str]], gap: int) -> float:
    """
    Held-out bits per symbol gained by a bigram (at distance `gap`) over the unigram; even lines train, odd lines test.
    """
    train = [(line[i], line[i + gap]) for line in lines[::2] for i in range(len(line) - gap)]
    test = [(line[i], line[i + gap]) for line in lines[1::2] for i in range(len(line) - gap)]
    symbols = {s for pair in train + test for s in pair}
    unigram = Counter(b for _, b in train)
    bigram = defaultdict(Counter)
    for a, b in train:
        bigram[a][b] += 1
    total = sum(unigram.values())
    size = len(symbols)
    cost_unigram = cost_bigram = 0.0
    for a, b in test:
        p_unigram = (unigram[b] + ALPHA) / (total + ALPHA * size)
        row = bigram[a]
        p_bigram = (row[b] + ALPHA * size * p_unigram) / (sum(row.values()) + ALPHA * size)
        cost_unigram -= math.log2(p_unigram)
        cost_bigram -= math.log2(p_bigram)
    return (cost_unigram - cost_bigram) / len(test)
