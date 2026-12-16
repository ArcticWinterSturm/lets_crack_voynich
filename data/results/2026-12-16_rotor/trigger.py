"""Advance by a bench between two repair markers and compare to no movement."""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np
from box import sources
from clockfit import layouts, Panel
from markers import save

BENCH = set(("ckh", "cth", "cph", "cfh"))
TALL = set("ktpf")


def count(panel: Panel, name: str) -> list:
    book = sources.pages("it" if name == "it" else "zl")
    print(sources.banner(book))
    lines = {line[0].locus: line for line in book.lines()}

    def tally(words: list, symbols: set) -> int:
        return sum(u in symbols for w in words for u in w.readings(1)[0])

    rows = []
    for edge, i, j in zip(panel.edges, panel.a, panel.b):
        line = lines[edge["locus"]]
        start, end = [int(panel.markers[k]["word"]) - 1 for k in (i, j)]
        assert " ".join(w.written for w in line[start : end + 1]) == edge["span"]
        middle = line[start + 1 : end]
        rows.append(
            dict(
                sample=name,
                locus=edge["locus"],
                page=line[0].page,
                hand=line[0].hand,
                first=i,
                second=j,
                words=end - start,
                bench=tally(middle, BENCH),
                ordinary=tally(middle, TALL),
                ends=tally([line[start], line[end]], BENCH),
                a=edge["a"],
                b=edge["b"],
                span=edge["span"],
            )
        )
    return rows


def fit(panel: Panel, steps: np.ndarray, ids: np.ndarray | None = None) -> tuple:
    labels = panel.labels if ids is None else ids
    loc, mat = layouts(4)
    feature = (panel.fold * 64 + 8 * labels[panel.a] + labels[panel.b]) * 4
    block = 5 * 64 * 4
    hist = np.bincount(
        (feature + steps % 4 + np.arange(len(steps))[:, None] * block).ravel(), minlength=len(steps) * block
    ).reshape(-1, 256)
    scores = (mat @ hist.astype(np.int32).T).T.reshape(len(steps), 5, -1)
    train = scores.sum(axis=1, keepdims=True) - scores
    tie = train == train.max(axis=2, keepdims=True)
    total = ((tie * scores).sum(2) / tie.sum(2)).sum(1)
    # Independent held-out line replay on the real steps.
    seen = np.zeros(len(panel.edges))
    for k in range(5):
        allowed = loc[tie[0, k]]
        selection = panel.fold == k
        left = allowed[:, labels[panel.a[selection]]]
        right = allowed[:, labels[panel.b[selection]]]
        seen[selection] = ((left + steps[0, selection]) % 4 == right).mean(0)
    assert np.isclose(sum(seen), total[0])
    return total, seen


def controls(panel: Panel, rows: list, step: np.ndarray, key: str, rng: np.random.Generator) -> tuple:
    groups = defaultdict(list)
    for i, r in enumerate(rows):
        groups[r[key], r["words"]].append(i)
    steps = np.tile(step, (500, 1))
    movable = 0
    for indices in groups.values():
        if len(set(step[indices] % 4)) > 1:
            movable += len(indices)
            steps[1:, indices] = rng.permuted(steps[1:, indices], axis=1)
    totals, seen = fit(panel, steps)
    return totals, seen, movable


def planted(panel: Panel, steps: np.ndarray, rng: np.random.Generator) -> None:
    layout = rng.permutation(8).reshape(4, 2)
    phase = rng.integers(4, size=len(panel.markers))
    for i, j, move in zip(panel.a, panel.b, steps):
        phase[j] = (phase[i] + move) % 4
    labels = layout[phase, rng.integers(2, size=len(phase))]
    loc, _ = layouts(4)
    back = np.argsort(layout.ravel()) // 2
    true = (back - back[0]) % 4
    assert (loc == true).all(1).sum() == 1
    assert np.all((true[labels[panel.a]] + steps) % 4 == true[labels[panel.b]])
    _, seen = fit(panel, steps[None, :], labels)
    print("Planted compatibility", len(steps), "held", round(seen.sum(), 3))


def main(root: Path) -> None:
    details, results, null = [], [], []
    for name in ("zl", "it", "plain"):
        rng = np.random.default_rng(1554)
        panel = Panel(root, name)
        rows = count(panel, name)
        bench = np.array([r["bench"] for r in rows])
        ordinary = np.array([r["ordinary"] for r in rows])
        base, fixed = fit(panel, np.zeros((1, len(rows)), dtype=int))
        print(name, len(rows), "endpoint benches", sum(r["ends"] for r in rows), "middle", int((bench > 0).sum()))
        planted(panel, bench, rng)
        for mode, step in [
            ("quarter", bench),
            ("half", bench * 2),
            ("once", (bench > 0).astype(int)),
            ("ordinary", ordinary),
        ]:
            active = step % 4 != 0
            for key in ("hand", "page"):
                scores, seen, movable = controls(panel, rows, step, key, rng)
                if mode == "quarter" and key == "hand":
                    for i, row in enumerate(rows):
                        row.update(fixed=round(fixed[i], 6), quarter=round(seen[i], 6))
                tag = dict(sample=name, mode=mode, within=key)
                results.append(
                    dict(
                        **tag,
                        pairs=len(rows),
                        fixed=round(base[0], 5),
                        held=round(scores[0], 5),
                        gain=round(scores[0] - base[0], 5),
                        moved=int(active.sum()),
                        fixed_there=round(fixed[active].sum(), 5),
                        hits_there=round(seen[active].sum(), 5),
                        movable=movable,
                        mean=round(scores[1:].mean(), 5),
                        ge=int(sum(scores[1:] >= scores[0] - 1e-10)),
                        trials=499,
                    )
                )
                null.extend(dict(**tag, trial=i, held=round(v, 5)) for i, v in enumerate(scores[1:]))
        details.extend(rows)
    save(root / "intervals.tsv", details)
    save(root / "trigger.tsv", results)
    save(root / "trigger_null.tsv", null)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
