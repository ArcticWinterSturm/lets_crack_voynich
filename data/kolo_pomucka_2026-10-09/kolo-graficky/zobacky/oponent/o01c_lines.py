"""
Opponent: the radius of the drawn circles of the wheel by sectors of 15 degrees (peaks of ink along the radius),
to cut the ruling out of the ink measurement and to see how well the centre of the angles fits the circles.
"""

from __future__ import annotations

import numpy
import opp

SECTOR = 15


def main() -> None:
    opp.DARKER = 35
    found: dict[int, list[float]] = {}
    for start in range(0, 360, SECTOR):
        band = opp.strip(start, SECTOR, 480, 1260, per_degree=8)
        rows = opp.ink(band).mean(axis=1)
        radii = 1260 - (numpy.arange(len(rows)) + 0.5)
        peaks = [index for index in range(2, len(rows) - 2) if rows[index] > 0.45 and rows[index] == rows[index - 2 : index + 3].max()]
        merged: list[float] = []
        for index in peaks:
            if merged and abs(radii[index] - merged[-1]) < 6:
                continue
            merged.append(float(radii[index]))
        found[start] = merged
        print(f"{start:>3}: " + " ".join(f"{radius:.0f}" for radius in sorted(merged)))


if __name__ == "__main__":
    main()
