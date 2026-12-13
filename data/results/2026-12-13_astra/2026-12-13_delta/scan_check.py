"""Recheck the scan on all remaining real, shuffled and pair-preserved fragments."""

import sys
from pathlib import Path

import numpy as np
from scan_data import NAMES


def main():
    directory = Path(sys.argv[1])
    held = np.stack([np.loadtxt(directory / f"check-{i}") for i in range(68)]).reshape(68, 2, 2, 6, 7)
    for e, eps in enumerate([0.10, 0.45]):
        cube = held[:, e, :, :3]
        assert np.all(cube[:, :, :, 1] == eps)
        rates = cube[:, :, :, 5:7].sum(axis=1) / cube[:, :, :, 4, None].sum(axis=1)
        print("escape", eps, "symbols", int(cube[0, :, 0, 4].sum()))
        for j, label in enumerate(NAMES[:3] + ["real minus paired", "real minus shuffle"]):
            v = rates[:, j] if j < 3 else rates[:, 0] - rates[:, j - 2]
            for name, score in [("physical", v[:, 0]), ("reset", v[:, 1]), ("advantage", v[:, 0] - v[:, 1])]:
                order = np.argsort(-score)
                print(
                    label,
                    name,
                    "top",
                    *order[:4],
                    "value",
                    round(score[order[0]], 6),
                    "at 52",
                    round(score[52], 6),
                    "rank",
                    int(1 + (score > score[52]).sum()),
                    "positive",
                    int((score > 0).sum()),
                )


if __name__ == "__main__":
    main()
