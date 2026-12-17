"""One physical unit per movement in the shared-turn reader."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_twospokes"))
from writer_test import WHEEL, LETTERS, save, steps
from seam import UNIT, corpus
from safe import match

N = 68
ALL = set(range(N))
HOMES = (18, 31)


def under(i, r):
    hit = WHEEL.on_spoke(i)[r]
    if hit is None:
        return None
    w = hit.signs[hit.under]
    return w if w.isalpha() and w != "v" else None


INVENTORY = tuple(sorted({x for p in ALL for r in (1, 3, 4) if (x := under(p, r))}))


@lru_cache(None)
def options(offset):
    # Reuse the C table at home 19. Changing home simply relabels
    # the starting row. Each destination is an absolute outer place.
    end = steps(18, 0)[0][(offset + 18) % N]
    row = [[] for _ in LETTERS]
    for p, j in enumerate(end):
        for r in (1, 3, 4):
            w = under(j if r == 1 else p, r)
            if w:
                row[p % 17].append((p, j, w))
    return row


def restrict(row, alphabet):
    return [[x for x in cell if x[2] in alphabet] for cell in row]


def closed(rows, candidates, h):
    alive = {(index + h) % N for index in candidates}
    records = []
    while alive:
        found = {s: match(rows[(s - h) % N], alive) for s in alive}
        keep = {s for s in found if found[s]}
        records.append(len(keep))
        if keep == alive:
            return found, records
        alive = keep
    return {}, records


def check(rows, alphabet, alive):
    indexes = {w: k for k, w in enumerate(alphabet)}
    matrix = np.zeros((17, len(alphabet)), dtype=np.int8)
    for k, row in enumerate(rows):
        for _, j, w in row:
            if j in alive and w in indexes:
                matrix[k, indexes[w]] = 1
    return bool((maximum_bipartite_matching(csr_matrix(matrix), perm_type="column") >= 0).all())


def runs(book):
    for line in book.values():
        group = []
        for t in line:
            if not t["space"] or not t["clean"]:
                if group:
                    yield group
                group = []
            if t["clean"]:
                group.append(t)
        if group:
            yield group


def units(group):
    return tuple(w for t in group for w in UNIT.findall(t["word"]))


def unit_counts():
    return Counter(w for g in runs(corpus("zl")) for w in units(g))


def form(w):
    return " ".join(w)


def run(out):
    counts = unit_counts()
    print("inventory", form(INVENTORY))
    print("units", counts.total(), "available", sum(counts[w] for w in INVENTORY))
    table = []
    for j in range(N):
        for r in (1, 3, 4):
            w = under(j, r)
            if w:
                table.append(dict(spoke=j + 1, ring=r, unit=w))
    assert [(r["spoke"], r["ring"]) for r in table if r["unit"] == "q"] == [(53, 1)]
    save(out / "contacts.tsv", table)
    save(out / "counts.tsv", [dict(unit=w, total=n, available=int(w in INVENTORY)) for w, n in counts.most_common()])
    results = []
    for i, alphabet in enumerate([INVENTORY] + list(combinations(INVENTORY, 17))):
        allowed = set(alphabet)
        rows = [restrict(options(d), allowed) for d in range(N)]
        candidates = {d for d, row in enumerate(rows) if match(row, ALL)}
        assert all((d in candidates) == check(options(d), alphabet, ALL) for d in range(N))
        record = dict(
            id=i,
            alphabet=form(alphabet),
            q=int("q" in allowed),
            coverage=sum(counts[w] for w in allowed),
            possible=len(candidates),
            offsets=" ".join(map(str, sorted(candidates))) or "-",
        )
        for h in HOMES:
            mapping, history = closed(rows, candidates, h)
            record[f"closed{h+1}"] = len(mapping)
            record[f"history{h+1}"] = " ".join(map(str, history)) or "-"
            assert all(check(options((s - h) % N), alphabet, set(mapping)) for s in mapping)
        results.append(record)
    save(out / "alphabets.tsv", results)
    print("variable", results[0]["possible"], results[0]["closed19"], results[0]["closed32"])
    for q in (0, 1):
        pool = [r for r in results[1:] if r["q"] == q]
        print(
            "q",
            q,
            "alphabets",
            len(pool),
            "max possible",
            max(r["possible"] for r in pool),
            "universal",
            sum(r["possible"] == 68 for r in pool),
        )
        for h in HOMES:
            key = f"closed{h+1}"
            ok = [r for r in pool if r[key]]
            print(
                h + 1,
                "nonempty",
                len(ok),
                "max closed",
                max(r[key] for r in pool),
                "best coverage",
                max((r["coverage"] for r in ok), default=0),
            )
    print("top 17", max(r["coverage"] for r in results[1:]))
    for r in sorted(
        (r for r in results[1:] if r["q"] and r["possible"] == 68), key=lambda r: (-r["coverage"], r["alphabet"])
    )[:2]:
        print("full", r["id"], r["alphabet"], r["coverage"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
