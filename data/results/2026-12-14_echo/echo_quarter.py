"""One fixed quadrant numbering, with the same input indices in all windows."""

import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from echo_data import A, B, C
from echo_report import paths
from orbit_data import Mirror, states


def machine():
    data = defaultdict(list)
    for (s, _), arcs in states(Mirror(False).rings, 32).items():
        for u, d, w in arcs:
            data[s, w[0]].append((u, d, w))
    return data


def allowed(j, d, rule, initial):
    k = (j + d) % 17
    if not initial and d % 17 == 0 and rule != "free":
        return d == {"force": 34, "still": 0, "quarter": 17}[rule]
    return (d - k + j) % 68 in [0, 17]


def possible(directory, w, n, rule):
    choices = set()
    for seq in paths(directory, 32, w, n):
        for start in range(17):
            j = start
            z = []
            for i, d in enumerate(seq):
                if not allowed(j, d, rule, i == 0):
                    break
                j = (j + d) % 17
                z.append(j)
            else:
                key = tuple(z[: len(z) // n])
                assert key * n == tuple(z[:-1])
                choices.add(key)
    return sorted(choices)


def evaluate(directory, table, rule):
    origin = frozenset((s, j) for s in range(136) for j in range(17))

    @lru_cache(None)
    def run(starts, text, req=None, clip=False):
        reach = [set() for _ in range(len(text) + 1)]
        for s, j in starts:
            reach[0].add((s, j, 0))
        for i, c in enumerate(text):
            for s, j, l in reach[i]:
                for u, d, w in table[s, c]:
                    k = (j + d) % 17
                    if req is not None and (l >= len(req) or req[l] != k):
                        continue
                    if not allowed(j, d, rule, starts is origin and i == 0):
                        continue
                    size = min(len(text) - i, len(w)) if clip else len(w)
                    if text[i : i + size] == w[:size]:
                        reach[i + size].add((u, k, l + 1))
        return frozenset((s, j) for s, j, l in reach[-1] if req is None or len(req) == l)

    aa = possible(directory, A, 3, rule)
    bb = possible(directory, B, 2, rule)
    cc = possible(directory, C, 2, rule)
    print(rule, "isolated A B C", len(aa), len(bb), len(cc), "C keys", cc)
    one = set()
    two = set()
    three = set()
    afterq = 0
    for a in aa:
        first = run(origin, A, a)
        second = run(first, A, a)
        third = run(second, A, a)
        bridge = run(third, "qotey")
        afterq += bool(run(bridge, "q", clip=True))
        from77 = run(run(run(first, "qotedy"), A, a), A, a)
        for c in cc:
            after = run(run(bridge, C, c), C, c)
            if run(after, "otedyq", clip=True):
                one.add((a, c))
            if run(run(from77, C, c), "sNal", clip=True):
                three.add((a, c))
        for b in bb:
            after = run(run(second, B, b), B, b)
            if run(run(after, A, a), "ldy", clip=True):
                two.add((a, b))
    both = {(a, b, c) for a, b in two for k, c in one if a == k}
    allthree = {(a, b, c) for a, b, c in both if (a, c) in three}
    print("distinct A allowing qoteyq after AAA", afterq)
    print("f108 f75 f77 joint12 joint123", len(one), len(two), len(three), len(both), len(allthree))
    print("A in f108", sorted({a for a, c in one}), "A in f75", sorted({a for a, b in two}))
    print("example", sorted(allthree)[:1])
    print(
        "unrestricted strings",
        *[
            len(run(origin, x, clip=True))
            for x in [A * 3 + "qotey" + C * 2 + "otedyq", A * 2 + B * 2 + A + "ldy", A + "qotedy" + A * 2 + C + "sNal"]
        ],
    )


if __name__ == "__main__":
    table = machine()
    for rule in ["force", "still", "quarter", "free"]:
        evaluate(Path(sys.argv[1]), table, rule)
