"""Look for a reproducible line setting in separated interior blocks."""

import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


def unit(x):
    v = x - x.mean(axis=1, keepdims=True)
    return v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-12)


def groups(labels):
    out = defaultdict(list)
    for i, (l, f, o, *_) in enumerate(labels):
        out[l.split(".")[0], o].append(i)
    return [idx for idx in out.values() if len(idx) > 1]


def pair_score(x, y, blocks):
    total = 0
    var = 0
    count = 0
    positive = 0
    tested = 0
    for idx in blocks:
        a = x[idx] - x[idx].mean(axis=0)
        b = y[idx] - y[idx].mean(axis=0)
        cross = a @ b.T
        value = np.trace(cross)
        total += value
        var += (cross**2).sum() / (len(idx) - 1)
        count += len(idx)
        if abs(value) > 1e-10:
            tested += 1
            positive += int(value > 0)
    return (
        count,
        round(float(total / count), 5),
        round(float(total / np.sqrt(var)), 2) if var > 0 else 0,
        positive,
        tested,
    )


def forecast(x, labels, blocks):
    n = Counter()
    sums = defaultdict(lambda: np.zeros(x.shape[1]))
    for idx in blocks:
        z = x[idx] - x[idx].mean(axis=0)
        for i, v in zip(idx, z):
            _, f, _, marker, *_ = labels[i]
            n[f, marker] += 1
            sums[f, marker] += v
    return np.stack([sums[str(1 - int(f)), m] / (10 + n[str(1 - int(f)), m]) for l, f, o, m, *_ in labels])


def report(labels, data, cohort):
    blocks = groups(labels)
    folds = np.array([row[1] for row in labels])
    print(cohort, len(labels), "usable", sum(map(len, blocks)))
    for k, name in enumerate(["manuscript", "marked", "fixed"]):
        for mode, values in [
            ("physical", data[k, :, :, 0]),
            ("reset", data[k, :, :, 1]),
            ("difference", data[k, :, :, 0] - data[k, :, :, 1]),
        ]:
            first, last = unit(values[:, 0]), unit(values[:, 1])
            both = unit(first + last)
            print(name, mode, "between blocks", *pair_score(first, last, blocks))
            predicted = forecast(both, labels, blocks)
            print(
                name,
                mode,
                "from first sign",
                *[pair_score(predicted, both, [b for b in blocks if folds[b[0]] == f]) for f in ("0", "1")],
            )
            if name != "manuscript" and mode == "physical":
                actual = np.array([int(row[-1]) for row in labels]) if name == "marked" else np.full(len(labels), 32)
                print("best shift correct", int((values.sum(axis=1).argmax(axis=1) == actual).sum()))


def main():
    directory = Path(sys.argv[1])
    labels = [s.split() for s in (directory / "labels").read_text().splitlines()]
    data = np.stack([np.loadtxt(directory / f"blocks-{i}") for i in range(68)], axis=-1).reshape(
        3, len(labels), 2, 2, 68
    )
    report(labels, data, "all")
    keep = [i for i, row in enumerate(labels) if row[-2] == "0"]
    report([labels[i] for i in keep], data[:, keep], "disjoint vocabularies")


if __name__ == "__main__":
    main()
