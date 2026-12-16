"""Reconstruct every reported best pair model and check the setting test line by line."""

from __future__ import annotations

import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np
from reader import RINGS, Search, load


def read(root: Path, name: str) -> list:
    with (root / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def replay(rings: np.ndarray, row: dict) -> set:
    a, b = [rings[RINGS.index(int(row["ring_" + k]))] for k in ("a", "b")]
    i, j = [int(row["start_" + k]) - 1 for k in ("a", "b")]
    step = int(row["step_b"])
    mode = row["mode"]
    if mode.startswith("two"):
        options = product(range(int(mode[3:])), repeat=2)
    elif mode == "one_free_copies":
        options = ((x, y) for x, y in product(range(68), repeat=2) if x % 17 == y % 17)
    else:
        options = ((x, x) for x in range(int(mode[3:])))
    return {(a[(i + x) % 68], b[(j + step * y) % 68]) for x, y in options}


def settings(rows: list, rings: np.ndarray) -> dict:
    """One explicit column per window, one row per line. Cross the columns on each fold."""
    deltas = np.array([{"d": -12, "s": -3, "t": -4, "y": 0}[r["sign"]] for r in rows])
    fold = np.array([int(r["fold"]) for r in rows])
    allowed = []
    for field in ("a", "b"):
        letters = np.array([r[field] for r in rows])
        options = {}
        for step in (0, -1, 1):
            index = (np.arange(68)[None, :] + step * deltas[:, None]) % 68
            matrix = np.zeros((len(rows), 3, 68), bool)
            for letter in range(17):
                matrix |= (rings[:, (index + letter) % 68] == letters[None, :, None]).transpose(1, 0, 2)
            options[step] = matrix.reshape(len(rows), 204).astype(float)
        allowed.append(options)
    valid = (np.arange(204)[:, None] // 68) != (np.arange(204)[None, :] // 68)
    held = {i: [] for i in range(3)}
    for da, db in product((0, -1, 1), repeat=2):
        u, v = allowed[0][da], allowed[1][db]
        held[abs(da) + abs(db)].append(np.array([(u[fold == k].T @ v[fold == k])[valid] for k in range(5)]))
    results = {}
    for key, blocks in held.items():
        scores = np.concatenate(blocks, axis=1)
        total = scores.sum(axis=0)
        results[f"best{key}"] = int(total.max())
        train = total - scores
        results[f"held{key}"] = round(sum(test[fit == fit.max()].mean() for test, fit in zip(scores, train)), 6)
    return results


def main(root: Path) -> None:
    data, rings = load(root)
    fits = read(root, "fits.tsv")
    for row in fits:
        pairs = replay(rings, row)
        hits = sum((r["a"], r["b"]) in pairs for r in data if r["sample"] == row["sample"] and r["sign"] == row["sign"])
        assert hits == int(row["best"])
    print("Best settings replayed", len(fits))
    for sample in read(root, "settings.tsv"):
        rows = [r for r in data if r["sample"] == sample["sample"] and r["sign"] != "p"]
        result = settings(rows, rings)
        assert all(float(sample[k]) == v for k, v in result.items())
        print(sample["sample"], "setting scores verified across five folds")
    planted = []
    for i in range(68):
        a, b = rings[0, (8 + i) % 68], rings[1, (46 - i) % 68]
        if "-" not in (a, b):
            planted.append(dict(a=a, b=b, fold=i % 5))
    scores = Search(planted, rings).scores(rings)["one68"]
    # First ordered ring pair with a counterclockwise second disc and relative offset 8 + 46.
    assert scores[6 * 68 + 54].sum() == len(planted) > 0
    print("Counter-rotation writer recovered at its own setting", len(planted), "of", len(planted))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
