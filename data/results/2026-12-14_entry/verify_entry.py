"""Forward enumeration over the first move and every continuation of a clipped prefix."""

import itertools
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from entry_fit import M, plan, read
from orbit_data import Mirror, states


def forward(arcs, x, speed):
    # For each possible initial index, keep literal reachable states and indices.
    mask = 0
    for initial in range(17):
        at = [set() for _ in range(len(x) + 1)]
        at[0] = {(s, initial) for s in range(136)}
        for i, c in enumerate(x):
            if at[-1]:
                break
            for s, j in at[i]:
                for v, d, w in arcs[s, c]:
                    k = (j + d - speed) % 68
                    if k >= 17:
                        continue
                    size = min(len(x) - i, len(w))
                    if x[i : i + size] == w[:size]:
                        at[i + size].add((v, k))
        if at[-1]:
            mask |= 1 << initial
    return mask


def main():
    directory = Path(sys.argv[1])
    arcs = defaultdict(list)
    for (s, _), items in states(Mirror(False).rings, 32).items():
        for v, d, w in items:
            arcs[s, w[0]].append((v, d, w))
    for speed in [12, 13]:
        n = 0
        data = read(directory / f"set-{speed}-0")
        for f, p, m, atoms, j, scores in data[::157]:
            x = "".join(atoms)
            assert forward(arcs, x, speed) == scores[0]
            n += 1
        print("speed", speed, "forward masks", n)
    rng = np.random.default_rng(5768)
    for _ in range(20):
        counts = rng.integers(0, 51, size=(M, 17))
        common, by = plan(counts)
        assert counts[:, common].sum() == max(counts[:, i].sum() for i in range(17))
        best = max(
            sum(max(row[i] for i in triple) for row in counts) for triple in itertools.combinations(range(17), 3)
        )
        assert len(set(by)) <= 3 and counts[np.arange(M), by].sum() == best
    print("independent triple maxima", 20)


if __name__ == "__main__":
    main()
