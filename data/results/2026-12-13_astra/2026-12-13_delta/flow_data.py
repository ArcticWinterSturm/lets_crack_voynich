"""Generate the transition graph and fold assignments for the prediction check."""

import argparse
import random
import re
from collections import defaultdict
from pathlib import Path

from orientation import PAT, corpus, machine


def compact(w):
    # N stands for a complete normalized n unit. A lone n remains distinct.
    return PAT.sub("N", w)


def group(s):
    b, l = s
    return (l == 52, (l - b) % 68 == 52)


def wiring(states, seed):
    # Permute the destinations inside each last-ring class. The tied state
    # (both pointers coincide) and the all-zero setting stay fixed.
    perm = dict(zip(states, states))
    if seed:
        groups = defaultdict(list)
        for s in states:
            groups[group(s)].append(s)
        rng = random.Random(seed)
        for items in groups.values():
            other = items[:]
            rng.shuffle(other)
            perm.update(zip(items, other))
    return perm


def graph(r, seed):
    states = sorted(r.history)
    ids = {s: i for i, s in enumerate(states)}
    destinations = wiring(states, seed)
    for (s, _), opts in sorted(r.edges.items()):
        for d, w, t in opts:
            yield ids[s], ids[destinations[t]], d, compact(w)


def rows():
    folios = {}
    for loc, _, z in corpus():
        # Keep recto, verso and their numbered panels together.
        f = 86 if loc.startswith("fRos.") else int(re.match(r"f(\d+)", loc)[1])
        fold = folios.setdefault(f, len(folios) % 2)
        yield f, fold, compact("".join(z))


def write(stream, r, seed, samples):
    edges = list(graph(r, seed))
    print(len(r.history), len(edges), file=stream)
    for row in edges:
        print(*row, file=stream)
    for row in samples:
        print(*row, file=stream)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("key", type=int)
    parser.add_argument("seeds", type=int, nargs="+")
    a = parser.parse_args()
    r = machine(a.key)
    samples = list(rows())
    for seed in a.seeds:
        with (a.directory / f"graph-{a.key}-{seed}").open("w") as stream:
            write(stream, r, seed, samples)


if __name__ == "__main__":
    main()
