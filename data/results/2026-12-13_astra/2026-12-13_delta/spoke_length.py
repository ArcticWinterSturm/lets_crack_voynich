"""Can the source of the aiin unit fix the written number of i strokes?"""

import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

import numpy as np
from mirror import fragments
from shared import KEYS, machine

SPOKES = ((3, 2), (3, 3), (3, 31), (3, 32), (3, 59), (3, 60), (3, 62), (4, 6), (4, 7))
NO = 1 << len(SPOKES)
PAT = re.compile("a(i{1,3})n")


def normal(w):
    return PAT.sub("aiin", w)


def sites(rows):
    for loc, words in rows:
        x = "".join(words)
        end = 0
        word = {}
        for w in words:
            end += len(w)
            word[end] = w
        for m in PAT.finditer(x):
            i, j = m.span()
            group = word.get(j, "")
            head = group[: -len(m[0])] if group.endswith(m[0]) else None
            yield loc, normal(x[:i]), normal(x[j:]), head, len(m[1])


def boundary(r, reverse, ids):
    # Arbitrary cut on the far side of the observed flank.
    partial = defaultdict(int)
    by = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for (s, _), opts in r.edges.items():
        for d, w, t in opts:
            a, b = (t, s) if reverse else (s, t)
            w = w[::-1] if reverse else w
            for j in range(len(w)):
                partial[w[j:]] |= ids[b]
            by[w[-1]][w][ids[a]] |= ids[b]

    @lru_cache(None)
    def reach(x):
        if not x:
            return sum(ids.values())
        out = partial.get(x, 0)
        for w, arcs in by[x[-1]].items():
            if len(x) > len(w) and x.endswith(w):
                prev = reach(x[: -len(w)])
                if prev:
                    for a, b in arcs.items():
                        if prev & a:
                            out |= b
        return out

    return reach


def trace(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}
    left, right = [boundary(r, rev, ids) for rev in (False, True)]
    pieces = defaultdict(list)
    for (s, _), opts in r.edges.items():
        for d, w, t in opts:
            if "n" not in w:
                continue
            assert w.endswith("aiin") and w.count("n") == 1
            k = r.select(d)
            j = (s[1] - 52 + d - (s[0] if k == 4 else 0)) % 68
            slot = SPOKES.index((k, j))
            pieces[w[:-4]].append((ids[s], ids[t], slot, d))

    @lru_cache(None)
    def choices(a, b):
        after = right(b[::-1])
        slots = residues = moves = 0
        if not after:
            return 0, 0, 0
        for prefix, arcs in pieces.items():
            if prefix.endswith(a):
                before = left("")
            elif a.endswith(prefix):
                before = left(a[: len(a) - len(prefix)])
            else:
                continue
            if not before:
                continue
            for m, n, i, d in arcs:
                if m & before and n & after:
                    slots |= 1 << i
                    residues |= 1 << (d % 17)
                    moves |= 1 << d
        return slots, residues, moves

    return choices


def masks():
    assignments = np.array(list(product(range(1, 4), repeat=len(SPOKES))), dtype=int)
    indices = 1 << np.arange(len(SPOKES))
    encode = np.stack([(assignments == i) @ indices for i in [1, 2, 3]], axis=1)
    return assignments, encode


def score(train, encode):
    # Subset sum over complements counts missed sites for each of the 3^9 assignments.
    miss = np.zeros((3, NO), dtype=int)
    for mask, n in train:
        miss[n - 1, mask] += 1
    for bit in 1 << np.arange(len(SPOKES)):
        x = np.arange(NO)
        hit = x[(x & bit) > 0]
        miss[:, hit] += miss[:, hit ^ bit]
    return len(train) - miss[np.arange(3), encode ^ (NO - 1)].sum(axis=1)


def permute(rows, parity, fold, assignment):
    cells = defaultdict(list)
    for loc, a, b, h, n, opts in rows:
        page = loc.split(".")[0]
        if h is None or parity[page] != fold:
            continue
        cells[page, h].append((opts[0], n - 1))
    rng = np.random.default_rng(41372)
    result = np.zeros(1000, dtype=int)
    sites = 0
    varying = 0
    for v in cells.values():
        if len({n for m, n in v}) < 2:
            continue
        good = np.array([assignment & m != 0 for m, n in v])
        indices = np.tile([n for m, n in v], (1000, 1))
        indices[1:] = rng.permuted(indices[1:], axis=1)
        vals = good[np.arange(len(v)), indices].sum(axis=1)
        sites += len(v)
        varying += int(vals.min() != vals.max())
        result += vals
    print(
        "matched",
        fold,
        sites,
        varying,
        int(result[0]),
        round(float(np.mean(result[1:])), 3),
        int(sum(result[1:] >= result[0])),
    )


def report(rows, trial, examples=False):
    assignments, encode = trial
    for i, what in enumerate(["spoke", "input", "move"]):
        only = defaultdict(Counter)
        sample = {}
        for loc, a, b, h, n, opts in rows:
            m = opts[i]
            if m.bit_count() == 1:
                key = m.bit_length() - 1
                only[key][n] += 1
                sample.setdefault((key, n), (loc, a[-6:] + "a" + "i" * n + "n" + b[:6]))
        print(
            what,
            "single",
            sum(z.total() for z in only.values()),
            "forced errors",
            sum(z.total() - max(z.values()) for z in only.values()),
        )
        if examples:
            if i == 0:
                print("by spoke", [(SPOKES[j], [z[n] for n in (1, 2, 3)]) for j, z in sorted(only.items())])
            if only:
                j = max(only, key=lambda k: only[k].total() - max(only[k].values()))
                print("example", j, [sample[j, n] for n in sorted(only[j])])
    totals = [(opts[0], n) for loc, a, b, h, n, opts in rows]
    fit = score(totals, encode)
    print("joint", len(totals), int(fit.max()), int(sum(fit == fit.max())), assignments[fit.argmax()].tolist())
    pages = list(dict.fromkeys(l.split(".")[0] for l, a, b, h, n, v in rows))
    parity = {p: i % 2 for i, p in enumerate(pages)}
    for fold in [0, 1]:
        train = []
        test = []
        for loc, a, b, h, n, v in rows:
            target = test if parity[loc.split(".")[0]] == fold else train
            target.append((v[0], n))
        fit = score(train, encode)
        opt = int(fit.argmax())
        got = score(test, encode)
        print(
            "fold",
            fold,
            len(test),
            int(got[opt]),
            int(sum(n == 2 for m, n in test)),
            assignments[opt].tolist(),
            flush=True,
        )
        permute(rows, parity, fold, encode[opt])


def main():
    data = list(sites(fragments()))
    trial = masks()
    print("observed", Counter(z[-1] for z in data))
    for k in list(map(int, sys.argv[1:])) or KEYS:
        r = machine(k)
        choices = trace(r)
        for width in [3, 6, 9, 15]:
            rows = [
                (l, a, b, h, n, options) for l, a, b, h, n in data if (options := choices(a[-width:], b[:width]))[0]
            ]
            print(k, width, len(rows), flush=True)
            report(rows, trial, examples=width == 6)


if __name__ == "__main__":
    main()
