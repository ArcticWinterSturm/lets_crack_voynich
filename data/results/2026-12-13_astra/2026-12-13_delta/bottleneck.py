"""Recheck complete fragments where the free machine lost against the bag of pieces."""

import sys
from collections import Counter, defaultdict
from pathlib import Path

from delta_lines import Difference, Discs, blocks, cut, fragments, layout, run
from generalize import compact

CASES = ["f77v.7", "f81v.14", "f86v6.2", "f104v.27"]


def main():
    rows = dict(fragments())
    groups = defaultdict(list)
    for line in Path(sys.argv[1]).read_text().splitlines():
        if line.startswith("types"):
            continue
        runs, shift, flip, key, *_rest = map(int, line.split())
        groups[runs, shift, flip].append(key)
    counts = Counter()
    for (runs, shift, flip), keys in groups.items():
        r = Difference(layout(Discs.drawn(), cut.UNIT, bool(runs)), shift, flip=flip)
        states = compact(r, keys)
        passed = [run(r, [("".join(rows[l]), 1)], states)[0] for l in CASES]
        extra = run(r, blocks(rows[CASES[-1]]), states)[0]
        for j, key in enumerate(keys):
            pattern = "".join(str((v >> j) & 1) for v in passed + [extra])
            counts[runs, shift, pattern] += 1
            if pattern == "11111":
                print("survivor", runs, shift, flip, key)
    print(sorted(counts.items()))


if __name__ == "__main__":
    main()
