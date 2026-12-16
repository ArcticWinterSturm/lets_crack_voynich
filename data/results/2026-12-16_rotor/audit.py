"""Directly replay the quarter-turn fit without the compact clock score matrices."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from itertools import permutations
from pathlib import Path

from clockfit import read
from markers import ACTIONS


def table(root: Path, name: str) -> list:
    with (root / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def audit(rows: list) -> None:
    # Each quarter has two actions. Breaking ties within sectors gives 630 orders.
    layouts = [p for p in permutations(ACTIONS) if p[0] == ACTIONS[0] and all(p[k] < p[k + 1] for k in (2, 4, 6))]
    assert len(layouts) == 630
    locs = [{op: k // 2 for k, op in enumerate(p)} for p in layouts]
    tests = []
    for loc in locs:
        misses = stays = 0
        for r in rows:
            v = (loc[r["b"]] - loc[r["a"]]) % 4
            misses += v == 2
            stays += v == 0
        tests.append((misses, stays))
    best = min(a for a, _ in tests)
    waits = min(b for _, b in tests)
    print(
        "Adjacent",
        len(rows),
        "minimum same quarter",
        waits,
        "minimum misses",
        best,
        "ties",
        sum(a == best for a, b in tests),
    )


def main(root: Path) -> None:
    audit(table(root, "adjacent.tsv"))
    audit(table(root, "agreed_pairs.tsv"))
    pairs = [p for p in read(root, "pairs.tsv", "zl") if p["a"] != p["b"]]
    combos = Counter((p["a"], p["b"], int(p["words"]) % 4, int(p["fold"])) for p in pairs)
    seen = set()
    candidates = []
    for p in permutations(ACTIONS):
        position = {op: i // 2 for i, op in enumerate(p)}
        signature = tuple((position[k] - position[ACTIONS[0]]) % 4 for k in ACTIONS)
        if signature in seen:
            continue
        seen.add(signature)
        row = [0] * 5
        for (x, y, steps, fold), count in combos.items():
            if (position[x] + steps) % 4 == position[y]:
                row[fold] += count
        candidates.append(row)
    held = []
    for fold in range(5):
        top = max(sum(r) - r[fold] for r in candidates)
        scores = [r[fold] for r in candidates if sum(r) - r[fold] == top]
        held.append(sum(scores) / len(scores))
    observed = read(root, "scores.tsv", "zl")[0]
    assert len(seen) == 630 and abs(float(observed["held"]) - sum(held)) < 1e-6
    print("Different actions, held quarter hits by fold", held, "total", sum(held))
    for sample in ("zl", "it"):
        marker = read(root, "markers.tsv", sample)
        assert not any(m["page"] in ("f57v", "f66r") for m in marker)
    print("Reserved pages absent")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
