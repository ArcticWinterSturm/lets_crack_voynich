"""Which blank steps resolve joint conflicts without changing the assigned residues?"""

import sys
from collections import Counter

from coexist import assigned, checker
from mirror import fragments
from shared import KEYS, machine
from silent import probe


def conflicts(rows, fixed, run):
    seen = set()
    for l, s in rows:
        for i, w in enumerate(s):
            if w not in fixed:
                continue
            for j in range(i + 1, min(i + 6, len(s))):
                if s[j] not in fixed:
                    continue
                window = tuple(s[max(0, i - 1) : j + 2])
                if (l, window) in seen:
                    continue
                seen.add((l, window))
                if (
                    run(window, {})
                    and not run(window, fixed)
                    and all(run(window, {u: fixed[u]}) for u in set(window) & fixed.keys())
                ):
                    yield l, window


def main():
    rows = list(fragments())
    for model in KEYS:
        r = machine(model)
        fixed = assigned(sys.argv[1], model)
        run = checker(r)
        test = probe(r)
        total = Counter()
        c = Counter()
        forced = Counter()
        for l, window in conflicts(rows, fixed, run):
            ok, ways = test(window, fixed)
            assert not ok
            ds = set().union(*ways)
            total["all"] += 1
            if ds:
                total["some"] += 1
            c.update(ds)
            if len(ds) == 1:
                forced.update(ds)
        print(model, total, c, forced, flush=True)


if __name__ == "__main__":
    main()
