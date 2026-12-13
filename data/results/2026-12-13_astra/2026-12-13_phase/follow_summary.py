"""Counts by maximum length of the continuation."""

import ast
import sys
from pathlib import Path

import numpy as np


def load(file):
    header, *body = Path(file).read_text().splitlines()
    tests = ast.literal_eval(header.split(" ", 2)[2])
    rows = [line.split() for line in body]
    return tests, rows


def main():
    tests, rows = load(sys.argv[1])
    for runs in ("1", "0"):
        group = [r for r in rows if r[0] == runs]
        if not group:
            continue
        X = np.array([list(map(int, r[-1])) for r in group], dtype=bool)
        print("runs", runs, len(X), X.sum(1).max())
        for n in range(1, 6):
            ix = np.array([len(t) <= n for t in tests])
            eligible = X[:, ix].all(1)
            print(n, ix.sum(), eligible.sum(), len({tuple(g[1:3]) for g, ok in zip(group, eligible) if ok}))
        print(
            "best",
            [(g[1:4], [t for t, c in zip(tests, v) if not c]) for g, v in zip(group, X) if v.sum() == X.sum(1).max()][
                :3
            ],
        )
        print("hardest", sorted(zip(X.sum(0).tolist(), tests))[:8])


if __name__ == "__main__":
    main()
