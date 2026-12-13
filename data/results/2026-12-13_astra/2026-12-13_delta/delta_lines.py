"""Constrain repeated displacements within a context and share a single disc map."""

from itertools import groupby

from differences import ALL, Difference, Discs, cut, defaultdict, layout, merge
from split import fragments

TRAIN = ["chol", "okaiin", "qokedy", "ytaiin", "sheol", "qokeedy", "qokeey", "qokchy"]


def feed(r, dp, x):
    states = [defaultdict(int) for _ in range(len(x) + 1)]
    states[0].update(dp)
    for i, c in enumerate(x):
        for s, mask in states[i].items():
            for w, t, d, k in r.edges.get((s, c), ()):
                if x.startswith(w, i) and (m := mask & r.masks[d, k]):
                    states[i + len(w)][t] |= m
    return states[-1]


def repeat(r, dp, w, n):
    nxt = defaultdict(int)
    for s, mask in dp.items():
        for t, key, m in r.paths(s, w):
            if mask & m:
                nxt[t, key] |= mask & m
    for _ in range(1, n):
        dp, nxt = nxt, defaultdict(int)
        for (s, key), mask in dp.items():
            for t, _, m in r.paths(s, w, key):
                if mask & m:
                    nxt[t, key] |= mask & m
    out = defaultdict(int)
    for (s, key), mask in nxt.items():
        out[s] |= mask
    return out


def train(r):
    mask = ALL
    for w in TRAIN:
        mask &= merge(r.repeat(w, 2 if w in TRAIN[-2:] else 3))
    return mask


def blocks(words):
    seq = []
    for w, g in groupby(words):
        n = len(list(g))
        if n == 1 and seq and seq[-1][1] == 1:
            seq[-1] = (seq[-1][0] + w, 1)
        else:
            seq.append((w, n))
    return seq


def run(r, seq, initial):
    dp = initial
    counts = []
    for x, n in seq:
        dp = feed(r, dp, x) if n == 1 else repeat(r, dp, x, n)
        counts.append(merge(dp).bit_count())
    return merge(dp), counts


def main():
    rows = dict(fragments())
    for runs in [True, False]:
        for shift in (15, 32):
            r = Difference(layout(Discs.drawn(), cut.UNIT, runs), shift)
            mask = train(r)
            print(runs, shift, mask.bit_count(), flush=True)
            for l in ["f108v.40", "f75r.38", "f77r.42", "f86v3.3", "f77r.29", "f79v.19", "f104v.27"]:
                seq = blocks(rows[l])
                full, counts = run(r, seq, dict.fromkeys(r.start, ALL))
                print(l, counts, (full & mask).bit_count(), flush=True)


if __name__ == "__main__":
    main()
