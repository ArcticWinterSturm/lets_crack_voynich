"""List all minimal factors lost on imposing a given copy rule."""

import sys
from collections import Counter
from pathlib import Path

from flow_data import compact
from orientation import corpus
from seam_cases import CASES, lines


def read(path, reading):
    rows = lines(reading)
    for rec in path.read_text().splitlines():
        r, m, i, n, x = rec.split()
        r, m, i, n = map(int, (r, m, i, n))
        loc, t, g = rows[r]
        assert t[i : i + n] == x
        yield m, loc, r, i, x, g[i + 1 : i + n]


def report(work):
    shared = []
    for h, mode in [(8, "unit"), (8, "runs"), (8, "sign"), (8, "zl"), (15, "unit"), (32, "unit"), (52, "unit")]:
        reading = "zl" if mode == "zl" else "remotefox"
        data = list(read(work / f"min-{h}-{mode}", reading))
        for mask in ([1, 2, 4, 8, 7] if mode == "unit" else [4, 7]):
            obs = [(loc, x, g) for m, loc, r, i, x, g in data if m == mask]
            inner = Counter((loc, x) for loc, x, g in obs if "1" not in g)
            print(
                h,
                mode,
                mask,
                len(obs),
                len({x for _, x, _ in obs}),
                sum(inner.values()),
                len({x for _, x in inner}),
                Counter(x for _, x, g in obs if "1" not in g).most_common(6),
            )
            if h == 8 and mask == 7:
                shared.append(inner)
            if h == 8 and mask == 4:
                print("previous", sum(x in CASES for _, x, _ in obs), sum(x in CASES and "1" in g for _, x, g in obs))
    common = shared[0]
    for items in shared[1:]:
        common = common & items
    print("forced +51, internal, common", sum(common.values()), len({x for loc, x in common}))
    for loc, _, parts in corpus():
        for w in parts:
            for z in common:
                if loc == z[0] and z[1] in compact(w):
                    print(loc, z[1], w)


if __name__ == "__main__":
    report(Path(sys.argv[1]))
