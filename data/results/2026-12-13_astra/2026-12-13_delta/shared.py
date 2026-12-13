"""Common inputs between independently reachable neighbours. Count occurrences, not word pairs."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache

from generalize import spec
from mirror import Mirror, fragments

KEYS = [3272, 3528, 35272]


def machine(key):
    rule = spec(key, 2 if key == 35272 else 10)
    return Mirror(False, lambda d: int(rule[d]))


def data():
    hits = defaultdict(list)
    for l, row in fragments():
        for i, w in enumerate(row):
            hits[w].append((l, row[i - 1] if i else "", row[i + 1] if i + 1 < len(row) else ""))
    return {w: v for w, v in hits.items() if len(v) > 1}


def sets(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}

    def reach(reverse):
        pieces = defaultdict(lambda: defaultdict(int))
        for (s, _), opts in r.edges.items():
            for d, w, t in opts:
                a, b = (t, s) if reverse else (s, t)
                pieces[w[::-1] if reverse else w][ids[a]] |= ids[b]
        by = defaultdict(list)
        for word, mapping in pieces.items():
            by[word[-1]].append((word, tuple(mapping.items())))

        @lru_cache(None)
        def run(x):
            if not x:
                return sum(ids.values())
            out = 0
            for w, edges in by[x[-1]]:
                if not x.endswith(w):
                    continue
                allowed = run(x[: -len(w)])
                if allowed:
                    for a, b in edges:
                        if a & allowed:
                            out |= b
            return out

        return run

    forward = reach(False)
    reverse = reach(True)

    @lru_cache(None)
    def ends(w):
        return reverse(w[::-1]), forward(w)

    def paths(w):
        return [(ids[s], ids[t], z, tuple(d % 17 for d in z)) for s in r.history for t, z in r.walk(s, w)]

    return ends, paths


def options(paths, left, right):
    physical = set()
    keys = set()
    for a, b, z, k in paths:
        if a & left and b & right:
            physical.add(z)
            keys.add(k)
    return keys, physical


def report(key, hits, handle=None):
    r = machine(key)
    ends, paths = sets(r)
    counts = Counter()
    example = []
    for w, occ in sorted(hits.items(), key=lambda x: -len(x[1])):
        p = paths(w)
        freq = len(occ)
        counts["types"] += 1
        counts["tokens"] += freq
        if not p:
            counts["no standalone"] += 1
            counts["no standalone tokens"] += freq
            continue

        @lru_cache(None)
        def local(a, b, p=p):
            return options(p, ends(a)[1], ends(b)[0])

        valid = []
        for l, a, b in occ:
            k, d = local(a, b)
            if k:
                valid.append((l, a, b, k, d))
            elif ends(a)[1] and ends(b)[0]:
                counts["incompatible neighbours"] += 1
            else:
                counts["unreadable neighbour"] += 1
        n = len(valid)
        counts["valid"] += n
        if n < 2:
            counts["fewer than two"] += 1
            continue
        counts["testable"] += 1
        counts["testable tokens"] += n
        pages = {l.split(".")[0] for l, *_ in valid}
        u = set.intersection(*(v[3] for v in valid))
        z = set.intersection(*(v[4] for v in valid))
        best = Counter(x for v in valid for x in v[3])
        phys = Counter(x for v in valid for x in v[4])
        top = max(best.values())
        exact = max(phys.values())
        counts["shared"] += bool(u)
        counts["unique"] += len(u) == 1
        counts["same moves"] += bool(z)
        counts["different copies required"] += bool(u and not z)
        counts["minimum dropped"] += n - top
        counts["minimum physical dropped"] += n - exact
        if len(pages) > 1:
            counts["cross page"] += 1
            counts["cross shared"] += bool(u)
            counts["cross unique"] += len(u) == 1
        if n == freq:
            counts["complete"] += 1
            counts["complete shared"] += bool(u)
        if n >= 10:
            counts["frequent"] += 1
            counts["frequent shared"] += bool(u)
            counts["frequent unique"] += len(u) == 1
        if handle:
            print(
                key,
                w,
                freq,
                n,
                len(pages),
                len(u),
                len(z),
                top,
                exact,
                ",".join(map(str, min(u))) if u else "-",
                file=handle,
            )
        if w in ["sheeal", "qokeedy", "qokeey", "qokedy", "ytaiin", "daiin", "otedy"]:
            print(w, freq, n, len(u), len(z), top, exact, sorted(u)[:2], flush=True)
        if u and not z:
            example.append((n, w, len(u), n - exact))
        local.cache_clear()
    print(key, dict(sorted(counts.items())), flush=True)
    print("requires copy variation", sorted(example, reverse=True)[:12], flush=True)


if __name__ == "__main__":
    hits = data()
    with open(sys.argv[1], "w") as stream:
        for k in map(int, sys.argv[2:]):
            report(k, hits, stream)
