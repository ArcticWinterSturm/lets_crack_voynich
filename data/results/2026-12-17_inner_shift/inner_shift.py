"""Rotate and reflect only the inner ring-4 contact sequence."""

from pathlib import Path
from functools import lru_cache
import sys
import argparse
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_inner_key"
sys.path.insert(0, str(OLD))
from inner_keys import LETTERS, ALL, raw, cuts, read, save, collision, segment


@lru_cache(None)
def contact(p, r):
    return tuple(raw(w) for w in cuts(p, r) if w not in ("k+2", "t+2"))


def options(h, d, sign):
    row = [{} for _ in LETTERS]
    for p in sorted(ALL):
        if (p - h) % 2:
            continue
        for r, i in [(3, p), (4, (sign * p + d) % 68)]:
            for w in contact(i, r):
                row[p % 17].setdefault(w, []).append((p, r, i))
    return row


def inventory(row):
    return [tuple(sorted(cell)) for cell in row]


def capacity(row):
    units = sorted({w for cell in row for w in cell})
    matrix = np.array([[w in cell for w in units] for cell in row], dtype=np.int8)
    return int(np.count_nonzero(maximum_bipartite_matching(csr_matrix(matrix), perm_type="column") >= 0))


def assignments(row):
    codes = inventory(row)
    order = sorted(range(17), key=lambda k: len(codes[k]))
    slots = [""] * 17
    used = set()

    def fill(i):
        if i == 17:
            yield tuple(slots)
            return
        k = order[i]
        for w in codes[k]:
            if w not in used:
                slots[k] = w
                used.add(w)
                yield from fill(i + 1)
                used.remove(w)

    yield from fill(0)


@lru_cache(None)
def unique(pool):
    return collision(pool + ("qo",)) == "-"


def run(out):
    data = []
    keys = []
    for sign in (1, -1):
        for d in range(34):
            for h in (18, 31):
                row = options(h, d, sign)
                assert inventory(row) == inventory(options(h, d + 34, sign))
                maximum = capacity(row)
                candidates = sorted(assignments(row))
                assert (maximum == 17) == bool(candidates)
                surviving = [key for key in candidates if unique(tuple(sorted(key)))]
                if d == 0 and sign == 1:
                    base = read(OLD, "keys.tsv")
                    assert surviving == sorted(
                        tuple(r["units"].split())
                        for r in base
                        if int(r["home"]) == h + 1 and r["single"] == "1" and r["collision"] == "-"
                    )
                common = dict(sign=sign, shift=d, parity="odd" if h == 18 else "even")
                for key in surviving:
                    keys.append(dict(**common, units=" ".join(key)))
                data.append(
                    dict(
                        **common,
                        maximum=maximum,
                        assignments=len(candidates),
                        sets=len({tuple(sorted(x)) for x in candidates}),
                        joined=len(surviving),
                        joined_sets=len({tuple(sorted(x)) for x in surviving}),
                    )
                )
    save(out / "grid.tsv", data)
    if keys:
        save(out / "shift_keys.tsv", keys)
    for sign in (1, -1):
        for parity in ("odd", "even"):
            rows = [r for r in data if r["sign"] == sign and r["parity"] == parity]
            print(
                sign,
                parity,
                "any",
                sum(r["maximum"] == 17 for r in rows),
                "joined",
                sum(bool(r["joined"]) for r in rows),
                "max keys",
                max(r["joined"] for r in rows),
                "total",
                sum(r["joined"] for r in rows),
            )
    print("distinct joined keys", len({r["units"] for r in keys}))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
