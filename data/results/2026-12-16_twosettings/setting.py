"""Fit opening-sign shifts with two independent inputs, holding out entire folios."""

from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import product
from pathlib import Path

import numpy as np
from box import sources
from inputs import save
from reader import ORDER, RINGS, load

SIGNS = ("d", "s", "t", "y")
ROW = [p.text for p in sources.wheel.row()[:17]]
MOVES = np.array([ROW.index(k) - ROW.index("y") for k in SIGNS])
DIRECTIONS = list(product((0, -1, 1), repeat=2))


def group(row: dict) -> tuple:
    base = row["first"][1:]
    ending = [u for slot in sources.CANON.units(base) for u in slot[0]][-1]
    return row["locus"].split(".")[0], ending


class Settings:
    def __init__(self, rows: list, rings: np.ndarray) -> None:
        self.rows = rows
        self.n = len(rows)
        self.rings = rings
        self.signs = np.array([SIGNS.index(r["sign"]) for r in rows])
        self.fold = np.array([int(r["fold"]) for r in rows])
        units = sorted((set(rings.flat) | {r[k] for r in rows for k in ("a", "b")}) - {"-"})
        self.units = units
        self.a, self.b = [np.array([units.index(r[k]) for r in rows]) for k in ("a", "b")]
        windows = rings[:, (np.arange(68)[:, None] + np.arange(17)) % 68]
        self.windows = windows
        allowed = np.stack([(windows == u).any(2) for u in units], axis=2).astype(float)
        self.left, self.right = allowed[np.array(ORDER).T]
        blocks = defaultdict(list)
        for i, r in enumerate(rows):
            blocks[group(r)].append(i)
        self.groups = [idx for idx in blocks.values() if len(set(self.signs[idx])) > 1]

    def fit(self, labels: np.ndarray, a: np.ndarray, b: np.ndarray) -> list:
        n = len(self.units)
        counts = np.zeros((5, 4, n, n))
        np.add.at(counts, (self.fold, labels, a, b), 1)
        # One grid per fold, sign and ordered pair of rings, before shifting to the y setting.
        grid = ((self.left @ counts[:, :, None]) @ self.right.transpose(0, 2, 1)).astype(np.int16)
        winners = np.full((3, 5), -1)
        hits = np.zeros((3, 5))
        ties = np.zeros((3, 5), dtype=int)
        best = np.full(3, -1)
        for da, db in DIRECTIONS:
            num = abs(da) + abs(db)
            held = grid[:, 3].copy()
            for s, move in enumerate(MOVES[:3]):
                held += np.roll(grid[:, s], (-da * move, -db * move), axis=(2, 3))
            held = held.reshape(5, -1)
            total = held.sum(0, dtype=np.int16)
            best[num] = max(best[num], total.max())
            train = total - held
            top = train.max(axis=1)
            better = top > winners[num]
            hits[num, better] = ties[num, better] = 0
            winners[num, better] = top[better]
            keep = train == winners[num, :, None]
            hits[num] += (keep * held).sum(1)
            ties[num] += keep.sum(1)
        assert np.all(ties > 0)
        return [dict(moving=i, best=int(best[i]), held=float((hits[i] / ties[i]).sum())) for i in range(3)]

    def shuffled(self, rng: np.random.Generator) -> np.ndarray:
        labels = self.signs.copy()
        for idx in self.groups:
            labels[idx] = rng.permutation(labels[idx])
        return labels

    def plant(self, rng: np.random.Generator) -> dict:
        chosen = ORDER[rng.integers(6)]
        emitted = []
        params = {}
        for k, r in zip(("a", "b"), chosen):
            start = int(rng.integers(68))
            direction = int(rng.choice([-1, 1]))
            params.update({k + "_ring": RINGS[r], k + "_place": start + 1, k + "_direction": direction})
            w = self.windows[r, (start + direction * MOVES[self.signs]) % 68]
            emitted.append(np.array([self.units.index(rng.choice(row[row != "-"])) for row in w]))
        fit = self.fit(self.signs, *emitted)
        assert fit[2]["best"] == self.n
        return dict(**params, **result(fit))


def result(fit: list) -> dict:
    scores = [row["held"] for row in fit]
    return dict(
        **{f"best{i}": r["best"] for i, r in enumerate(fit)},
        **{f"held{i}": round(v, 6) for i, v in enumerate(scores)},
        gain=round(scores[2] - scores[1], 6),
    )


def main(root: Path, trials: int) -> None:
    data, rings = load(root)
    scores, controls, writers = [], [], []
    for name in ("zl", "it", "both"):
        rng = np.random.default_rng(552)
        sample = Settings([r for r in data if r["sample"] == name and r["sign"] in SIGNS], rings)
        row = result(sample.fit(sample.signs, sample.a, sample.b))
        null = [
            dict(sample=name, trial=i, **result(sample.fit(sample.shuffled(rng), sample.a, sample.b)))
            for i in range(trials)
        ]
        controls.extend(null)
        gains = np.array([c["gain"] for c in null])
        scores.append(
            dict(
                sample=name,
                n=sample.n,
                movable=sum(map(len, sample.groups)),
                **row,
                mean=round(gains.mean(), 6),
                sd=round(gains.std(), 6),
                ge=int(sum(gains >= row["gain"])),
                trials=trials,
            )
        )
        print(scores[-1], flush=True)
        if name == "zl":
            writers = [dict(trial=i, **sample.plant(rng)) for i in range(16)]
            print("Writer gains", [w["gain"] for w in writers], flush=True)
    save(root / "settings.tsv", scores)
    save(root / "shuffles.tsv", controls)
    save(root / "writers.tsv", writers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--trials", type=int, default=199)
    args = parser.parse_args()
    main(args.out, args.trials)
