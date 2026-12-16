"""Recount all primary conditional tails from exported pairs using integer combinatorics only."""

import csv
import argparse
from math import comb
from pathlib import Path
from collections import Counter
from collections import defaultdict


def count(rows: list[dict], y: bool) -> tuple[Counter, int]:
    groups = defaultdict(list)
    for r in rows:
        if (r["sign"] == "y") == y:
            groups[r["page"], r["sign"]].append((r["final"] == "y", r["initial"] == "o"))

    law = Counter({0: 1})
    observed = 0
    for cell in groups.values():
        e = sum(a for a, _ in cell)
        o = sum(b for _, b in cell)
        observed += sum(a and b for a, b in cell)
        nxt = Counter()
        for k, weight in law.items():
            for n in range(max(0, e + o - len(cell)), min(e, o) + 1):
                nxt[k + n] += weight * comb(o, n) * comb(len(cell) - o, e - n)

        law = nxt
    return law, observed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    with (root / "conditional.tsv").open() as stream:
        scores = {(r["reading"], r["term"]): r for r in csv.DictReader(stream, delimiter="\t") if r["match"] == "page"}

    for reading in ["zl", "it"]:
        with (root / f"{reading}.tsv").open() as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))

        assert all(r["previous"].rsplit(".", 1)[0] == r["page"] == r["current"].rsplit(".", 1)[0] for r in rows)
        assert all(int(r["previous"].split(".")[1]) + 1 == int(r["current"].split(".")[1]) for r in rows)
        y, a = count(rows, True)
        other, b = count(rows, False)
        joint = Counter({i: n * other[a + b - i] for i, n in y.items()})
        for term, law, k in [("y", y, a), ("other", other, b), ("ratio", joint, a)]:
            lower = sum(v for i, v in law.items() if i <= k)
            upper = sum(v for i, v in law.items() if i >= k)
            p = min(1, 2 * min(lower, upper) / law.total())
            row = scores[reading, term]
            assert int(row["observed"]) == k and abs(float(row["p"]) - p) < 1e-8
            print(reading, term, "observed", k, "exact p", round(p, 8))


if __name__ == "__main__":
    main()
