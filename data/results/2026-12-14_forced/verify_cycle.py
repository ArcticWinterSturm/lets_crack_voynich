"""Known-answer transition tables and direct tests of start selection."""

import subprocess
import sys
from pathlib import Path

import numpy as np
from cycle_reset import KEY, latin17, penalties
from settings import phases, subset_cost


def write(work, counts, limit, mode):
    n = int(counts.sum()) * (1 if mode else 17)
    matrix = f"{n} {limit}\ntest " + " ".join(map(str, counts.ravel())) + "\n"
    s = subprocess.check_output([work / "cycle", "0", "1", str(mode)], input=matrix, text=True)
    return [l.split() for l in s.splitlines()]


def pair(key, t, a, b, speed):
    # Independently enumerate the four absolute copies in the moving window.
    def spoke(i, c):
        lower = (i * speed) % 68
        return next(p for p in range(key.index(c), 68, 17) if (p - lower) % 68 < 17)

    return (spoke(t + 1, b) - spoke(t, a)) % 68 in (67, 25)


def calibrate(work):
    # Charge all edges except +8 and -1 in a known cyclic alphabet.
    # Any passing key must use precisely this directed graph.
    letters = latin17.LETTERS17
    grid = np.zeros((17, 17, 17), dtype=int)
    for i, a in enumerate(letters):
        for j, b in enumerate(letters):
            if (KEY.index(b) - KEY.index(a)) % 17 not in (8, 16):
                grid[:, i, j] = 100
    keys = {KEY[i:] + KEY[:i] for i in range(17)}
    for mode in [0, 1]:
        for row in write(work, grid, 0, mode):
            assert row[6] in keys and int(row[4]) == (17 if mode else 1)
    print("zero-cost directed graph recovered up to rotation at both speeds")
    # Each step of size 8 has a different number of common outgoing
    # neighbours from a step of size 16. Thus all graph automorphisms
    # preserve the directed +8 cycle, leaving exactly 17 rotations.
    src = letters.index(KEY[0])
    dst = letters.index(KEY[8])
    grid[3, src, dst] = 1
    for limit in [0, 1]:
        for row in write(work, grid, limit, 1):
            speed = int(row[1])
            expected = sum(pair(k, 3, KEY[0], KEY[8], speed) <= limit for k in keys)
            assert int(row[4]) == expected
            print("perturbed graph speed", speed, "cap", limit, "passing phases", expected)
    for row in write(work, grid, 0, 0):
        assert int(row[4]) == 0
    print("perturbation detected at zero phase-averaged cost")


def verify():
    rng = np.random.default_rng(3257)
    for speed in [12, 13]:
        t = np.repeat(np.arange(17), 17**2)
        a = np.tile(np.repeat(np.arange(17), 17), 17)
        b = np.tile(np.arange(17), 17**2)
        cost = penalties(len(t), np.arange(len(t)), t, a, b, speed)
        for i in range(len(t)):
            x = latin17.LETTERS17[a[i]]
            y = latin17.LETTERS17[b[i]]
            assert cost[i, 0] == pair(KEY, int(t[i]), x, y, speed)
        print("absolute-copy comparisons", speed, len(t))
    x = rng.integers(0, 6, size=(129, 17))
    cost = subset_cost(x)
    for i in range(1, 1 << 17):
        assert cost[i] == x[:, phases(i)].min(axis=1).sum()
    print("subset comparisons", (1 << 17) - 1)


if __name__ == "__main__":
    calibrate(Path(sys.argv[1]))
    verify()
