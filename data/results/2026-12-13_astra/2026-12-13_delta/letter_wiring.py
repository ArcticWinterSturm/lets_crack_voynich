"""Rewire physical state updates while keeping the observed or planted ciphertext unchanged."""

import sys
from pathlib import Path

from flow_data import machine, write
from flow_report import split
from letter_report import score


def main():
    directory = Path(sys.argv[1])
    for src, key in [("graph-3272-0", 3272), ("plant-10", 3528)]:
        if sys.argv[2] == "make":
            r = machine(key)
            samples = list(split(directory / src))
            for seed in range(1, 4):
                with (directory / f"rewired-{seed}-{src}").open("w") as stream:
                    write(stream, r, seed, samples)
        else:
            for case in ["local", "localreset", "change1", "change2", "change3"]:
                y, _, _ = score(directory, case, src, 5)
                z, n, k = score(directory, case, src, 9)
                print(src, case, y, z, *n, *k, sum(a == b for a, b in zip(*k)))


if __name__ == "__main__":
    main()
