"""Shorten a contradiction while permitting cuts through both ends."""

import sys
from collections import defaultdict
from pathlib import Path

from delta_lines import Difference, Discs, cut, fragments, layout
from generalize import compact
from inner import factor


def main():
    rows = dict(reversed(list(fragments())))
    groups = defaultdict(list)
    for line in Path(sys.argv[1]).read_text().splitlines()[1:]:
        runs, shift, flip, key = map(int, line.split()[:4])
        groups[runs, shift, flip].append(key)
    machines = []
    for (runs, shift, flip), keys in groups.items():
        r = Difference(layout(Discs.drawn(), cut.UNIT, bool(runs)), shift, flip=flip)
        states = compact(r, keys)
        mask = factor(r, states, "oeryche")
        print(runs, shift, flip, mask.bit_count(), len(keys), flush=True)
        machines.append((r, states, mask))
    for l in ["f17r.4", "f39v.12", "f34r.6", "f83r.53"]:
        x = "".join(rows[l])

        def both(z):
            return any(mask and factor(r, s, z) & mask for r, s, mask in machines)

        if both(x):
            continue
        while not both(x[1:]):
            x = x[1:]
        while not both(x[:-1]):
            x = x[:-1]
        print(l, x, sum(factor(r, s, x).bit_count() for r, s, mask in machines), flush=True)


if __name__ == "__main__":
    main()
