"""Look for canonical substrings with fixed short flanks and partial outer moves."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache

from mirror import fragments
from shared import KEYS, machine, options, sets
from stable import stable


def borders(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}

    def make(reverse):
        pieces = defaultdict(list)
        for (s, _), opts in r.edges.items():
            for d, w, t in opts:
                a, b = (t, s) if reverse else (s, t)
                pieces[w[::-1] if reverse else w].append((ids[a], ids[b]))

        @lru_cache(None)
        def run(x):
            if not x:
                return sum(ids.values())
            out = 0
            for w, edges in pieces.items():
                if w.endswith(x):
                    for _, b in edges:
                        out |= b
                elif x.endswith(w):
                    mask = run(x[: -len(w)])
                    if mask:
                        for a, b in edges:
                            if a & mask:
                                out |= b
            return out

        return run

    return make(False), make(True)


def main():
    rows = [(l, "".join(s)) for l, s in fragments()]
    tests = [(w, k) for n, w, k in stable(sys.argv[1]) if n >= 10]
    for key in KEYS:
        r = machine(key)
        left, right = borders(r)
        _, paths = sets(r)
        for w, k in tests:
            p = paths(w)
            matches = []
            for l, x in rows:
                i = x.find(w)
                while i != -1:
                    matches.append((l, x[:i], x[i + len(w) :]))
                    i = x.find(w, i + 1)
            for width in [3, 6, 9]:
                keys = Counter()
                valid = 0
                for l, a, b in matches:
                    ks, _ = options(p, left(a[-width:]), right(b[:width][::-1]))
                    if not ks:
                        continue
                    valid += 1
                    keys.update(ks)
                print(
                    key,
                    w,
                    width,
                    len(matches),
                    valid,
                    keys[k],
                    sum(n == valid for n in keys.values()),
                    max(keys.values(), default=0),
                    flush=True,
                )


if __name__ == "__main__":
    main()
