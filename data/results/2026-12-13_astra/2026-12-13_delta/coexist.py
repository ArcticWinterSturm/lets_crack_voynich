"""Simultaneous use of locally unique inputs on connected, mechanically feasible windows."""

import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

from mirror import fragments
from shared import KEYS, machine
from stable import stable


def assigned(path, key):
    out = {}
    for line in Path(path).read_text().splitlines():
        model, w, _f, _n, _p, u, _z, _a, _b, m = line.split()
        if u == "1" and int(model) == key:
            out[w] = tuple(map(int, m.split(",")))
    return out


def checker(r):
    @lru_cache(80000)
    def forward(w, states, k):
        return frozenset(t for s in states for t, z in r.walk(s, w, k))

    def run(words, keys):
        states = frozenset(r.history)
        for w in words:
            states = forward(w, states, keys.get(w))
            if not states:
                return False
        return True

    return run


def main():
    path = sys.argv[1]
    core = {w: k for n, w, k in stable(path) if n >= 10}
    rows = list(fragments())
    for key in KEYS:
        r = machine(key)
        run = checker(r)
        for label, fixed in [("core", core), ("all", assigned(path, key))]:
            counts = Counter()
            misses = []
            for l, s in rows:
                for i, w in enumerate(s):
                    if w not in fixed:
                        continue
                    for j in range(i + 1, min(i + 6, len(s))):
                        if s[j] not in fixed:
                            continue
                        window = s[max(i - 1, 0) : j + 2]
                        if not run(window, {}):
                            continue
                        counts["eligible"] += 1
                        if run(window, fixed):
                            counts["joint"] += 1
                        elif all(run(window, {u: fixed[u]}) for u in set(window) & fixed.keys()):
                            counts["conflict"] += 1
                            misses.append((l, window))
                        else:
                            counts["longer context"] += 1
            print(key, label, counts, misses[:4], flush=True)
        for l, s in rows:
            if l == "f7r.8" and "qokchy" in s:
                k = assigned(path, key)
                print(key, l, s, [(w, k.get(w)) for w in s], run(s, {}), run(s, k), run(s[-2:], k))


if __name__ == "__main__":
    main()
