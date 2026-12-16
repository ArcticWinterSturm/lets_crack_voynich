"""Bounds when the input can choose whether to turn at each written word."""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np
from clockfit import layouts, Panel
from markers import ACTIONS, save

CHOICES = {"wait_forward": (0, 1), "wait_either": (-1, 0, 1), "must_either": (-1, 1)}


def can_move(n: int, mode: str) -> set:
    positions = {0}
    for _ in range(n):
        positions = {(i + j) % 4 for i in positions for j in CHOICES[mode]}
    return positions


def evaluate(panel: Panel, mode: str, dist: np.ndarray) -> tuple:
    loc, _ = layouts(4)
    gap = (loc[:, None, :] - loc[:, :, None]) % 4
    x, y = panel.labels[panel.a], panel.labels[panel.b]
    diff = x != y
    max_gap = int(dist.max())
    allowed = np.array([[k in can_move(n, mode) for k in range(4)] for n in range(max_gap + 1)])
    weights = allowed[:, gap].reshape(max_gap + 1, len(loc), 64).transpose(1, 0, 2).reshape(len(loc), -1)
    feature = (panel.fold * (max_gap + 1) + dist) * 64 + 8 * x + y
    block = 5 * (max_gap + 1) * 64
    counts = np.bincount(
        (feature[:, diff] + np.arange(len(dist))[:, None] * block).ravel(), minlength=len(dist) * block
    ).reshape(len(dist), 5, -1)
    active = counts.any(axis=(0, 1))
    scores = counts[:, :, active].astype(float) @ weights[:, active].T.astype(float)
    total = scores.sum(axis=1)
    train = total[:, None, :] - scores
    tie = train == train.max(2, keepdims=True)
    by_fold = (scores * tie).sum(2) / tie.sum(2)
    held = by_fold.sum(1)
    adjacent = dist[0] == 1
    # Replay every actual pair directly with the fitted positions.
    relative = gap[:, x, y]
    direct = allowed[dist[0], relative]
    assert np.array_equal(total[0], direct[:, diff].sum(1))
    seen = np.zeros(len(x))
    for k in range(5):
        ix = panel.fold == k
        seen[ix] = direct[tie[0, k]][:, ix].mean(0)
    assert np.isclose(seen[diff].sum(), held[0])
    best = total[0].max()
    assignments = []
    for j in np.flatnonzero(total[0] == best):
        assignments.append(
            dict(
                order=" / ".join("+".join(ACTIONS[i] for i in np.flatnonzero(loc[j] == s)) for s in range(4)),
                hits=int(direct[j].sum()),
                miss=len(x) - int(direct[j].sum()),
            )
        )
    waits = (relative[:, adjacent] == 0).sum(1)
    different_adj = adjacent & diff
    info = dict(
        pairs=len(x),
        different=int(diff.sum()),
        identical=int((~diff).sum()),
        equal_hits=int(direct[0, ~diff].sum()),
        best=int(best),
        ties=len(assignments),
        held=round(float(held[0]), 6),
        adjacent=int(adjacent.sum()),
        diff_adj=int(different_adj.sum()),
        held_diff_adj=round(float(seen[different_adj].sum()), 6),
        min_same=int(waits.min()),
        max_same=int(waits.max()),
        min_same_best=int(waits[total[0] == best].min()),
        mean=round(float(held[1:].mean()), 6),
        ge=int((held[1:] >= held[0] - 1e-10).sum()),
        trials=len(held) - 1,
    )
    return info, assignments, held, seen


def main(root: Path) -> None:
    results, orders, controls, examples = [], [], [], []
    for name in ("zl", "it", "plain"):
        panel = Panel(root, name)
        rng = np.random.default_rng(7554)
        dist = np.tile(panel.edges_of("words"), (500, 1))
        blocks = defaultdict(list)
        for i, e in enumerate(panel.edges):
            if e["a"] != e["b"]:
                blocks[panel.markers[panel.a[i]]["page"]].append(i)
        movable = 0
        for indices in blocks.values():
            if len(set(dist[0, indices])) > 1:
                dist[1:, indices] = rng.permuted(dist[1:, indices], axis=1)
                movable += len(indices)
        for mode in CHOICES:
            info, settings, scores, seen = evaluate(panel, mode, dist)
            tag = dict(sample=name, mode=mode)
            results.append(dict(**tag, **info, movable=movable))
            orders.extend(dict(**tag, **v) for v in settings)
            controls.extend(dict(**tag, trial=i, held=round(float(v), 6)) for i, v in enumerate(scores[1:]))
            if name == "zl" and mode == "wait_forward":
                examples.extend(dict(**r, hit=round(float(v), 6)) for r, v in zip(panel.edges, seen))
    save(root / "optional.tsv", results)
    save(root / "optional_orders.tsv", orders)
    save(root / "optional_null.tsv", controls)
    save(root / "optional_pairs.tsv", examples)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
