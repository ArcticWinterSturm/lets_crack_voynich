"""Test predictions for the other opening signs of quarter two. No y sites enter the comparison."""

from __future__ import annotations

import argparse
from pathlib import Path
from collections import Counter
from collections import defaultdict

import numpy as np
from box import sources
from diameter import save
from diameter import table


def dataset(reading: str, predictions: dict[str, str]) -> list[dict]:
    book = sources.pages(reading)
    print(sources.banner(book))
    rows = []
    for line in book.lines():
        w = line[0]
        if len(line) < 3 or w.sign_kind != "L" or w.sign not in predictions:
            continue

        assert w.written.startswith(w.sign)
        base = w.written[len(w.sign) :]
        units = [u for slot in sources.CANON.units(base) for u in slot[0]]
        third = line[2].readings(1)[0][0]
        rows.append(
            dict(
                reading=reading,
                locus=w.locus,
                page=w.page,
                hand=w.hand,
                language=w.language,
                sign=w.sign,
                base=base,
                ending=units[-1],
                middle=line[1].written,
                third=line[2].written,
                initial=third,
                predicted=predictions[w.sign],
                hit=int(third == predictions[w.sign]),
            )
        )
    return rows


class Test:
    def __init__(self, rows: list[dict], keys: tuple[str, ...]) -> None:
        cells = defaultdict(list)
        for r in rows:
            cells[tuple(r[k] for k in keys)].append(r)

        self.cells = [g for g in cells.values() if len({r["sign"] for r in g}) > 1]
        self.rows = [r for g in self.cells for r in g]
        self.sizes = np.array(list(map(len, self.cells)))
        self.targets = np.array([r["initial"] for r in self.rows])
        self.labels = np.array([r["predicted"] for r in self.rows])

    def permute(self, rng: np.random.Generator, n: int, real: bool) -> np.ndarray:
        proposals = np.tile(self.labels, (n + 1, 1))
        for start, size in zip(self.sizes.cumsum() - self.sizes, self.sizes):
            block = proposals[int(real) :, start : start + size]
            rng.permuted(block, axis=1, out=block)
        return proposals

    def calibrate(self, rng: np.random.Generator) -> dict:
        wins = Counter()
        for _ in range(32):
            proposals = self.permute(rng, 399, False)
            for strength in [0, 10, 30]:
                plant = (rng.random(len(self.rows)) < strength / 100) & (proposals[0] != "-")
                synthetic = np.where(plant, proposals[0], self.targets)
                scores = (proposals == synthetic).sum(axis=1)
                wins[strength] += int(np.mean(scores >= scores[0]) <= 0.05)
        return dict(null=wins[0], plant10=wins[10], plant30=wins[30])

    def observed(self, rng: np.random.Generator) -> dict:
        scores = (self.permute(rng, 3999, True) == self.targets).sum(axis=1)
        return dict(
            cells=len(self.cells),
            sites=len(self.rows),
            hits=int(scores[0]),
            expected=round(float(scores[1:].mean()), 4),
            p=float(np.mean(scores >= scores[0])),
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    root.mkdir(exist_ok=True, parents=True)
    predictions = {r["sign"]: r["unit"] for r in table() if r["quarter"] == 2 and r["sign"] in ("d", "s", "t")}
    print(predictions)
    summaries = []
    sites = []
    for i, reading in enumerate(["zl", "it"]):
        rows = dataset(reading, predictions)
        sites.extend(rows)
        print(
            reading,
            "all",
            len(rows),
            "starts",
            Counter(r["initial"] for r in rows),
            "hits",
            Counter(r["sign"] for r in rows if r["hit"]),
        )
        for j, keys in enumerate([("page", "ending"), ("hand", "language", "base")]):
            test = Test(rows, keys)
            controls = test.calibrate(np.random.default_rng(10843 + 2 * i + j))
            measured = test.observed(np.random.default_rng(48804 + 2 * i + j))
            summary = dict(reading=reading, match="+".join(keys), **controls, **measured)
            print(summary)
            summaries.append(summary)
    save(root / "sites.tsv", sites)
    save(root / "scores.tsv", summaries)


if __name__ == "__main__":
    main()
