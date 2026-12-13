"""Check whether it matters which separation selects the suffix on a half turn."""

import sys
from pathlib import Path

import numpy as np


def main():
    directory = Path(sys.argv[1])
    for h in [52, 15]:
        for src in ["real", "switch", "pairs"]:
            data = f"{src}-{h}"
            batches = []
            for fold in [0, 1]:
                ref = np.loadtxt(directory / f"out-{data}-{fold}")
                values = np.hstack(
                    [np.loadtxt(directory / f"null-{data}-{fold}-{seed}")[:, 2:] for seed in range(0, 20, 4)]
                )
                assert np.allclose(values[:, 0], ref[:, 4], rtol=0, atol=1e-7)
                batches.append(values.sum(axis=0))
            totals = -np.sum(batches, axis=0) / 158812
            print(
                h,
                src,
                "actual",
                round(totals[0], 8),
                "others min/mean/max",
                *[round(f(totals[1:]), 8) for f in (np.min, np.mean, np.max)],
                "rank",
                int(1 + (totals < totals[0]).sum()),
                "fold ranks",
                *[int(1 + (x > x[0]).sum()) for x in batches],
            )


if __name__ == "__main__":
    main()
