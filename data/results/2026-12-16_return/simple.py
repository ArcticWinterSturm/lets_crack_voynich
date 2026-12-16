"""Find the fewest ring overrides needed for whole-item writing at inner home 32."""

import argparse
from pathlib import Path
from functools import lru_cache
from policy import WHEEL, TABLE, offerings, actions
from dial import save

ACTIVE = {j for j, p in TABLE}
STEPS = actions(TABLE, False, 31)


@lru_cache(None)
def options(j, p):
    def item(i, r):
        hit = WHEEL.on_spoke(i).get(r)
        return "".join(hit.signs) if hit else ""

    a = item(j, 1)
    both = {r: a + b for r in (3, 4) if (b := item(p, r)).isalpha() and a.isalpha()}
    assert set(both.values()) == set(offerings("whole", j, p)) and both
    return both


def choices(priority, default, by):
    cells = []
    for s in sorted(ACTIVE):
        for k, g in enumerate(STEPS[s]):
            p, j, _ = min(g, key=lambda x: priority.index(str(x[0] // 17 + 1)))
            both = options(j, p)
            r = default if default in both else 7 - default
            var = {"input": (p + 1,), "destination": (j + 1,), "cell": (s + 1, p + 1)}[by] if len(both) == 2 else None
            cells.append((s, k, p, j, var, both[r], both.get(7 - r)))
    return cells


def optimize(cells):
    # At a duplicate, any completion must flip at least one of its
    # still-default variable sites. Explore both branches, adding flips only.
    @lru_cache(None)
    def search(flips):
        mapping = {}
        for s, k, p, j, v, a, b in cells:
            if k == 0:
                mapping[s] = {}
                used = {}
            w = b if v in flips else a
            if w in used:
                todo = {v, used[w]} - flips - {None}
                results = [search(flips | {u}) for u in sorted(todo)]
                return min((x for x in results if x), key=lambda x: (len(x[0]), x[0]), default=None)
            mapping[s][k] = (p, j, w)
            used[w] = v
        return sorted(flips), mapping

    return search(frozenset())


def solve():
    records = []
    for by in ("input", "destination", "cell"):
        feasible = []
        for priority in ("1234", "1243", "1324", "1342"):
            for default in (3, 4):
                cells = choices(priority, default, by)
                counts = [len(set(a for t, k, p, j, v, a, b in cells if t == s)) for s in sorted(ACTIVE)]
                if by == "cell":
                    parts = [optimize(cells[i : i + 17]) for i in range(0, len(cells), 17)]
                    result = ([v for vs, _ in parts for v in vs], {s: r for _, m in parts for s, r in m.items()})
                else:
                    result = optimize(cells)
                sites = "-" if not result else " ".join("/".join(map(str, v)) for v in result[0]) or "none"
                records.append(
                    dict(
                        by=by,
                        priority=priority,
                        prefer=default,
                        ambiguous_rows=sum(c < 17 for c in counts),
                        duplicates=850 - sum(counts),
                        overrides=len(result[0]) if result else "-",
                        sites=sites,
                    )
                )
                if result:
                    feasible.append((len(result[0]), priority, default, sites, result[1]))
        if feasible:
            return min(feasible), records
    raise AssertionError("policy.py found a whole-item solution")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    (n, priority, default, sites, mapping), records = solve()
    save(root / "simple.tsv", records)
    print("Selected", records[-1]["by"], priority, default, n, sites)
