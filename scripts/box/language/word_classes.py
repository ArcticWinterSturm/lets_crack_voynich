"""
Word classes by the exchange algorithm: the partition of the words into K classes with the best class bigram
(exchange), with a fallback for rare words (fallback). Taken verbatim from class_search.py (archived) in phase 1b of
the refactor.
"""

from __future__ import annotations

import math
import random
import numpy as np
from collections import Counter
from collections import defaultdict

K = 20
MIN_COUNT = 3
SWEEPS = 8
Line = list[str]


def fallback(word: str) -> str:
    return f"~{word[0]}{word[-1]}"


def exchange(train: list[Line], rng: random.Random) -> tuple[dict[str, str], float]:
    counts = Counter(w for line in train for w in line)
    frequent = [w for w, c in counts.items() if c >= MIN_COUNT]
    rare_classes = sorted({fallback(w) for w, c in counts.items() if c < MIN_COUNT})
    index = {w: i for i, w in enumerate(frequent)}
    total_classes = K + len(rare_classes)
    rare_index = {r: K + i for i, r in enumerate(rare_classes)}
    assign = np.array([rng.randrange(K) for _ in frequent])
    token = lambda w: ("f", index[w]) if w in index else ("r", rare_index[fallback(w)])
    pairs = [(token(a), token(b)) for line in train for a, b in zip(line, line[1:])]

    left_of = defaultdict(Counter)
    right_of = defaultdict(Counter)
    for a, b in pairs:
        if a[0] == "f":
            right_of[a[1]][b] += 1
        if b[0] == "f":
            left_of[b[1]][a] += 1

    cls = lambda t: assign[t[1]] if t[0] == "f" else t[1]
    bigram = np.zeros((total_classes, total_classes))
    for a, b in pairs:
        bigram[cls(a), cls(b)] += 1

    def objective() -> float:
        n = bigram.sum()
        nz = bigram[bigram > 0]
        rows, cols = bigram.sum(1), bigram.sum(0)
        return (np.sum(nz * np.log2(nz)) - np.sum(rows[rows > 0] * np.log2(rows[rows > 0])) - np.sum(cols[cols > 0] * np.log2(cols[cols > 0]))) / n + math.log2(n)

    def move(i: int, target: int) -> None:
        source = assign[i]
        for t, c in right_of[i].items():
            other = cls(t) if t != ("f", i) else None
            if other is None:
                bigram[source, source] -= c
                bigram[target, target] += c
            else:
                bigram[source, other] -= c
                bigram[target, other] += c
        for t, c in left_of[i].items():
            if t == ("f", i):
                continue
            other = cls(t)
            bigram[other, source] -= c
            bigram[other, target] += c
        assign[i] = target

    for _ in range(SWEEPS):
        changed = 0
        for i in rng.sample(range(len(frequent)), len(frequent)):
            start = assign[i]
            best_score = objective()
            for target in range(K):
                previous = assign[i]
                if target == previous:
                    continue
                move(i, target)
                score = objective()
                if score > best_score + 1e-12:
                    best_score = score
                else:
                    move(i, previous)
            changed += assign[i] != start
        if not changed:
            break

    partition = {w: f"c{assign[i]}" for w, i in index.items()}
    return partition, objective()
