"""Paired order controls with fixed endpoints and with all words shuffled."""

import sys
from collections import defaultdict

from context import Reader
from mirror import Mirror, fragments
from phase_order import prepare, run
from split import Split


class Fixed(Reader):
    def __init__(self, r):
        self.start = set(r.history)
        self.edges = defaultdict(list)
        for k, edges in r.edges.items():
            self.edges[k] = [(w, t) for d, w, t in edges]


def machines():
    for runs in [True, False]:
        r = Mirror(runs)
        yield ("fixed", runs, 52), Fixed(r)
        for shift in (52, 15):
            yield ("free", runs, shift), Split(r.rings, (shift, shift))


def main():
    rows = [(l, s) for l, s in fragments() if len("".join(s)) >= 20]
    n = 19
    for label, values in run(sys.argv[1], prepare(rows, n), machines()):
        counts = values.sum(axis=1)
        print(
            label,
            counts[0],
            [
                (min(v), round(float(v.mean()), 1), max(v), int(sum(v >= counts[0])))
                for v in (counts[1 : n + 1], counts[n + 1 :])
            ],
            flush=True,
        )


if __name__ == "__main__":
    main()
