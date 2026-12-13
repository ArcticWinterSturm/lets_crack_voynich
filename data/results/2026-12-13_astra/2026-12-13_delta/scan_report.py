"""Locate the instrument offset before fitting a source alphabet."""

import sys
from pathlib import Path

import numpy as np
from scan_data import NAMES


def curves(directory):
    data = np.vstack([np.loadtxt(directory / f"train-{i}") for i in range(68)])
    return data.reshape(68, 2, 2, 6, 7)


def main():
    directory = Path(sys.argv[1])
    table = curves(directory)
    total = table.sum(axis=2)
    print("sample", table[0, 0, :, 0, 4], total[0, 0, 0, 4])
    for n, name in enumerate(NAMES):
        for e, eps in enumerate([0.1, 0.45]):
            mat = total[:, e, n]
            assert np.all(table[:, e, :, n, 1] == eps)
            for k, label in enumerate(["physical", "reset", "advantage"]):
                v = mat[:, 5 + k] if k < 2 else mat[:, 5] - mat[:, 6]
                v = v / mat[:, 4]
                ix = np.argsort(-v)
                print(
                    name,
                    eps,
                    label,
                    "best",
                    *ix[:4],
                    "value",
                    round(v[ix[0]], 5),
                    "rank of 15,32,52",
                    *[int(1 + (v > v[s]).sum()) for s in [15, 32, 52]],
                )


if __name__ == "__main__":
    main()
