"""Inspect tied optima and the individual spokes behind the y examples."""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np
from check import read
from inputs import save
from reader import RINGS, ORDER, load
from setting import MOVES, DIRECTIONS, SIGNS, Settings


def evidence(root: Path, data: list, rings: np.ndarray) -> None:
    fit = next(r for r in read(root, "fits.tsv") if (r["sample"], r["sign"], r["mode"]) == ("zl", "y", "one68"))
    a, b = [rings[RINGS.index(int(fit["ring_" + k]))] for k in ("a", "b")]
    i, j = [int(fit["start_" + k]) - 1 for k in ("a", "b")]
    choices = defaultdict(list)
    for x in range(68):
        u, v = (i + x) % 68, (j + int(fit["step_b"]) * x) % 68
        if "-" not in (a[u], b[v]):
            choices[a[u], b[v]].append(f"{u+1}/{v+1}")
    rows = []
    for row in data:
        if row["sample"] == "zl" and row["sign"] == "y":
            left, right = row["a"], row["b"]
            rows.append(
                dict(
                    locus=row["locus"],
                    first=row["first"],
                    second=row["second"],
                    third=row["third"],
                    a=left,
                    b=right,
                    shared=" ".join(choices[left, right]) or "-",
                    any_a=" ".join(str(x + 1) for x in np.flatnonzero(a == left)) or "-",
                    any_b=" ".join(str(x + 1) for x in np.flatnonzero(b == right)) or "-",
                )
            )
    assert sum(r["shared"] != "-" for r in rows) == int(fit["best"])
    free = next(r for r in read(root, "fits.tsv") if (r["sample"], r["sign"], r["mode"]) == ("zl", "y", "two68"))
    assert sum("-" not in (r["any_a"], r["any_b"]) for r in rows) <= int(free["best"])
    save(root / "paths.tsv", rows)


def turns(root: Path, data: list, rings: np.ndarray) -> None:
    sites = [r for r in data if r["sample"] == "zl" and r["sign"] in SIGNS]
    s = Settings(sites, rings)
    hits = defaultdict(list)
    for da, db in DIRECTIONS:
        per_sign = []
        for k, move in enumerate(MOVES):
            indices = np.flatnonzero(s.signs == k)
            first = s.left[:, :, s.a[indices]]
            second = s.right[:, :, s.b[indices]]
            grid = first @ second.transpose(0, 2, 1)
            per_sign.append(np.roll(grid, (-da * move, -db * move), axis=(1, 2)))
        combined = np.sum(per_sign, axis=0)
        for key, i, j in np.argwhere(combined == combined.max()):
            r1, r2 = [RINGS[r] for r in ORDER[key]]
            n = abs(da) + abs(db)
            pos = (key, i, j)
            hits[n].append(
                dict(
                    moving=n,
                    total=int(combined[pos]),
                    a_ring=r1,
                    b_ring=r2,
                    a_y=i + 1,
                    b_y=j + 1,
                    da=da,
                    db=db,
                    **{sign: int(per_sign[k][pos]) for k, sign in enumerate(SIGNS)},
                )
            )
    models = []
    windows = []
    for n in range(3):
        best = max(r["total"] for r in hits[n])
        for row in hits[n]:
            if row["total"] != best:
                continue
            models.append(dict(model=len(models) + 1, **row))
            for sign, move in zip(SIGNS, MOVES):
                view = {}
                for part in ("a", "b"):
                    ring = RINGS.index(row[part + "_ring"])
                    start = (row[part + "_y"] - 1 + move * row["d" + part]) % 68
                    letters = s.windows[ring, start]
                    view[part + "_place"] = start + 1
                    view[part + "_window"] = " ".join(letters)
                windows.append(dict(model=len(models), sign=sign, **view))
    target = next(r for r in read(root, "settings.tsv") if r["sample"] == "zl")
    assert {r["total"] for r in models} == {int(target[f"best{k}"]) for k in range(3)}
    save(root / "models.tsv", models)
    save(root / "windows.tsv", windows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    data, rings = load(root)
    evidence(root, data, rings)
    turns(root, data, rings)
