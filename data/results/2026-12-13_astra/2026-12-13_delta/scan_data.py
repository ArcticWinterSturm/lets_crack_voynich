"""Six aligned datasets for blind recovery of the physical shift."""

import sys
from pathlib import Path

from fixed_data import Mirror, edges, save
from flow_report import split

NAMES = ["free-32", "pairs-free", "shuffle-free", "sim-15", "sim-32", "sim-52"]


def main():
    directory = Path(sys.argv[1])
    target = Path(sys.argv[2])
    samples = [list(split(directory / name)) for name in NAMES]
    assert all([(a, b, len(x)) for a, b, x in rows] == [(a, b, len(x)) for a, b, x in samples[0]] for rows in samples)
    # The first column holds the collection index for the C++ driver.
    data = [(j, i, x) for j, rows in enumerate(samples) for f, i, x in rows]
    rings = Mirror(False).rings
    for shift in range(68):
        save(target / f"shift-{shift}", edges(shift, rings), data)


if __name__ == "__main__":
    main()
