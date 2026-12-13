"""Fit four benched gallows to ring and direction. Refit within-page label permutations."""

import sys
from collections import defaultdict
from itertools import permutations, product

import numpy as np
from bench import pattern
from bench_lines import LABELS, graph
from mirror import fragments
from order_check import Fixed
from phase_order import run
from shared import KEYS, machine

ACTIONS = ((3, 1), (3, -1), (4, 1), (4, -1))


def first_gap(r, s, k, direction, origin, override):
    g, l = s
    old = 0 if k == 3 else g
    last = (l - 52) % 68
    start = old if origin == "pointer" else last
    for distance in range(1, 68):
        p = (start + distance * direction) % 68
        d = (p - last) % 68
        if not override and r.select(d) != k:
            continue
        if r.rings[1][(d - 52) % 68][0] or r.rings[k][(p - old) % 68][0]:
            continue
        a, b = (p, g) if k == 3 else (0, p)
        t = ((b - a) % 68, (p + 52 - a) % 68)
        assert t in r.history
        return d, t
    return None


def build(r, origin, override):
    m = Fixed(r)
    for s in r.history:
        for i, (k, direction) in enumerate(ACTIONS):
            hit = first_gap(r, s, k, direction, origin, override)
            if hit:
                c = "ABCD"[i]
                m.edges[s, c].append((c, hit[1]))
    return m


def prepare(draws):
    rows = list(fragments())
    fold = {p: i % 2 for i, p in enumerate(dict.fromkeys(l.split(".")[0] for l, s in rows))}
    pages = defaultdict(list)
    texts = []
    starts = []
    labels = []
    parity = []
    for l, row in rows:
        x = "".join(pattern.sub(lambda m: "ABCD"[LABELS.index(m[0])], w) for w in row)
        ix = [i for i, c in enumerate(x) if c.isupper()]
        if not ix:
            continue
        page = l.split(".")[0]
        parity.append(fold[page])
        pages[page].extend(range(len(labels), len(labels) + len(ix)))
        starts.append(len(labels))
        labels.extend(ord(x[i]) - 65 for i in ix)
        for combo in product("ABCD", repeat=len(ix)):
            w = list(x)
            for i, c in zip(ix, combo):
                w[i] = c
            texts.append("".join(w))
    rng = np.random.default_rng(571724)
    matrix = np.tile(labels, (draws + 1, 1))
    for ids in pages.values():
        matrix[1:, ids] = rng.permuted(matrix[1:, ids], axis=1)
    sizes = np.diff(starts + [len(labels)])
    offsets = np.cumsum(4**sizes) - 4**sizes
    powers = np.concatenate([4 ** np.arange(n - 1, -1, -1) for n in sizes])
    assert len(starts) == 1576 and len(labels) == 2012
    return texts, matrix, np.array(starts), np.array(parity), offsets, powers


def machines():
    for key in KEYS:
        r = machine(key)
        yield (key, "idle", False), graph(r, ["idle"] * 4)
        for origin in ["pointer", "last"]:
            for override in [False, True]:
                yield (key, origin, override), build(r, origin, override)


def main():
    texts, matrix, starts, fold, offsets, powers = prepare(999)
    results = dict(run(sys.argv[1], [texts], machines()))
    outcomes = np.stack([a[0] for a in results.values()])
    mappings = list(permutations(range(4))) + [(i,) * 4 for i in range(4)]
    counts = np.zeros((len(results), len(matrix), len(mappings), 2), dtype=np.int16)
    for j, mapping in enumerate(mappings):
        idx = offsets + np.add.reduceat(np.array(mapping)[matrix] * powers, starts, axis=1)
        for h in range(2):
            counts[:, :, j, h] = outcomes[:, idx[:, fold == h]].sum(axis=-1)
    scores = []
    for label, table in zip(results, counts):

        def cross(x, mappings=mappings):
            best = x.argmax(axis=1)
            total = sum(x[np.arange(len(x)), best[:, 1 - i], i] for i in range(2))
            return total, [mappings[j] for j in best[0]]

        v, fit = cross(table[:, :24, :])
        u, _ = cross(table[:, 24:, :])
        if label[1] == "idle":
            idle = v[0]
            print(label[0], "idle", idle)
            continue
        scores.append(v - idle)
        print(
            *label,
            "held",
            v[0],
            "single",
            u[0],
            "train winners",
            fit,
            "null mean",
            round(float(v[1:].mean()), 2),
            "at least",
            int(sum(v[1:] >= v[0])),
            flush=True,
        )
    maxgain = np.max(scores, axis=0)
    print("best gain over idle", maxgain[0], "refit draws at least as high", int(sum(maxgain[1:] >= maxgain[0])))


if __name__ == "__main__":
    main()
