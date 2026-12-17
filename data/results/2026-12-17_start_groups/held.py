"""Cross-fitted state votes. Shuffle only within the stated matching strata."""

import argparse
from collections import defaultdict
from pathlib import Path
import numpy as np
from starts import read, save, ROOT

DRAWS = 999


def group(rows, strict):
    cells = defaultdict(list)
    for i, r in enumerate(rows):
        key = (r["page"], r["base"]) if strict else (r["hand"], r["language"], r["base"])
        cells[key].append(i)
    return list(cells.values())


def shuffle(y, cells):
    rng = np.random.default_rng(562)
    labels = np.tile(y, (1 + DRAWS, 1))
    live = 0
    for g in cells:
        if len(set(y[g])) > 1:
            live += len(g)
            labels[1:, g] = y[g][rng.random((DRAWS, len(g))).argsort(axis=1)]
            assert np.all(np.sort(labels[:, g], axis=1) == np.sort(y[g]))
    return labels, live


def features(rows, key):
    return np.array([[(int(r[key]) >> i) & 1 for i in range(68)] for r in rows], dtype=float)


def fit(x, onehot, folds, cells, reset):
    m, k, n = onehot.shape
    if not reset:
        x = x / np.maximum(x.sum(axis=1, keepdims=True), 1)
    votes = np.zeros(m)
    for fold in range(5):
        held = folds == fold
        # The same cross-product results from centring the labels
        # or centring the feature columns within a training stratum.
        train = np.zeros_like(x)
        for g in cells:
            subset = [i for i in g if not held[i]]
            if len(subset) > 1:
                train[subset] = x[subset] - x[subset].mean(axis=0)
        mat = onehot.reshape(m * k, n)
        scores = (mat @ train).reshape(m, k, 68)
        observed = (mat[:, held] @ x[held]).reshape(m, k, 68)
        axis = 2 if reset else 1
        winners = scores >= scores.max(axis=axis, keepdims=True) - 1e-10
        votes += np.sum(observed * winners / winners.sum(axis=axis, keepdims=True), axis=(1, 2))
    return votes / np.count_nonzero(x.sum(axis=1))


def slow(x, y, k, folds, cells, reset):
    # Direct sitewise evaluation for the observed and one shuffled deal.
    if not reset:
        x = x / np.maximum(1, x.sum(axis=1, keepdims=True))
    acc = 0.0
    for f in range(5):
        scores = np.zeros((k, 68))
        for g in cells:
            train = [i for i in g if folds[i] != f]
            if not train:
                continue
            avg = np.bincount(y[train], minlength=k) / len(train)
            for i in train:
                scores[y[i]] += x[i]
                scores -= avg[:, None] * x[i]
        for i in np.flatnonzero(folds == f):
            if reset:
                best = np.flatnonzero(scores[y[i]] >= scores[y[i]].max() - 1e-10)
                acc += x[i, best].mean()
            else:
                for p in np.flatnonzero(x[i]):
                    best = np.flatnonzero(scores[:, p] >= scores[:, p].max() - 1e-10)
                    if y[i] in best:
                        acc += x[i, p] / len(best)
    return acc / np.count_nonzero(x.sum(axis=1))


def test(rows, kind, strict, nwords, summary, detail):
    scope = rows[0]["scope"]
    signs = sorted({r["sign"] for r in rows})
    k = len(signs)
    folds = np.array([int(r["fold"]) for r in rows])
    cells = group(rows, False)
    y = np.array([signs.index(r["sign"]) for r in rows])
    if kind != "observed":
        rng = np.random.default_rng(1562)
        fixed = rng.integers(k, size=68)
        for i, x in enumerate(features(rows, "joined19_3")):
            indices = np.flatnonzero(x)
            if len(indices):
                y[i] = indices[0] % k if kind == "first" else fixed[rng.choice(indices)]
    labels, live = shuffle(y, group(rows, strict))
    onehot = np.ascontiguousarray(np.eye(k)[labels].transpose(0, 2, 1))
    design = dict(scope=scope, kind=kind, strict=int(strict), words=nwords, n=len(rows), movable=live)
    results = {}
    for mode in ("joined", "bound"):
        for home in (19, 32):
            x = features(rows, f"{mode}{home}_{nwords}")
            for reset in (False, True):
                scores = fit(x, onehot, folds, cells, reset)
                if nwords == 3 and not strict and kind == "observed":
                    for i in (0, 1):
                        assert abs(slow(x, labels[i], k, folds, cells, reset) - scores[i]) < 1e-9
                sd = scores.std()
                z = (scores - scores.mean()) / sd if sd > 1e-10 else np.zeros_like(scores)
                desc = mode + str(home) + ("_reset" if reset else "_group")
                results[desc] = z
                card = x.sum(axis=1)
                detail.append(
                    dict(
                        **design,
                        reader=desc,
                        readable=int((card > 0).sum()),
                        median=float(np.median(card[card > 0])),
                        observed=round(scores[0], 7),
                        null=round(scores[1:].mean(), 7),
                        z=round(z[0], 4),
                        p=round(float(np.mean(scores >= scores[0] - 1e-10)), 4),
                    )
                )
    winner = max(results, key=lambda name: results[name][0])
    mx = np.max(list(results.values()), axis=0)
    result = dict(**design, winner=winner, z=round(mx[0], 4), p=round(float(np.mean(mx >= mx[0] - 1e-9)), 4))
    print(*result.values(), flush=True)
    summary.append(result)


def run(out):
    data = read(out, "masks.tsv")
    summary = []
    detail = []
    for scope in ("line", "paragraph"):
        rows = [r for r in data if r["scope"] == scope]
        for kind, strict, nwords in [
            ("observed", False, 3),
            ("observed", True, 3),
            ("observed", False, 1),
            ("observed", False, 2),
            ("first", False, 3),
            ("random", False, 3),
        ]:
            test(rows, kind, strict, nwords, summary, detail)
    save(out / "summary.tsv", summary)
    save(out / "readers.tsv", detail)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
