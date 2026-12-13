"""Predict the first character after a group using increasingly long suffixes, on different pages."""

import itertools
from collections import Counter, defaultdict

import numpy as np
from mirror import fragments


def corpus(rows):
    parity = {page: i % 2 for i, page in enumerate(dict.fromkeys(l.split(".")[0] for l, s in rows))}
    return [(loc.split(".")[0], a, b) for loc, s in rows for a, b in itertools.pairwise(s)], parity


def scores(rows, folds):
    got = []
    for test in (0, 1):
        lookup = defaultdict(Counter)
        for page, w, b in rows:
            if folds[page] != test:
                for n in range(5):
                    lookup[n, w[-n:] if n else ""][b[0]] += 1
                lookup[5, w][b[0]] += 1
        for page, w, b in rows:
            if folds[page] == test:
                preds = []
                for n in range(6):
                    a = w if n == 5 else w[-n:] if n else ""
                    c = lookup[n, a]
                    parent = preds[1] if n == 5 else preds[-1] if preds else np.full(26, 1 / 26)
                    v = np.array([c[chr(97 + i)] for i in range(26)])
                    assert v.sum() == sum(c.values())
                    preds.append((v + 20 * parent) / (v.sum() + 20))
                got.append((page, w, b, np.log2(np.array(preds))))
    return got


def report(values):
    units = defaultdict(list)
    for page, w, b, p in values:
        units[page, w[-1]].append((b, p))
    rng = np.random.default_rng(5717)
    total = np.zeros((1000, 6))
    n = 0
    for v in units.values():
        if len(v) < 2:
            continue
        n += len(v)
        seq = np.tile([ord(b[0]) - 97 for b, p in v], (1000, 1))
        seq[1:] = rng.permuted(seq[1:], axis=1)
        p = np.stack([m.T for b, m in v])
        total += p[np.arange(len(v)), seq].sum(axis=1)
    delta = (total - total[:, [1]]) / n
    print(
        n,
        "mean bits",
        np.round(total[0] / n, 5),
        "vs last",
        np.round(delta[0], 5),
        "draws >= observed",
        np.sum(delta[1:] >= delta[0] - 1e-10, axis=0),
        flush=True,
    )


if __name__ == "__main__":
    rows, folds = corpus(list(fragments()))
    for obs in (rows, [(p, w, b) for p, w, b in rows if w != b]):
        print("pairs", len(obs))
        report(scores(obs, folds))
