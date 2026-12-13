"""Which physical movements work independently at each eligible site?"""

import sys
from collections import Counter

from shared import KEYS, data, machine, sets
from stable import stable


def main():
    hits = data()
    for key in KEYS:
        r = machine(key)
        ends, paths = sets(r)
        tests = stable(sys.argv[1])
        if key == 3528:
            tests.extend([(23, "choty", (1, 7, 14, 13)), (55, "qokchy", (4, 1, 7))])
        for n, w, k in tests:
            if n < 10:
                continue
            p = [(s, t, z) for s, t, z, m in paths(w) if m == k]
            count = Counter()
            grouped = Counter()
            for l, a, b in hits[w]:
                left = ends(a)[1]
                right = ends(b)[0]
                valid = tuple(sorted({z for s, t, z in p if s & left and t & right}))
                if valid:
                    grouped[valid] += 1
                count.update(valid)
            if w in ("choty", "qokchy"):
                print(w, grouped)
            print(key, w, n, count.most_common(3), flush=True)


if __name__ == "__main__":
    main()
