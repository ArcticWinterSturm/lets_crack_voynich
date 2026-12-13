"""Perturb only minim counts at the end of one emitted piece or within it."""

import re
import sys
from collections import defaultdict

from ceiling import Loose
from context import Reader
from mirror import Mirror, fragments
from order_check import Fixed, Split
from phase_order import prepare, run


class Vary(Reader):
    def __init__(self, r):
        self.edges = defaultdict(list)
        self.start = r.start
        for key, edges in r.edges.items():
            for w, t in edges:
                for v in {w, re.sub("ii", "i", w), re.sub("ii", "iii", w)}:
                    self.edges[key].append((v, t))


def machines():
    r = Mirror()
    for name, m in [("fixed", Fixed(r)), ("free", Split(r.rings, (52, 52))), ("loose", Loose(r.rings))]:
        yield name, Vary(m)


if __name__ == "__main__":
    rows = [(l, s) for l, s in fragments() if len("".join(s)) >= 20]
    for label, v in run(sys.argv[1], prepare(rows, 19), machines()):
        c = v.sum(axis=1)
        print(label, c[0], c[1:20].mean(), c[20:].mean(), flush=True)
