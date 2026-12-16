"""Audit different-form adjacent pairs with single-unit markers excluded."""

from __future__ import annotations

import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np
from edits import save, units
from clockfit import Panel
from markers import ACTIONS


def test(panel: Panel, name: str, dy: bool) -> tuple:
    rng = np.random.default_rng(8555)
    keys = []
    blocks = defaultdict(list)
    words = [r["form"] for r in panel.markers]
    for i, r in enumerate(panel.markers):
        w = words[i]
        key = (r["page"], len(units(w)) == 1, w.startswith("qok"), dy and w.endswith("dy"))
        keys.append(key)
        blocks[key].append(i)
    order = np.tile(np.arange(len(words), dtype=np.int32), (2000, 1))
    for ix in blocks.values():
        if len(ix) > 1:
            order[1:, ix] = rng.permuted(order[1:, ix], axis=1)
    _, ids = np.unique(words, return_inverse=True)
    label = panel.labels

    @lru_cache(None)
    def exact(g: tuple, h: tuple) -> tuple:
        left = np.array(blocks[g])[:, None]
        right = np.array(blocks[h])[None, :]
        available = left != right
        diff = (ids[left] != ids[right]) & available
        match = diff & (label[left] == label[right])
        return diff.sum() / available.sum(), match.sum() / available.sum(), int(match.any() and (diff & ~match).any())

    ix = [
        i
        for i, (a, b) in enumerate(zip(panel.a, panel.b))
        if panel.edges[i]["words"] == "1" and not keys[a][1] and not keys[b][1]
    ]
    a, b = panel.a[ix], panel.b[ix]
    x, y = order[:, a], order[:, b]
    different = ids[x] != ids[y]
    same = label[x] == label[y]
    matched = same & different
    n = different.sum(1)
    hits = matched.sum(1)
    rate = hits / n
    expected_n = expected_matches = movable = 0
    details = []
    for i, j, k in zip(ix, a, b):
        dn, dm, m = exact(keys[j], keys[k])
        expected_n += dn
        expected_matches += dm
        movable += m
        r = panel.edges[i]
        details.append(
            dict(
                sample=name,
                dy=int(dy),
                locus=r["locus"],
                position=panel.markers[j]["word"],
                pair=r["span"],
                left=r["a"],
                right=r["b"],
                distinct=int(words[j] != words[k]),
                chance_distinct=round(dn, 6),
                chance_hit=round(dm, 6),
                variable=m,
            )
        )
    assert abs(expected_n - n[1:].mean()) < 0.6
    assert abs(expected_matches - hits[1:].mean()) < 0.6
    omitted = matched[0] & (label[a] == ACTIONS.index("o"))
    ending = np.array([w.endswith("dy") for w in words])
    result = dict(
        sample=name,
        dy=int(dy),
        adjacent=len(ix),
        distinct=n[0],
        hits=hits[0],
        omit_o=omitted.sum(),
        both_dy=(omitted & ending[a] & ending[b]).sum(),
        rate=round(rate[0], 6),
        match_can_vary=movable,
        expected_n=round(expected_n, 5),
        expected_hits=round(expected_matches, 5),
        mean=round(rate[1:].mean(), 6),
        ge=int((rate[1:] >= rate[0]).sum()),
        trials=1999,
    )
    return result, details


def main(root: Path) -> None:
    scores, detail = [], []
    for name in ("zl", "it", "plain"):
        panel = Panel(root, name)
        for dy in (False, True):
            row, rows = test(panel, name, dy)
            scores.append(row)
            detail.extend(rows)
    save(root / "endings.tsv", scores)
    save(root / "long_pairs.tsv", detail)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
