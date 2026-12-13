"""Held-out negative log likelihood under four double-letter policies."""

import sys
from pathlib import Path

import numpy as np


def main():
    directory = Path(sys.argv[1])
    for h in [15, 32, 52, 8]:
        for name in (
            ["real", "pairs"] if h == 8 else ["free", "switch", "real"] + (["pairs", "shuffle"] if h != 32 else [])
        ):
            table = np.vstack([np.loadtxt(directory / f"out-{name}-{h}-{i}") for i in [0, 1]])
            assert len(table) == 4989
            assert table[:, 1].sum() == 158812
            p = table[:, 2:]
            scores = -p.sum(axis=0) / table[:, 1].sum()
            bypage = np.stack([p[table[:, 0] == f].sum(axis=0) for f in np.unique(table[:, 0])])
            counts = (bypage[:, 1:] > bypage[:, [0]]).sum(axis=0)
            print(
                h,
                name,
                *np.round(scores, 7),
                "folios beating ordinary",
                *counts,
                "switch beats same",
                int((bypage[:, 2] > bypage[:, 3]).sum()),
            )


if __name__ == "__main__":
    main()
