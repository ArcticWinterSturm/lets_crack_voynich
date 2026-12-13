"""Remove lexical overlap symmetrically in both the observed and the alternative pairing."""

import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from flow_data import corpus
from marker_report import groups, unit


def eligible(words):
    middle = words[2:-1]
    t = len(middle) // 2
    return set(middle[:t]), set(middle[t + 1 :])


def selected(labels, left, right):
    for idx in groups(labels):
        pairs = []
        clean = []
        for i, j in combinations(idx, 2):
            pairs.append((i, j))
            if not ((left[i] | left[j]) & (right[i] | right[j])):
                clean.append((i, j))
        yield pairs, clean


def compare(x, y, samples):
    out = []
    for clean in [False, True]:
        values = []
        positive = 0
        count = 0
        for rows in samples:
            if not rows[clean]:
                continue
            i, j = np.array(rows[clean]).T
            scores = np.sum((x[i] - x[j]) * (y[i] - y[j]), axis=1) / 2
            values.append(float(scores.sum()))
            count += len(i)
            positive += int(scores.sum() > 0)
        out.append((count, round(sum(values) / count, 6), positive, len(values)))
    return out


def main():
    directory = Path(sys.argv[1])
    labels = [s.split() for s in (directory / "labels").read_text().splitlines()]
    words = {l: eligible(row) for l, first, row in corpus() if first}
    left, right = zip(*(words[z[0]] for z in labels))
    samples = list(selected(labels, left, right))
    data = np.stack([np.loadtxt(directory / f"blocks-{i}") for i in range(68)], axis=-1).reshape(
        3, len(labels), 2, 2, 68
    )
    print("number of pairs, mean advantage over swapped, positive strata, strata")
    for k, name in enumerate(["manuscript", "marked", "fixed"]):
        for mode, values in [
            ("physical", data[k, :, :, 0]),
            ("reset", data[k, :, :, 1]),
            ("difference", data[k, :, :, 0] - data[k, :, :, 1]),
        ]:
            first, last = unit(values[:, 0]), unit(values[:, 1])
            print(name, mode, *compare(first, last, samples))


if __name__ == "__main__":
    main()
