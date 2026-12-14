"""Reconcile the five fixed-neighbour tests with relative motion plans."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

from join_hold import alternatives
from latin_pairs import matcher
from qoty_core import LOCI, PROGRAM, SHAPE, TARGET, arcs, load, normalize, pairs, paths, program, shape, shift


def rotations(data, adj):
    can = matcher((13, 32))

    @lru_cache(None)
    def allowed(a, k, b, l):
        return {d for d in range(17) if can(a, k, b, shift(l, d), True)}

    sums = Counter()
    union = defaultdict(set)
    for f in data:
        full = set(range(17))
        doubles = set(full)
        for a, b in adj:
            if TARGET in (a, b):
                continue
            vals = allowed(a, f[a], b, f[b])
            full &= vals
            if a == b:
                doubles &= vals
                union[a].update(vals)
        sums[tuple(sorted(full)), tuple(sorted(doubles))] += 1
    print("constant rotation for other pairs and doubles", sums)
    for a in sorted(union):
        print("double", a, sorted(union[a]))


def remove_one(options):
    return {k[:i] + k[i + 1 :] for k in options for i in range(len(k))}


def main(path):
    data = load(path)
    known = set(data[0])
    t = arcs()
    ends = {u for u in range(136) if t[u, "q"]}
    before = defaultdict(set)
    after = defaultdict(set)
    for x in known:
        for k in {f[x] for f in data}:
            for p in paths(t, x, k):
                if p[-1][1] in ends:
                    before[x].add(p[-1][1])
                    after[x].add(p[0][0])
    adj = pairs(known | {TARGET})
    print("tables", len(data), "ordered pairs including qoty", len(adj), "sites", sum(map(len, adj.values())))
    rotations(data, adj)
    options = alternatives(13, 1)
    sites = {}
    for (x, y), locs in adj.items():
        if TARGET not in (x, y):
            continue
        anchor = x if y == TARGET else y
        keys = {f[anchor] for f in data}
        choices = set.union(*(options(anchor, k, TARGET)[int(y == TARGET)] for k in keys))
        for loc in locs:
            sites[loc] = choices
            print(loc, x, y, len(choices), sorted(k for k in choices if normalize(k) == SHAPE))
    assert set(sites) == LOCI
    normalized = set.intersection(*({normalize(k) for k in row} for row in sites.values()))
    print(
        "common inputs",
        len(set.intersection(*sites.values())),
        "after one deletion",
        len(set.intersection(*map(remove_one, sites.values()))),
        "normalized",
        sorted(normalized),
    )
    assert normalized == {SHAPE}
    print(
        "columns target, tests, union and intersection counts for relative input, displacement, outer slot with ring, and slot with ring and emission"
    )
    for w in sorted(known | {TARGET}):
        tests = [(1, x) for x, y in adj if y == w and x != w and x in known] + [
            (0, y) for x, y in adj if w == x and y != w and y in known
        ]
        if len(tests) < 2:
            continue
        masks = [defaultdict(int) for _ in range(4)]
        full = (1 << len(tests)) - 1
        for p in paths(t, w):
            start = p[0][0]
            end = p[-1][1]
            if end not in ends:
                continue
            mask = sum(1 << j for j, (left, x) in enumerate(tests) if (start in before[x] if left else end in after[x]))
            if not mask:
                continue
            q = program(p)
            sigs = [shape(p), tuple(d for s, v, d, z in p), q, tuple((v, z) for v, (_, _, _, z) in zip(q, p))]
            for m, s in zip(masks, sigs):
                m[s] |= mask
        hits = [{s for s, b in m.items() if b == full} for m in masks]
        print(w, len(tests), [len(m) for m in masks], list(map(len, hits)))
        if w == TARGET:
            assert hits[0] == normalized and hits[2] == {PROGRAM}
            print("shared", sorted(hits[3]))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
