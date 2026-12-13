"""Simultaneous arbitrary-substring test over every surviving disc mask."""

import sys
from collections import Counter, defaultdict
from pathlib import Path

from bottleneck import CASES
from delta_lines import Difference, Discs, cut, fragments, layout
from generalize import compact


def factor(r, states, x):
    dp = [defaultdict(int) for _ in range(len(x) + 1)]
    dp[0].update(states)
    yes = 0
    for (s, c), opts in r.edges.items():
        for w, t, d, k in opts:
            m = states.get(s, 0) & r.masks[d, k]
            if x in w:
                yes |= m
            for j in range(1, len(w)):
                if x.startswith(w[j:]):
                    dp[len(w) - j][t] |= m
    for i, c in enumerate(x):
        for s, bits in dp[i].items():
            if not bits:
                continue
            for w, t, d, k in r.edges.get((s, c), ()):
                m = bits & r.masks[d, k]
                if w.startswith(x[i:]):
                    yes |= m
                elif x.startswith(w, i):
                    dp[i + len(w)][t] |= m
    return yes


def main():
    rows = dict(reversed(list(fragments())))
    tests = CASES + ["f34r.6", "f83r.53", "f113v.24", "f17r.4", "f39v.12", "f84v.6"]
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
        passed = [factor(r, states, "".join(rows[l])) for l in tests]
        for j, key in enumerate(keys):
            counts[sum(((x >> j) & 1) << i for i, x in enumerate(passed))] += 1
    print([sum(n for v, n in counts.items() if v & m == m) for m in [(1 << i) - 1 for i in range(len(tests) + 1)]])
    impossible = [m for m in range(1, 1 << len(tests)) if not any(v & m == m for v in counts)]
    for m in sorted(impossible, key=int.bit_count)[:5]:
        print([l for i, l in enumerate(tests) if m >> i & 1])


if __name__ == "__main__":
    main()
