"""
The null of the readings: words shuffled within a page among words of the same edges (permuted; the null the voynich
skill prescribes). Taken verbatim from null_readings.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import random
from collections import defaultdict

TALL = {"k", "p", "ckh", "cph"}
Glyphs = tuple[str, ...]


def edges(word: Glyphs) -> tuple[str, str, bool]:
    return word[0], word[-1], any(g in TALL for g in word)


def permuted(glyphs: list[Glyphs], pages: list[int], rng: random.Random) -> list[Glyphs]:
    pools = defaultdict(list)
    for word, page in zip(glyphs, pages):
        pools[page, edges(word)].append(word)
    for pool in pools.values():
        rng.shuffle(pool)
    return [pools[page, edges(word)].pop() for word, page in zip(glyphs, pages)]
