"""Fit cyclic assignments of eight potential editing actions across folios."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from markers import ACTIONS, save


def read(root: Path, file: str, name: str) -> list:
    with (root / file).open(encoding="utf-8") as handle:
        return [r for r in csv.DictReader(handle, delimiter="\t") if r["sample"] == name]


@lru_cache(None)
def layouts(period: int) -> tuple:
    # First action at position zero fixes the arbitrary origin.
    places = sorted(set((0,) + seq for seq in permutations([i % period for i in range(1, 8)])))
    loc = np.array(places)
    assert loc.shape == ({4: 630, 8: 5040}[period], 8)
    delta = (loc[:, None, :] - loc[:, :, None]) % period
    col = (period * np.arange(64) + delta.reshape(-1, 64)).ravel()
    row = np.repeat(np.arange(len(places)), 64)
    mat = csr_matrix((np.ones(len(row), dtype=np.int32), (row, col)), shape=(len(places), 64 * period))
    return loc, mat


def score(labels: np.ndarray, a: np.ndarray, b: np.ndarray, fold: np.ndarray, step: np.ndarray, period: int) -> tuple:
    loc, mat = layouts(period)
    count = len(labels)
    x, y = labels[:, a], labels[:, b]
    different = x != y
    same_hits = ((~different) & (step % period == 0)).sum(1)
    ids = (np.arange(count)[:, None] * 5 + fold) * 64 * period + (8 * x + y) * period + step % period
    hist = np.bincount(ids[different], minlength=count * 5 * 64 * period).reshape(count * 5, -1)
    folds = (mat @ hist.astype(np.int32).T).T.reshape(count, 5, -1)
    sums = folds.sum(axis=1, dtype=np.int32)
    train = sums[:, None, :] - folds
    ties = train == train.max(2, keepdims=True)
    by_fold = (folds * ties).sum(2) / ties.sum(2)
    held = by_fold.sum(1)
    rates = held / different.sum(1)
    best = int(sums[0].max())
    chosen = loc[sums[0] == best]
    opt = []
    for arrangement in chosen:
        desc = ["+".join(ACTIONS[i] for i in range(8) if arrangement[i] == k) for k in range(period)]
        opt.append(dict(order=" / ".join(desc), best=best))
    checks = [
        dict(
            fold=i,
            train=int(train[0, i].max()),
            ties=int(ties[0, i].sum()),
            test=round(by_fold[0, i], 7),
            n=int(different[0, fold == i].sum()),
        )
        for i in range(5)
    ]
    return (
        dict(
            pairs=len(a),
            different=int(different[0].sum()),
            equal=int((~different[0]).sum()),
            equal_hits=int(same_hits[0]),
            best=best,
            ties=len(chosen),
            held=round(float(held[0]), 6),
            rate=round(float(rates[0]), 7),
        ),
        rates,
        opt,
        checks,
    )


class Panel:
    def __init__(self, root: Path, name: str):
        reading = "zl" if name == "plain" else name
        self.markers = read(root, "markers.tsv", reading)
        self.edges = [r for r in read(root, "pairs.tsv", reading) if name != "plain" or r["plain"] == "1"]
        assert all(i == int(r["idx"]) for i, r in enumerate(self.markers))
        self.labels = np.array([ACTIONS.index(r["action"]) for r in self.markers])
        self.pages = defaultdict(list)
        self.lines = defaultdict(list)
        for i, r in enumerate(self.markers):
            self.pages[r["page"]].append(i)
            self.lines[r["locus"]].append(i)
        self.a, self.b, self.fold = (self.edges_of(k) for k in ("first", "second", "fold"))

    def edges_of(self, key: str) -> np.ndarray:
        return np.array([int(r[key]) for r in self.edges])

    def shuffled(self, rng: np.random.Generator, n: int) -> np.ndarray:
        batch = np.tile(self.labels, (1 + n, 1))
        for idx in self.pages.values():
            batch[1:, idx] = rng.permuted(batch[1:, idx], axis=1)
        return batch

    def plant(self, rng: np.random.Generator, n: int, period: int, clock: str, labels: np.ndarray) -> np.ndarray:
        tick = {"events": "step", "words": "word", "units": "units_before"}[clock]
        pos = np.array([int(r[tick]) for r in self.markers])
        result = labels[1 : 1 + 2 * n].copy()
        layout = rng.permutation(8).reshape(period, -1)
        for indices in self.lines.values():
            phase = rng.integers(period, size=(2 * n, 1))
            window = (phase + pos[indices]) % period
            choice = rng.integers(8 // period, size=window.shape)
            changed = layout[window, choice]
            take = np.vstack((np.ones((n, 1), dtype=bool), rng.random((n, 1)) < 0.20))
            result[:, indices] = np.where(take, changed, result[:, indices])
        return result


def main(root: Path) -> None:
    scores, orders, held, controls = [], [], [], []
    for name in ("zl", "it", "plain"):
        panel = Panel(root, name)
        rng = np.random.default_rng(554)
        labels = panel.shuffled(rng, 499)
        for clock in ("words", "events", "units"):
            for period in (4, 8):
                tag = dict(sample=name, clock=clock, period=period)
                batch = labels
                if name == "zl":
                    batch = np.vstack((batch, panel.plant(rng, 32, period, clock, labels)))
                result, rates, opt, checks = score(batch, panel.a, panel.b, panel.fold, panel.edges_of(clock), period)
                null = rates[1:500]
                ref = dict(
                    mean=round(float(null.mean()), 7),
                    sd=round(float(null.std()), 7),
                    ge=int((null >= rates[0] - 1e-12).sum()),
                    trials=len(null),
                )
                power = {}
                if name == "zl":
                    if not np.allclose(rates[500:532], 1.0):
                        raise AssertionError("A planted clock did not transfer to unseen folios")
                    for label, vals in (("full", rates[500:532]), ("weak", rates[532:564])):
                        power[label] = int(sum(1 + (null >= v - 1e-12).sum() <= 25 for v in vals))
                scores.append(dict(**tag, **result, **ref, full=power.get("full", "-"), weak=power.get("weak", "-")))
                orders.extend(dict(**tag, **r) for r in opt)
                held.extend(dict(**tag, **r) for r in checks)
                controls.extend(
                    dict(
                        **tag,
                        trial=i,
                        source="shuffle" if i < 499 else "full" if i < 531 else "weak",
                        rate=round(float(v), 8),
                    )
                    for i, v in enumerate(rates[1:])
                )
                print(
                    name,
                    clock,
                    period,
                    result["held"],
                    result["different"],
                    result["rate"],
                    ref["mean"],
                    ref["ge"],
                    power,
                    flush=True,
                )
    save(root / "scores.tsv", scores)
    save(root / "orders.tsv", orders)
    save(root / "folds.tsv", held)
    save(root / "controls.tsv", controls)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
