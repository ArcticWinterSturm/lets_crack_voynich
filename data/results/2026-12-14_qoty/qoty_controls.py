"""Reapply one program to observed and crossed windows with both target edges exact."""

import random
import re
from collections import Counter, defaultdict
from functools import lru_cache

from qoty_core import LOCI, PROGRAM, TARGET, arcs, fragments, paths, program, support


def main():
    t = arcs()
    groups = defaultdict(set)
    for p in paths(t, TARGET):
        groups[p[0][0], p[-1][1]].add(program(p))
    plans = sorted(set.union(*groups.values()))
    idx = {q: i for i, q in enumerate(plans)}
    bit = {uv: sum(1 << idx[q] for q in qs) for uv, qs in groups.items()}
    allow = support(t)
    points = defaultdict(list)
    fit = 0
    for loc, line in fragments():
        for m in re.finditer("qo.y", line):
            if loc in LOCI:
                fit += int(m[0] == TARGET)
                continue
            points[m[0]].append((line[: m.start()], line[m.end() :]))
    outside = points[TARGET]
    print("programs", len(plans), "set aside", fit, "remaining", len(outside))

    @lru_cache(None)
    def options(x, y):
        a = allow(x, True)
        b = allow(y, False)
        mask = 0
        for (u, v), m in bit.items():
            if u in a and v in b:
                mask |= m
        return mask

    aim = 1 << idx[PROGRAM]
    rng = random.Random(137)
    for n in [2, 3, 4, 8, 12, None]:
        rows = [[options(x[::-1][:n], y[:n]) for _, y in outside] for x, _ in outside]
        m = len(rows)

        def score(ix, rows=rows):
            mask = (1 << len(plans)) - 1
            z = correct = 0
            for i, j in enumerate(ix):
                a = rows[i][j]
                if a:
                    z += 1
                    correct += int(bool(aim & a))
                    mask &= a
            return z, correct, mask.bit_count()

        print(
            "width",
            n,
            "eligible hits common",
            score(range(m)),
            "crossed eligible hits",
            sum(bool(v) for row in rows for v in row),
            sum(bool(v & aim) for row in rows for v in row),
            flush=True,
        )
        c = Counter()
        for i in range(999):
            z, y, b = score(rng.sample(range(m), m))
            c["all"] += z == y
            c["unique"] += z == y and b == 1
        print("999 permutations", dict(c))
        if n in [3, 8]:
            for w, sites in sorted(points.items()):
                if len(sites) < 5:
                    continue
                scores = [options(x[::-1][:n], y[:n]) for x, y in sites]
                common = (1 << len(plans)) - 1
                for v in scores:
                    if v:
                        common &= v
                print(
                    "insert qoty at",
                    w,
                    len(sites),
                    sum(bool(v) for v in scores),
                    sum(bool(v & aim) for v in scores),
                    common.bit_count(),
                )


if __name__ == "__main__":
    main()
