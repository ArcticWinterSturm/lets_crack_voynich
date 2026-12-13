"""When several physical copies fit a common input, which flank eliminates them?"""

import sys
from collections import Counter, defaultdict
from pathlib import Path

from shared import KEYS, data, machine, sets


def tables(file, key):
    for line in Path(file).read_text().splitlines():
        model, w, _, n, _, u, z, *rest = line.split()
        if int(model) == key and u == "1" and z == "0":
            yield w, int(n), tuple(map(int, rest[-1].split(",")))


def sites(r, hits, w, target):
    ends, paths = r
    p = [(s, t, z) for s, t, z, m in paths(w) if m == target]
    for locus, a, b in hits[w]:
        left, right = ends(a)[1], ends(b)[0]
        all_paths = {z for s, t, z in p if s & left and t & right}
        if not all_paths:
            continue
        left_paths = {z for s, t, z in p if s & left}
        right_paths = {z for s, t, z in p if t & right}
        yield locus, a, b, all_paths, left_paths, right_paths


def best(c, allowed):
    return min(allowed, key=lambda x: (-c[x], x))


def main():
    hits = data()
    for model in KEYS:
        r = sets(machine(model))
        tally = Counter()
        for w, n, target in tables(sys.argv[1], model):
            rows = list(sites(r, hits, w, target))
            assert len(rows) == n
            available = set.union(*(v[3] for v in rows))
            counts = Counter(z for v in rows for z in v[3])
            train = defaultdict(Counter)
            for loc, a, b, c, l, rhs in rows:
                train[loc.split(".")[0]].update(c)
            for loc, a, b, c, l, rhs in rows:
                tally["sites"] += 1
                tally["singleton"] += len(c) == 1
                tally["left unique"] += len(l) == 1
                tally["right unique"] += len(rhs) == 1
                tally["left enough"] += l == c
                tally["right enough"] += rhs == c
                if len(train) < 2:
                    continue
                scores = counts - train[loc.split(".")[0]]
                tally["evaluated"] += 1
                for name, domain in [("blind", available), ("left", l), ("right", rhs)]:
                    tally[name] += best(scores, domain) in c
                if w in ("choty", "qokchy") and model == 3528 and len(c) == 1:
                    print(w, loc, a, b, sorted(c), len(l), len(rhs))
        print(model, tally, flush=True)


if __name__ == "__main__":
    main()
