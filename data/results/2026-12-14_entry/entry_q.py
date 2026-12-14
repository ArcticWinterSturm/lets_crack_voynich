"""Audit the q contribution under the same cross-fitted starts, without refitting."""

import sys
from pathlib import Path

import numpy as np
from entry_fit import POWERS, SIGNS, M, plan, read


def main():
    directory = Path(sys.argv[1])
    q = SIGNS.index("q")
    for speed in [12, 13]:
        data = read(directory / f"set-{speed}-0")
        counts = np.zeros((2, M, 17), dtype=int)
        for f, p, m, atoms, j, s in data:
            bits = s[m + 1] | (0 if atoms[0] == SIGNS[m] else s[0])
            counts[f, m] += (bits & POWERS) != 0
        gains = np.zeros(M, dtype=int)
        totals = np.zeros(4, dtype=int)
        for fold in [0, 1]:
            common, mapping = plan(counts[1 - fold])
            pick = mapping[q]
            assert common > 16 - (16 - speed)
            gains += counts[fold, np.arange(M), mapping] - counts[fold, :, common]
            pairs = []
            for f, p, m, atoms, j, s in data:
                if f != fold or m != q:
                    continue
                separate = 0 if atoms[0] == "q" else s[0]
                keep = s[m + 1]
                assert not keep >> int(common) & 1
                pairs.append(
                    [1, separate >> int(common) & 1, separate >> int(pick) & 1, (keep | separate) >> int(pick) & 1]
                )
            row = np.sum(pairs, axis=0)
            print(
                "speed",
                speed,
                "test fold",
                fold,
                "shared",
                common,
                "q",
                pick,
                "lines shared strip combined",
                row.tolist(),
            )
            totals += row
        print(
            "speed",
            speed,
            "maximum previous index for an emitted q",
            speed,
            "lines shared strip combined",
            totals.tolist(),
        )
        print(
            "gain all",
            gains.sum(),
            "q",
            gains[q],
            "others",
            gains.sum() - gains[q],
            "q strip difference",
            totals[2] - totals[1],
            "retained only at q pick",
            totals[3] - totals[2],
        )
        assert gains[q] == totals[3] - totals[1]


if __name__ == "__main__":
    main()
