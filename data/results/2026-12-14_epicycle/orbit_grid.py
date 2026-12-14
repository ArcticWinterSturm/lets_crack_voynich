"""Generate preset clocks and separately fitted time-order controls."""

import random
import sys
from pathlib import Path

from orbit_data import clock


def grid(h):
    for a in range(68):
        yield f"U{a}", clock(a)
    for offset in range(-15, 16, 3):
        a = (h + 53 + offset) % 68
        for b in (3, 7, 13, 17, 23, 29):
            for r in (25, 50, 75):
                yield f"E{a}_{b}_{r}", clock(a, b, r / 100)


def write(path, items):
    with path.open("w") as stream:
        for name, steps in items:
            print(name, *steps, file=stream)


def shuffles(items):
    for name, steps in items:
        yield name, steps
        if name.startswith("U"):
            continue
        for i in range(1, 20):
            z = list(steps)
            random.Random(68170 + i).shuffle(z)
            yield name + "-" + str(i), z


def main():
    directory = Path(sys.argv[1])
    material = (directory / "windows").read_text().splitlines()
    for h in (52, 32, 15, 8):
        write(directory / f"clocks{h}", grid(h))
    for label in range(6):
        lines = [s for s in material if int(s.split()[0]) == label]
        with (directory / f"set{label}").open("w") as stream:
            for s in lines:
                print(s, file=stream)
        # Simulations use disjoint sets of 300 intervals per fold.
        if label >= 2:
            (directory / f"set{label}").write_text("\n".join(lines[:300]) + "\n")


if __name__ == "__main__":
    main()
