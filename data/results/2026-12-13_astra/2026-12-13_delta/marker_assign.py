"""Blindly match two different initials to their distant text on the same page."""

import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from marker_report import forecast, groups, unit


def matches(x, labels, blocks):
    guess = forecast(x, labels, blocks)
    result = []
    for fold in ["0", "1"]:
        n = win = loss = 0
        for b in blocks:
            if labels[b[0]][1] != fold:
                continue
            for i, j in combinations(b, 2):
                if labels[i][3] == labels[j][3]:
                    continue
                delta = (x[i] - x[j]) @ (guess[i] - guess[j])
                n += 1
                win += int(delta > 1e-12)
                loss += int(delta < -1e-12)
        result.append((n, win, loss, n - win - loss, round(0.5 + 0.5 * (win - loss) / n, 5)))
    return result


def main():
    directory = Path(sys.argv[1])
    labels = [s.split() for s in (directory / "labels").read_text().splitlines()]
    data = np.stack([np.loadtxt(directory / f"blocks-{i}") for i in range(68)], axis=-1).reshape(
        3, len(labels), 2, 2, 68
    )
    blocks = groups(labels)
    for k, name in enumerate(["manuscript", "marked", "fixed"]):
        for mode, values in [
            ("physical", data[k, :, :, 0]),
            ("reset", data[k, :, :, 1]),
            ("difference", data[k, :, :, 0] - data[k, :, :, 1]),
        ]:
            first, last = unit(values[:, 0]), unit(values[:, 1])
            print(name, mode, "both", matches(unit(first + last), labels, blocks))
            print(name, mode, "later", matches(last, labels, blocks))


if __name__ == "__main__":
    main()
