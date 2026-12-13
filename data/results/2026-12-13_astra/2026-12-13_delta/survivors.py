"""Recheck the survivors on complete lines in the loose inventory."""

import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from ceiling import Loose
from context import Reader
from generalize import spec
from mirror import Mirror, fragments
from order_check import Fixed
from phase_order import prepare, run
from split import Split


class Rule(Reader):
    def __init__(self, m, shift, rule):
        self.edges = defaultdict(list)
        self.start = {(0, 0)}
        queue = list(self.start)
        for s in queue:
            for ch in "abcdefghijklmnopqrstuvwxyz":
                for w, t, p, _, k in m.options.get((s, ch), ()):
                    if int(rule[(p - s[1] + shift) % 68]) != k:
                        continue
                    self.edges[s, ch].append((w, t))
                    if t not in self.start:
                        queue.append(t)
                        self.start.add(t)


def machines():
    r = Mirror(False)
    yield "loose", Loose(r.rings)
    yield "mirror", Fixed(Mirror())
    m = Split(r.rings, (15, 15))
    yield "free", m
    for line in Path(sys.argv[2]).read_text().splitlines():
        if not line.startswith("survivor"):
            continue
        runs, shift, flip, key = map(int, line.split()[1:])
        assert (runs, shift) == (0, 15)
        yield (flip, key), Rule(m, shift, spec(key, flip))


def main():
    rows = [(l, s) for l, s in fragments() if len("".join(s)) >= 20]
    masks = []
    for label, v in run(sys.argv[1], prepare(rows, 5), machines()):
        a = v[0]
        if label == "loose":
            loose = a
        elif label == "mirror":
            mirror = a
        elif label == "free":
            free = a
        else:
            masks.append(a)
        c = v.sum(axis=1)
        print(label, c[0], c[1:6].mean(), c[6:].mean(), flush=True)
    valid = np.any(masks, axis=0)
    print(
        "union", valid.sum(), "still impossible", sum(free & ~valid), "mirror also passes", sum(mirror & free & ~valid)
    )
    print(sorted((len("".join(s)), l, ".".join(s)) for (l, s), b in zip(rows, loose & mirror & free & ~valid) if b)[:6])


if __name__ == "__main__":
    main()
