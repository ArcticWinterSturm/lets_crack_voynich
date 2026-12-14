"""Cross-fitted marker-specific starts against a single shared start."""

import itertools
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from corpus import GLYPHS
from entry_data import SIGNS

TRIPLES = np.array(list(itertools.combinations(range(17), 3)))
M = len(SIGNS)
POWERS = 1 << np.arange(17)


def read(path):
    data = []
    for line in path.read_text().splitlines():
        f, p, m, x, j, _removed, *scores = line.split()
        data.append((int(f), int(p), int(m), GLYPHS.findall(x), int(j), list(map(int, scores))))
    return data


def plan(counts):
    common = counts.sum(axis=0).argmax()
    # For each triple, each marker uses the index with the most training hits.
    trial = counts[:, TRIPLES]
    best = trial.max(axis=2).sum(axis=0).argmax()
    triple = TRIPLES[best]
    return common, triple[counts[:, triple].argmax(axis=1)]


def fit(data, paired, combined, n=99):
    fold = np.array([r[0] for r in data])
    marker = np.array([r[2] for r in data])
    mask = np.array([r[-1] for r in data])
    table = np.tile(mask[:, 0, None], (1, M))
    if combined:
        for i, r in enumerate(data):
            if r[3][0] in SIGNS:
                table[i, SIGNS.index(r[3][0])] = 0
        table |= mask[:, 1:]
    groups = defaultdict(list)
    for i, (f, p, m, atoms, j, _) in enumerate(data):
        groups[f, p, *atoms[:paired]].append(i)
    order = np.array([i for g in groups.values() for i in g])
    sizes = np.array([len(g) for g in groups.values()])
    groupids = np.repeat(np.arange(len(groups)), sizes)
    rows = np.arange(len(data))
    movable = sum(len(g) for g in groups.values() if len(set(marker[g])) > 1)
    rng = np.random.default_rng(5768)
    scores = []
    for run in range(n + 1):
        m = marker.copy()
        if run:
            m[order] = marker[order[np.argsort(groupids + rng.random(len(order)))]]
        index = fold * M + m
        support = (table[rows, m, None] & POWERS) != 0
        counts = np.zeros((2 * M, 17), dtype=int)
        np.add.at(counts, index, support)
        counts = counts.reshape(2, M, 17)
        totals = []
        plans = []
        for i in [0, 1]:
            common, pick = plan(counts[i])
            test = counts[1 - i]
            totals.append([test[:, common].sum(), test[np.arange(M), pick].sum()])
            plans.append((int(common), pick.tolist()))
        common, vary = np.sum(totals, axis=0)
        scores.append(int(vary - common))
        if not run:
            print(
                "shared",
                common,
                "by sign",
                vary,
                "gain",
                vary - common,
                "folds",
                np.array(totals).tolist(),
                "movable",
                movable,
            )
            print("plans", plans)
            if paired == 1 and combined:
                impact = np.zeros(M, dtype=int)
                for i, (base, mapping) in enumerate(plans):
                    test = counts[1 - i]
                    impact += test[np.arange(M), mapping] - test[:, base]
                print("gain by sign", impact.tolist())
    other = sorted(scores[1:])
    print(
        "shuffled min median max",
        other[0],
        other[len(other) // 2],
        other[-1],
        "at least as high",
        sum(v >= scores[0] for v in other),
        "of",
        len(other),
        flush=True,
    )


def main():
    directory = Path(sys.argv[1])
    for speed in [12, 13]:
        for mode in [1, 2, 3, 0]:
            data = read(directory / f"set-{speed}-{mode}")
            for paired, combined in [(1, True), (2, True), (4, True), (1, False)]:
                print("speed", speed, "mode", mode, "match", paired, "combined", combined)
                fit(data, paired, combined)


if __name__ == "__main__":
    main()
