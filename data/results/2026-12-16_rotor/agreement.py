"""Restrict adjacent comparisons and permutation donors to matching plain readings."""

from __future__ import annotations

import argparse
from pathlib import Path
from types import SimpleNamespace

from box import sources
import numpy as np
from clockfit import Panel, layouts
from endings import test
from edits import save


def plain(reading: str) -> dict:
    book = sources.pages(reading)
    print(sources.banner(book))
    result = {}
    for line in book.lines():
        for i, w in enumerate(line):
            if (
                (i == 0 or w.before == " ")
                and (i + 1 == len(line) or line[i + 1].before == " ")
                and not w.uncertain
                and "?" not in w.written
            ):
                result[w.locus, i + 1] = w.written
    return result


def main(root: Path) -> None:
    z = Panel(root, "plain")
    it = Panel(root, "it")
    zl_words, it_words = plain("zl"), plain("it")
    other = {(r["locus"], int(r["word"])): (r["form"], r["action"]) for r in it.markers}
    marker = []
    ids = {}
    for i, r in enumerate(z.markers):
        site = (r["locus"], int(r["word"]))
        if other.get(site) == (r["form"], r["action"]) and zl_words.get(site) == it_words.get(site) == r["form"]:
            ids[i] = len(marker)
            marker.append(r)
    idx = [k for k, e in enumerate(z.edges) if e["words"] == "1" and z.a[k] in ids and z.b[k] in ids]
    a, b = (np.array([ids[arr[k]] for k in idx]) for arr in (z.a, z.b))
    panel = SimpleNamespace(
        markers=marker,
        edges=[z.edges[k] for k in idx],
        a=a,
        b=b,
        labels=z.labels[list(ids)],
        edges_of=lambda key: np.array([int(z.edges[k][key]) for k in idx]),
    )
    results = [test(panel, "agree", dy)[0] for dy in (False, True)]
    save(root / "agreement.tsv", results)
    loc, _ = layouts(4)
    gap = np.abs(loc[:, panel.labels[a]] - loc[:, panel.labels[b]])
    misses = (gap == 2).sum(1)
    best = int(misses.min())
    print(
        "Matching marker donors",
        len(marker),
        "adjacent pairs",
        len(idx),
        "same",
        int(sum(panel.labels[a] == panel.labels[b])),
        "min waits",
        int((gap == 0).sum(1).min()),
        "min misses",
        best,
        "ties",
        int(sum(misses == best)),
    )
    rows = []
    for i, edge in enumerate(panel.edges):
        m = marker[a[i]]
        rows.append(
            dict(
                locus=m["locus"],
                position=m["word"],
                pair=edge["span"],
                a=edge["a"],
                b=edge["b"],
                misses=int((gap[misses == best, i] == 2).sum()),
                gallery=f"https://voynich.rfox.eu/site/g/i/data/scans/{m['page']}.jpg.html#{m['locus']}.{m['word']}",
            )
        )
    save(root / "agreed_pairs.tsv", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
