"""Fix a spelling's input on all other pages. Choose copies using only one flank."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache

from shared import data, machine, sets


def choose(c):
    return min(c, key=lambda x: (-c[x], x))


def physical_index(paths, ends):
    # Work with exact routes, preserving the link between entry and exit.
    @lru_cache(None)
    def legal(left, right):
        return frozenset(z for s, t, z, k in paths if s & left and t & right)

    def read(a, b):
        return legal(ends(a)[1], ends(b)[0])

    return read


def fold(rows, example):
    total = Counter()
    for w, occ, read in rows:
        masks = Counter()
        copies = Counter()
        held = defaultdict(list)
        for loc, a, b in occ:
            zs = read(a, b)
            if not zs:
                continue
            ks = {tuple(d % 17 for d in z) for z in zs}
            masks.update(ks)
            copies.update(zs)
            held[loc.split(".")[0]].append((loc, a, b, ks, zs))
        n = sum(map(len, held.values()))
        if n < 11:
            continue
        for sample in held.values():
            if n - len(sample) < 10:
                continue
            kc = masks - Counter(k for loc, a, b, ks, zs in sample for k in ks)
            k = choose(kc)
            pc = Counter({z: v for z, v in copies.items() if tuple(d % 17 for d in z) == k})
            pc -= Counter(z for loc, a, b, ks, zs in sample for z in zs)
            order = sorted(pc, key=lambda z: (-pc[z], z))
            for loc, a, b, ks, zs in sample:
                total["eligible"] += 1
                if k not in ks:
                    continue
                total["trained input"] += 1
                if not any(z in zs for z in order):
                    continue
                total["seen route"] += 1
                if len(order) < 2:
                    continue
                total["several routes"] += 1
                scores = []
                for name, legal in [("blind", None), ("left", read(a, "")), ("right", read("", b))]:
                    z = next(z for z in order if legal is None or z in legal)
                    scores.append(z in zs)
                    total[name] += z in zs
                if not scores[0]:
                    total["left gain"] += scores[1]
                    total["right gain"] += scores[2]
                    total["both gain"] += scores[1] and scores[2]
                    example[w] += 1
    return total


def inputs(hits, r, reverse):
    ends, paths = sets(r)
    for w, occ in hits.items():
        if len(occ) < 11:
            continue
        p = paths(w)
        if p:
            read = physical_index(p, ends)
            yield w, ([(loc, b, a) for loc, a, b in occ] if reverse else occ), read


def main():
    hits = data()
    for key in map(int, sys.argv[1:]):
        r = machine(key)
        for reverse in [False, True]:
            ex = Counter()
            print(key, reverse, fold(inputs(hits, r, reverse), ex), ex.most_common(6), flush=True)


if __name__ == "__main__":
    main()
