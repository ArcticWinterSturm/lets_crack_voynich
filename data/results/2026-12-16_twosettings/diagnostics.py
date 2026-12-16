"""Post-selection tests of the sign assignment, ring order and absolute held-out fit."""

from __future__ import annotations

import argparse
import csv
from itertools import permutations
from pathlib import Path

import numpy as np
from inputs import save
from reader import deal, load
from setting import Settings, SIGNS, result


def compare(rows: list, ref: dict, sample: str, control: str) -> list:
    summary = []
    for metric in ("held0", "held1", "held2", "gain"):
        scores = np.array([r[metric] for r in rows])
        val = ref[metric]
        summary.append(
            dict(
                sample=sample,
                control=control,
                metric=metric,
                actual=val,
                mean=round(scores.mean(), 5),
                sd=round(scores.std(), 5),
                gt=int((scores > val).sum()),
                ties=int((scores == val).sum()),
                n=len(rows),
            )
        )
    return summary


def main(root: Path) -> None:
    data, rings = load(root)
    layouts, checks = [], []
    for name in ("zl", "it", "both"):
        rows = [r for r in data if r["sample"] == name and r["sign"] in SIGNS]
        real = Settings(rows, rings)
        positions = []
        for change in permutations(range(4)):
            labels = np.array(change)[real.signs]
            positions.append(
                dict(sample=name, places="".join(SIGNS[k] for k in change), **result(real.fit(labels, real.a, real.b)))
            )
        layouts.extend(positions)
        ref = positions[0]
        checks.extend(compare(positions, ref, name, "places"))
        if name != "zl":
            continue
        rng = np.random.default_rng(552)
        null = [dict(trial=i, **result(real.fit(real.shuffled(rng), real.a, real.b))) for i in range(1999)]
        with (root / "shuffles.tsv").open(encoding="utf-8") as handle:
            first = [r for r in csv.DictReader(handle, delimiter="\t") if r["sample"] == name]
        assert len(first) == 199
        assert all(str(v) == first[i][k] for i, r in enumerate(null[:199]) for k, v in r.items())
        checks.extend(compare(null, ref, name, "signs"))
        save(root / "extended.tsv", null)
        shuffled = []
        rng = np.random.default_rng(55117)
        for i in range(199):
            toy = Settings(rows, deal(rings, rng, "spokes"))
            shuffled.append(dict(trial=i, **result(toy.fit(toy.signs, toy.a, toy.b))))
        checks.extend(compare(shuffled, ref, name, "spokes"))
        save(root / "layout.tsv", shuffled)
    save(root / "places.tsv", layouts)
    save(root / "diagnostics.tsv", checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
