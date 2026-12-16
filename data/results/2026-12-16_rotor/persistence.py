"""Different written words at adjacent marker sites, with two levels of matching."""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np
from clockfit import layouts, Panel
from edits import units, save
from markers import ACTIONS


def measure(panel: Panel, name: str, level: str) -> tuple:
    rng = np.random.default_rng(8554)
    words = np.array([r["form"] for r in panel.markers])
    _, ids = np.unique(words, return_inverse=True)
    q = np.array([w.startswith("qok") for w in words])
    single = np.array([len(units(w)) == 1 for w in words])
    indices = np.flatnonzero(panel.edges_of("words") == 1)
    if level == "neither":
        keep = ~(single | q)
        indices = indices[keep[panel.a[indices]] & keep[panel.b[indices]]]
    a, b = panel.a[indices], panel.b[indices]
    groups = defaultdict(list)
    for i, r in enumerate(panel.markers):
        group = (r["page"],) if level == "page" else (r["page"], single[i], q[i])
        groups[group].append(i)
    order = np.tile(np.arange(len(words), dtype=np.int32), (2000, 1))
    varying = np.zeros(len(words), bool)
    for block in groups.values():
        if len(block) > 1:
            order[1:, block] = rng.permuted(order[1:, block], axis=1)
            varying[block] = len(set(panel.labels[block])) > 1
    x, y = order[:, a], order[:, b]
    different = ids[x] != ids[y]
    same = panel.labels[x] == panel.labels[y]
    match = same & different
    n = different.sum(1)
    assert n.min() > 0
    values = match.sum(1) / n
    result = dict(
        sample=name,
        match=level,
        adjacent=len(a),
        can_change=int((varying[a] | varying[b]).sum()),
        repeated=int(same[0].sum()),
        different=n[0],
        hits=int(match[0].sum()),
        rate=round(values[0], 6),
        mean=round(values[1:].mean(), 6),
        sd=round(values[1:].std(), 6),
        ge=int((values[1:] >= values[0]).sum()),
        trials=1999,
    )
    by_page = defaultdict(list)
    for k, i in enumerate(a):
        by_page[panel.markers[i]["page"]].append(k)
    detail = []
    for page, ix in by_page.items():
        valid = different[:, ix].sum(1)
        hits = match[:, ix].sum(1)
        # Compare counts under the same conditioning on different spellings as the pooled test.
        if valid[0] and valid[1:].sum():
            mean = hits[1:].sum() / valid[1:].sum()
            delta = hits[0] - valid[0] * mean
            detail.append(
                dict(
                    sample=name,
                    match=level,
                    page=page,
                    n=valid[0],
                    hits=hits[0],
                    expected=round(valid[0] * mean, 6),
                    sign=int(np.sign(delta)),
                )
            )
    result.update(
        positive=sum(r["sign"] > 0 for r in detail), negative=sum(r["sign"] < 0 for r in detail), pages=len(detail)
    )
    return result, detail


def audit(panel: Panel, root: Path) -> None:
    loc, _ = layouts(4)
    x, y = panel.labels[panel.a], panel.labels[panel.b]
    adj = np.flatnonzero(panel.edges_of("words") == 1)
    failures = np.zeros(len(loc), int)
    waits = np.zeros(len(loc), int)
    examples = []
    for j in adj:
        waits += loc[:, x[j]] == loc[:, y[j]]
        failures += abs(loc[:, x[j]] - loc[:, y[j]]) == 2
    assert (waits.min(), waits.max(), failures.min()) == (345, 413, 10)
    best = loc[failures == failures.min()]
    assert len(best) == 4
    for j in adj:
        count = int(sum(abs(best[:, x[j]] - best[:, y[j]]) == 2))
        word = panel.markers[panel.a[j]]
        edge = panel.edges[j]
        page = word["page"]
        examples.append(
            dict(
                locus=word["locus"],
                position=word["word"],
                pair=edge["span"],
                a=ACTIONS[x[j]],
                b=ACTIONS[y[j]],
                plain=edge["plain"],
                misses_of_four=count,
                gallery=f"https://voynich.rfox.eu/site/g/i/data/scans/{page}.jpg.html#{word['locus']}.{word['word']}",
            )
        )
    assert sum(r["misses_of_four"] for r in examples) == 40
    save(root / "adjacent.tsv", examples)


def main(root: Path) -> None:
    scores, pages = [], []
    for name in ("zl", "it", "plain"):
        panel = Panel(root, name)
        for level in ("page", "shape", "neither"):
            row, detail = measure(panel, name, level)
            scores.append(row)
            pages.extend(detail)
        if name == "zl":
            audit(panel, root)
    save(root / "persistence.tsv", scores)
    save(root / "pages.tsv", pages)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
