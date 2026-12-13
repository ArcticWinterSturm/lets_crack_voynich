"""Summarise out-of-fold predictions on observed or simulated fragments."""

import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median


def split(path):
    with path.open() as stream:
        _n, m = map(int, next(stream).split())
        for _ in range(m):
            next(stream)
        for line in stream:
            f, i, w = line.split()
            yield int(f), int(i), w


def baseline(samples):
    result = [0.0] * 5
    size = 0
    for fold in [0, 1]:
        training = defaultdict(Counter)
        for _, i, x in samples:
            if i == fold:
                continue
            for j, c in enumerate(x):
                for n in range(5):
                    training[("^" * 4 + x[:j])[4 + j - n :]][c] += 1
        for _, i, x in samples:
            if i != fold:
                continue
            size += len(x)
            for j, c in enumerate(x):
                p = 1 / 27
                for n in range(5):
                    row = training[("^" * 4 + x[:j])[4 + j - n :]]
                    scale = 20 if n else 27
                    p = (row[c] + scale * p) / (row.total() + scale)
                    result[n] -= math.log2(p)
    return [v / size for v in result]


def read(directory, key, seed=0, reset=0, classes=68):
    counts = {}
    logp = {}
    errors = []
    for i in [0, 1]:
        file = directory / f"output-{key}-{seed}-{reset}-{classes}-{i}"
        for row in file.read_text().splitlines():
            x = row.split()
            if x[0] == "step" and x[1] == "25":
                errors.append(float(x[-1]))
            if x[0] == "folio":
                _, f, n, p = x
                assert int(f) not in logp
                counts[int(f)] = int(n)
                logp[int(f)] = float(p)
    assert len(errors) == 2
    return counts, logp, errors


def compare(directory, keys, seeds):
    samples = list(split(directory / "graph-3528-0"))
    counts = Counter()
    for f, _, x in samples:
        counts[f] += len(x)
    n = counts.total()
    print("fragments, folios, symbols", len(samples), len(counts), n)
    print("character orders 0 to 4", *[round(x, 6) for x in baseline(samples)])
    print("table classes reset seed bits per symbol, escape probabilities, folios better than physical")
    for key in keys:
        for classes in ([68, 17] if len(keys) > 1 else [68]):
            _, ref, _ = read(directory, key, classes=classes)
            cases = [(0, 0), (1, 0)]
            random_scores = []
            if key == 3528 and classes == 68:
                cases.extend((0, i) for i in seeds)
            for reset, seed in cases:
                width, logp, noise = read(directory, key, seed, reset, classes)
                assert width == counts
                value = -sum(logp.values()) / n
                wins = sum(logp[f] > ref[f] for f in ref)
                print(key, classes, reset, seed, round(value, 6), *[round(v, 5) for v in noise], wins)
                if seed:
                    random_scores.append(value)
            if random_scores:
                actual = -sum(ref.values()) / n
                print(
                    "better permutations, median and range",
                    sum(v < actual for v in random_scores),
                    *[round(v, 6) for v in [median(random_scores), min(random_scores), max(random_scores)]],
                )


if __name__ == "__main__":
    compare(
        Path(sys.argv[1]),
        [3528] if len(sys.argv) > 2 else [3528, 3272, 35272],
        range(1, 4) if len(sys.argv) > 2 else range(1, 20),
    )
