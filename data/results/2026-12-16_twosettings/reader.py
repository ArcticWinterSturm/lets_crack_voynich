"""Enumerate independent dial settings with one or two freely chosen letter inputs."""

from __future__ import annotations

import csv
import argparse
from itertools import permutations
from pathlib import Path

import numpy as np
from inputs import save

RINGS = (1, 3, 4)
ORDER = list(permutations(range(3), 2))
MODES = ("one17", "one68", "one_free_copies", "two17", "two68")


def load(root: Path) -> tuple:
    def read(name: str) -> list:
        with (root / name).open(encoding="utf-8") as handle:
            return list(csv.DictReader(handle, delimiter="\t"))

    rows = read("lines.tsv")
    spokes = read("spokes.tsv")
    model = np.array([[s[f"r{r}"] for s in spokes] for r in RINGS])
    return rows, model


def window(bits: np.ndarray, axes: tuple) -> np.ndarray:
    """Union of all reachable pairs over 17 consecutive input positions."""
    extra = np.roll(bits, (-16,) * len(axes), axis=axes)
    for n in (1, 2, 4, 8):
        bits = bits | np.roll(bits, (-n,) * len(axes), axis=axes)
    return bits | extra


def copies(bits: np.ndarray, axes: tuple) -> np.ndarray:
    for n in (17, 34):
        bits = bits | np.roll(bits, (-n,) * len(axes), axis=axes)
    return bits


def supports(grid: np.ndarray) -> dict:
    same = window(grid, (1, 2))
    two = window(window(grid, (1,)), (2,))
    reverse = window(grid[:, :, ::-1], (1, 2))[:, :, ::-1]
    one = np.concatenate([same, reverse])
    # Keep the second movement reversed across quarter boundaries as well.
    together = np.concatenate([copies(same, (1, 2)), copies(reverse[:, :, ::-1], (1, 2))[:, :, ::-1]])
    free = copies(together, (2,))
    # With all 68 places in a shared move, the first offset can be fixed to zero.
    # Free copies reduce the difference of the two offsets modulo seventeen.
    return dict(
        one17=one,
        one68=together[:, :1, :],
        one_free_copies=free[:, :1, :17],
        two17=two,
        two68=np.bitwise_or.reduce(grid, axis=(1, 2))[:, None, None],
    )


class Search:
    """Bit i marks reachable observed pair i. Pack five fold counts into one integer."""

    def __init__(self, rows: list, rings: np.ndarray) -> None:
        self.n = len(rows)
        self.units = sorted(set(rings.flat))
        self.pairs = sorted({(r["a"], r["b"]) for r in rows if r["a"] in self.units and r["b"] in self.units})
        assert all("-" not in p for p in self.pairs)
        counts = np.zeros((len(self.pairs), 5), dtype=np.int64)
        for r in rows:
            pair = (r["a"], r["b"])
            if pair in self.pairs:
                counts[self.pairs.index(pair), int(r["fold"])] += 1
        assert np.all(counts.sum(0) < 256)
        self.shift = 8 * np.arange(5)
        weights = counts @ (1 << self.shift)
        self.blocks = []
        for begin in range(0, len(self.pairs), 64):
            block = self.pairs[begin : begin + 64]
            mask = np.zeros((len(self.units), len(self.units)), dtype=np.uint64)
            for i, (a, b) in enumerate(block):
                mask[self.units.index(a), self.units.index(b)] = 1 << i
            tables = []
            for j in range(begin, begin + len(block), 8):
                w = weights[j : min(begin + len(block), j + 8)]
                tables.append(((np.arange(256)[:, None] >> np.arange(len(w))) & 1) @ w)
            self.blocks.append((mask, tables))

    def scores(self, rings: np.ndarray) -> dict:
        indices = np.searchsorted(self.units, rings)
        first, second = indices[np.array(ORDER).T]
        packed = {}
        for mask, tables in self.blocks:
            grid = mask[first[:, :, None], second[:, None, :]]
            for mode, bits in supports(grid).items():
                buf = packed.setdefault(mode, np.zeros(bits.size, dtype=np.int64))
                for i, table in enumerate(tables):
                    buf += table[(bits.ravel() >> (8 * i)) & 255]
        return {name: ((v[:, None] >> self.shift) & 255) for name, v in packed.items()}

    def fit(self, rings: np.ndarray) -> list:
        result = []
        for name, folds in self.scores(rings).items():
            total = folds.sum(1)
            train = total[:, None] - folds
            ties = train == train.max(0)
            held = ((folds * ties).sum(0) / ties.sum(0)).sum()
            pos = int(total.argmax())
            u, v = (68, 68) if name.endswith("17") else (1, dict(one68=68, one_free_copies=17, two68=1)[name])
            key, delta = divmod(pos, u * v)
            a, b = ORDER[key % 6]
            i, j = divmod(delta, v)
            result.append(
                dict(
                    mode=name,
                    lines=self.n,
                    best=int(total.max()),
                    held=round(float(held), 6),
                    ties=int((total == total.max()).sum()),
                    ring_a=RINGS[a],
                    ring_b=RINGS[b],
                    start_a=i + 1,
                    start_b=j + 1,
                    step_b=1 if key < 6 else -1,
                )
            )
        return result


def deal(rings: np.ndarray, rng: np.random.Generator, rule: str) -> np.ndarray:
    if rule == "spokes":
        return rng.permuted(rings, axis=1)
    return np.array([ring.reshape(4, 17)[rng.permutation(4)].ravel() for ring in rings])


def main(root: Path, trials: int) -> None:
    data, rings = load(root)
    fits = []
    for sample, sign in sorted({(r["sample"], r["sign"]) for r in data}):
        rows = [r for r in data if r["sample"] == sample and r["sign"] == sign]
        fit = Search(rows, rings).fit(rings)
        fits.extend(dict(sample=sample, sign=sign, **f) for f in fit)
        if sign == "y":
            print(sample, [(f["mode"], f["best"], f["held"]) for f in fit], flush=True)
    save(root / "fits.tsv", fits)
    target = Search([r for r in data if r["sample"] == "zl" and r["sign"] == "y"], rings)
    rng = np.random.default_rng(55117)
    controls = []
    report = []
    for rule in ("spokes", "quarters"):
        for i in range(trials):
            for f in target.fit(deal(rings, rng, rule)):
                controls.append(dict(rule=rule, trial=i, mode=f["mode"], best=f["best"], held=f["held"]))
        for real in target.fit(rings):
            for metric in ("best", "held"):
                scores = np.array([f[metric] for f in controls if f["rule"] == rule and f["mode"] == real["mode"]])
                report.append(
                    dict(
                        rule=rule,
                        mode=real["mode"],
                        metric=metric,
                        observed=real[metric],
                        mean=round(scores.mean(), 4),
                        sd=round(scores.std(), 4),
                        ge=int((scores >= real[metric]).sum()),
                        trials=trials,
                    )
                )
    save(root / "controls.tsv", controls)
    save(root / "summary.tsv", report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--trials", type=int, default=199)
    args = parser.parse_args()
    main(args.out, args.trials)
