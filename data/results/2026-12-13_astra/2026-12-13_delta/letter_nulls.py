"""Generate controls for the apparent agreement between the fitted alphabets."""

import random
import sys
from collections import Counter, defaultdict
from itertools import pairwise
from pathlib import Path

import numpy as np
from flow_data import machine, write
from flow_report import split


def deal(x, rng, keep_pairs):
    if not keep_pairs:
        v = list(x)
        rng.shuffle(v)
        return "".join(v)
    # A randomized Euler walk, not a uniform draw over all such walks.
    edges = defaultdict(list)
    for a, b in pairwise(x):
        edges[a].append(b)
    for choices in edges.values():
        rng.shuffle(choices)
    trail = [x[0]]
    out = []
    while trail:
        a = trail[-1]
        if edges[a]:
            trail.append(edges[a].pop())
        else:
            out.append(trail.pop())
    v = "".join(out[::-1])
    assert (x[0], x[-1]) == (v[0], v[-1]) and Counter(pairwise(x)) == Counter(pairwise(v))
    return v


def main():
    directory = Path(sys.argv[1])
    model = np.loadtxt(directory / "latin17")
    joint = model[:17] * model[-1, :, None]
    reverse = joint.T / joint.sum(axis=0)[:, None]
    np.savetxt(directory / "backward", np.vstack([reverse, model[-1]]))
    np.savetxt(directory / "single", np.tile(model[-1], (18, 1)))
    for src, key in [("graph-3272-0", 3272), ("plant-10", 3528)]:
        r = machine(key)
        for label in ["random", "paired"]:
            rng = random.Random(571227)
            samples = []
            changes = 0
            for f, fold, x in split(directory / src):
                v = deal(x, rng, label == "paired")
                changes += sum(a != b for a, b in zip(x, v))
                samples.append((f, fold, v))
            print(src, label, changes)
            with (directory / f"{label}-{src}").open("w") as stream:
                write(stream, r, 0, samples)


if __name__ == "__main__":
    main()
