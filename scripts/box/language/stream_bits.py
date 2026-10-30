"""
The bits of a stream of units without and with context (stream_bits, Witten-Bell backoff; every fifth unit held
out). Taken verbatim from information_budget.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import math
from collections import Counter


class Backoff:
    """Witten-Bell interpolation down a chain of ever shorter contexts (the last element dropped first), ending
    in an add-one unigram over the training types; an unseen test type counts as the unknown type."""

    def __init__(self, pairs: list[tuple[tuple, str]]):
        self.types = {t for _, t in pairs}
        self.v = len(self.types) + 1
        self.n = len(pairs)
        self.uni: Counter = Counter(t for _, t in pairs)
        self.joint: Counter = Counter()
        self.ctx: Counter = Counter()
        self.distinct: dict = {}
        for key, t in pairs:
            for k in range(len(key), 0, -1):
                sub = key[:k]
                self.joint[sub + (t,)] += 1
                self.ctx[sub] += 1
                self.distinct.setdefault(sub, set()).add(t)

    def prob(self, key: tuple, t) -> float:
        t = t if t in self.types else None
        p = (self.uni[t] + 1) / (self.n + self.v)
        for k in range(1, len(key) + 1):
            sub = key[:k]
            n = self.ctx.get(sub, 0)
            if not n:
                break
            d = len(self.distinct[sub])
            p = (self.joint[sub + (t,)] + d * p) / (n + d)
        return p


def stream_bits(stream: list[str], order: int) -> tuple[float, float]:
    """(unigram bits, bits with `order` units of context) on every fifth unit from the rest, Witten-Bell backoff."""
    train_idx = [i for i in range(order, len(stream)) if i % 5]
    test_idx = [i for i in range(order, len(stream)) if i % 5 == 0]
    model = Backoff([(tuple(reversed(stream[i - order:i])), stream[i]) for i in train_idx])
    b0 = -sum(math.log2(model.prob((), stream[i])) for i in test_idx) / len(test_idx)
    b1 = -sum(math.log2(model.prob(tuple(reversed(stream[i - order:i])), stream[i])) for i in test_idx) / len(test_idx)
    return b0, b1
