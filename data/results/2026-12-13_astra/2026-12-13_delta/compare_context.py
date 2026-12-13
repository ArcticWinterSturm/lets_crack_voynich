"""Resample compatible contexts within page and edge class for the selected 19 types."""

import random
import sys
from collections import Counter, defaultdict
from functools import lru_cache

from mirror import fragments
from shared import KEYS, machine, sets
from stable import stable


def corpus():
    pool = defaultdict(list)
    byword = defaultdict(list)
    for l, row in fragments():
        for i, w in enumerate(row):
            a = row[i - 1] if i else ""
            b = row[i + 1] if i + 1 < len(row) else ""
            stratum = (l.split(".")[0], bool(a), bool(b))
            pool[stratum].append((a, b))
            byword[w].append((stratum, a, b))
    return pool, byword


def index(paths, ends):
    keys = {}
    moves = {}
    left = defaultdict(int)
    right = defaultdict(int)
    for j, (a, b, z, k) in enumerate(paths):
        bit = 1 << j
        left[a] |= bit
        right[b] |= bit
        keys[k] = keys.get(k, 0) | bit
        moves[z] = moves.get(z, 0) | bit

    @lru_cache(None)
    def mask(s, first):
        lookup = left if first else right
        x = 0
        for b, p in lookup.items():
            if b & s:
                x |= p
        return x

    @lru_cache(None)
    def project(x):
        return sum(1 << j for j, k in enumerate(keys) if x & keys[k])

    def find(a, b):
        return project(mask(ends(a)[1], True) & mask(ends(b)[0], False))

    return keys, moves, find


def test(r, corpus_data, w, target):
    pool, byword = corpus_data
    ends, paths = r
    keys, _moves, find = index(paths(w), ends)
    fixed = 1 << list(keys).index(target)
    samples = Counter()
    common = (1 << len(keys)) - 1
    for group, a, b in byword[w]:
        x = find(a, b)
        if x:
            samples[group] += 1
            common &= x
    assert common == fixed
    rng = random.Random(314159)
    trials = 199
    results = [(1 << len(keys)) - 1] * trials
    changeable = 0
    for group, count in samples.items():
        choices = [x for a, b in pool[group] if (x := find(a, b))]
        if any(not x & fixed for x in choices):
            changeable += count
        assert len(choices) >= count
        for i in range(trials):
            for x in rng.sample(choices, count):
                results[i] &= x
    return (
        sum(samples.values()),
        changeable,
        sum(bool(x & fixed) for x in results),
        sum(x == fixed for x in results),
        sum(bool(x) for x in results),
    )


def main():
    c = corpus()
    for key in KEYS:
        r = sets(machine(key))
        for n, w, k in stable(sys.argv[1]):
            if n >= 10:
                print(key, w, *test(r, c, w, k), flush=True)


if __name__ == "__main__":
    main()
