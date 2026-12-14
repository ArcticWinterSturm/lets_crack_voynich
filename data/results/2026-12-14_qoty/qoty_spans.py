"""Keep one phase for each prescribed interval inside the complete closed span."""

import sys
from functools import lru_cache
from pathlib import Path

from qoty_core import LOCI, PROGRAM, SHAPE, TARGET, arcs, blocks, fragments, load, paths, program, shift


def read(t):
    @lru_cache(None)
    def step(src, w, key):
        dp = [set() for _ in range(len(w) + 1)]
        for s, a in src:
            dp[0].add((s, a, 0))
        for j, c in enumerate(w):
            for s, a, k in dp[j]:
                if key and k == len(key):
                    continue
                for v, d, x in t[s, c]:
                    z = (a + d) % 17
                    if key and z != key[k]:
                        continue
                    if w.startswith(x, j):
                        dp[j + len(x)].add((v, z, k + 1 if key else 0))
        return frozenset((u, a) for u, a, k in dp[-1] if not key or k == len(key))

    origin = frozenset((s, a) for s in range(136) for a in range(17))

    def check(parts, start=None, end=None):
        src = origin if start is None else frozenset([start])
        for w, key in parts:
            src = step(src, w, key)
            if not src:
                return False
        if end is not None:
            return end in src
        return any(t[s, "q"] for s, a in src)

    return check


def main(path):
    fy = load(path)
    known = set(fy[0])
    t = arcs()
    run = read(t)
    routes = list(paths(t, TARGET, SHAPE))
    fixed = [p for p in routes if program(p) == PROGRAM]
    print("normalized paths", len(routes), "selected program", len(fixed))
    for loc, line in fragments():
        words = blocks(line)
        if TARGET not in words:
            continue
        assert words.count(TARGET) == 1
        relevant = sorted(set(words) & known)
        signatures = {tuple((w, f[w]) for w in relevant) for f in fy}
        local = set()
        plans = set()
        pos = words.index(TARGET)
        for f in signatures:
            m = dict(f)
            left = tuple((w, m.get(w)) for w in words[:pos])
            right = tuple((w, m.get(w)) for w in words[pos + 1 :])
            for j in range(17):
                if not run(left + ((TARGET, shift(SHAPE, j)),) + right):
                    continue
                local.add(j)
                for p in fixed:
                    begin = (p[0][0], (j - p[0][2]) % 17)
                    end = (p[-1][1], (j - 1) % 17)
                    if run(left, None, begin) and run(right, end, None):
                        plans.add(j)
        print(
            loc,
            "fitting" if loc in LOCI else "other",
            "free",
            run(tuple((w, None) for w in words)),
            "indices",
            sorted(local),
            "program",
            sorted(plans),
            *words,
            flush=True,
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
