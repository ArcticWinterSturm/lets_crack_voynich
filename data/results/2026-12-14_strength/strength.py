"""Simulate page tables with fixed margins and score the same cross-folio predictor."""

from collections import defaultdict
from itertools import combinations
from math import comb

import numpy as np
from following import codes, extract, forecast

TRIALS = 20000


def distribution(n, u, v, odds):
    # Of n targets, u have a later t, v are t. Draw their overlap.
    x = np.arange(max(0, v + u - n), min(u, v) + 1)
    weights = np.array([comb(u, int(i)) * comb(n - u, int(v - i)) for i in x], dtype=float) * odds**x
    return x, weights / weights.sum()


def simulate(rows, odds, rng):
    # Keep one representative labelling per table. Hand, fold and predictor
    # are constant inside each page by later-sign cell, so scores agree.
    y = np.zeros((TRIALS, len(rows)), dtype=np.uint8)
    pages = defaultdict(lambda: {"k": [], "t": []})
    for i, r in enumerate(rows):
        pages[r[1]][r[5][6]].append(i)
    for c in pages.values():
        idx = c["k"] + c["t"]
        assert len({(rows[i][2], rows[i][3]) for i in idx}) == 1
        v = sum(rows[i][-1] for i in idx)
        x, probs = distribution(len(idx), len(c["t"]), v, odds)
        overlap = rng.choice(x, size=TRIALS, p=probs)
        for k, count in (("t", overlap), ("k", v - overlap)):
            y[:, c[k]] = np.arange(len(c[k])) < count[:, None]
        assert (y[:, idx].sum(axis=1) == v).all()
        assert (y[:, c["t"]].sum(axis=1) == overlap).all()
    return y


def score(rows, y):
    fold = np.array([r[2] for r in rows])
    hand = codes(r[3] for r in rows)
    feature = codes((r[3], r[5][6]) for r in rows)
    # Sufficient statistics for each hand and context combination.
    counts = defaultdict(list)
    for i, r in enumerate(rows):
        counts[r[2], r[3], r[5][6]].append(i)
    scores = np.zeros((2, len(y)))
    for (f, h, x), idx in list(counts.items()):
        train = counts[1 - f, h, x]
        other = counts[1 - f, h, "t" if x == "k" else "k"]
        p = (1 + y[:, train + other].sum(axis=1)) / (2 + len(train) + len(other))
        q = (8 * p + y[:, train].sum(axis=1)) / (8 + len(train))
        t = y[:, idx].sum(axis=1)
        scores[f] += t * np.log2(q / p) + (len(idx) - t) * np.log2((1 - q) / (1 - p))
    for f in (0, 1):
        assert np.allclose(scores[f, :100], forecast(y[:100], hand, feature, fold != f), rtol=0, atol=1e-8)
    return scores


def validate():
    # Compare table weights with an exhaustive choice of labelled sites.
    for n in range(1, 9):
        for v in range(n + 1):
            for u in range(n + 1):
                matches = [sum(i < u for i in ix) for ix in combinations(range(n), v)]
                for odds in (1.0, 1.664, 2.164):
                    x, p = distribution(n, u, v, odds)
                    w = np.bincount(matches, weights=odds ** np.array(matches))
                    assert np.allclose(p, w[x] / w.sum())
    print("checked labelled allocations through n=8 at odds 1, 1.664 and 2.164")


def main():
    validate()
    all_rows = [r for r in extract() if r[2] < 2 and r[5][6] in ("k", "t")]
    rows = [r for r in all_rows if r[4]]
    for sample in (all_rows, rows):
        a, b = score(sample, np.array([[r[-1] for r in sample]]))[:, 0]
        print(
            "observed",
            len(sample),
            "even odd total per site",
            *(round(z, 6) for z in (a, b, a + b, (a + b) / len(sample))),
        )
    observed = a + b
    observed_tt = sum(r[-1] for r in rows if r[5][6] == "t")
    print("by hand: label, test parity, later k (k t), later t (k t), gain bits")
    for h in sorted({r[3] for r in rows}):
        part = [r for r in rows if r[3] == h]
        for f, gain in enumerate(score(part, np.array([[r[-1] for r in part]]))[:, 0]):
            cells = [sum(r[2] == f and r[5][6] == x and r[-1] == y for r in part) for x in ("k", "t") for y in (0, 1)]
            print(h, f, *cells, round(gain, 6))
    rng = np.random.default_rng(140613)
    ref = score(rows, simulate(rows, 1.0, rng)).sum(axis=0)
    cutoff = np.sort(ref)[int(0.95 * TRIALS) - 1]
    print("trials", TRIALS, "page null 95th percentile", round(cutoff, 6))
    print(
        "odds, mean bits, bits/site, median, above cutoff, both folds positive, both positive and above cutoff, at most observed"
    )
    for odds in (1.0, 1.5, 1.664, 2.0, 2.164, 2.5, 3.0, 4.0):
        y = simulate(rows, odds, rng)
        s = score(rows, y)
        both = (s > 0).all(axis=0)
        t = s.sum(axis=0)
        above = t > cutoff + 1e-8
        print(
            odds,
            round(t.mean(), 4),
            round(t.mean() / len(rows), 6),
            round(np.median(t), 4),
            above.sum(),
            both.sum(),
            (above & both).sum(),
            (t <= observed + 1e-8).sum(),
            flush=True,
        )
        if odds == 1.664:
            # At a fixed total overlap the common odds factor cancels.
            same = y[:, [r[5][6] == "t" for r in rows]].sum(axis=1) == observed_tt
            retained = t[same]
    print(
        "conditional on TT",
        observed_tt,
        "retained",
        len(retained),
        "median",
        round(np.median(retained), 6),
        "at most observed",
        (retained <= observed + 1e-8).sum(),
    )


if __name__ == "__main__":
    main()
