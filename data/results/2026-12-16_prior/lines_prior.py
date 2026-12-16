"""Consecutive paragraph lines and an omnibus test of all preceding final units among y openings."""

from __future__ import annotations

import csv
import dataclasses
from pathlib import Path
from collections import Counter
from collections import defaultdict

import numpy as np
from box import sources
from box.language import attached


@dataclasses.dataclass(frozen=True)
class Pair:
    previous: str
    current: str
    page: str
    hand: str
    language: str
    last_word: str
    final: str
    sign: str
    base: str
    second: str
    third: str
    initial: str
    clear: bool
    previous_gallery: str
    gallery: str

    def key(self, match: str) -> tuple[str, ...]:
        if match == "page":
            return (self.page,)
        if match == "base":
            return self.hand, self.language, self.base
        raise ValueError(match)


def collect(reading: str) -> list[Pair]:
    index = attached.evidence() if reading == "zl" else {}
    book = sources.pages(reading)
    print(sources.banner(book))
    rows = []
    audit = Counter()
    for page in book:
        for paragraph in page.paragraphs:
            for i, line in enumerate(paragraph):
                w = line[0]
                if w.sign_kind != "L" or len(line) < 3:
                    continue

                audit["eligible"] += 1
                if i == 0 or paragraph[i - 1][0].line + 1 != w.line:
                    audit["no_adjacent"] += 1
                    continue

                prev = paragraph[i - 1][-1]
                end = prev.readings(1)[0][-1]
                head = line[2].readings(1)[0][0]
                if end == "?" or head == "?":
                    audit["unknown"] += 1
                    continue

                assert w.written.startswith(w.sign) and w.sign in ("d", "p", "s", "t", "y")
                before = here = "-"
                if index:
                    item = index[w.locus + ".1"]
                    assert item["a21"] == "1" and item["letter"] == w.sign and item["scope"] == "line"
                    here = item["gallery"]
                    before = index[prev.locus + ".1"]["gallery"].rsplit(".", 1)[0] + "." + str(prev.index + 1)

                rows.append(
                    Pair(
                        prev.locus,
                        w.locus,
                        w.page,
                        w.hand,
                        w.language,
                        prev.written,
                        end,
                        w.sign,
                        w.written[len(w.sign) :],
                        line[1].written,
                        line[2].written,
                        head,
                        all(word.before == " " for word in line[1:3]),
                        before,
                        here,
                    )
                )

    assert len({r.current for r in rows}) == len(rows) == audit["eligible"] - audit["unknown"] - audit["no_adjacent"]
    print(reading, dict(audit), "kept", len(rows))
    return rows


def save(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n", delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def omnibus(rows: list[Pair], seed: int) -> dict:
    by_page = defaultdict(list)
    for r in rows:
        if r.sign == "y":
            by_page[r.page].append(r)

    cells = [c for c in by_page.values() if len({r.final for r in c}) > 1]
    obs = [r for cell in cells for r in cell]
    sizes = np.array([len(c) for c in cells])
    starts = sizes.cumsum() - sizes
    labels, ends = np.unique([r.final for r in obs], return_inverse=True)
    mask = np.eye(len(labels))[ends]
    means = np.add.reduceat(mask, starts, axis=0) / sizes[:, None]
    centered = mask - np.repeat(means, sizes, axis=0)
    outcome = np.array([r.initial == "o" for r in obs])
    rng = np.random.default_rng(seed)

    def test(target: np.ndarray, count: int) -> tuple[float, float]:
        draws = np.tile(target, (count + 1, 1))
        for start, n in zip(starts, sizes):
            block = draws[1:, start : start + n]
            rng.permuted(block, axis=1, out=block)

        energy = np.square(draws @ centered).sum(axis=1)
        return float(energy[0]), float(np.mean(energy >= energy[0] - 1e-10))

    detections = false_hits = 0
    for _ in range(32):
        artificial = outcome.copy()
        for start, n in zip(starts, sizes):
            rng.shuffle(artificial[start : start + n])
        false_hits += int(test(artificial, 399)[1] <= 0.05)
        overwrite = rng.random(len(obs)) < 0.6
        artificial[overwrite] = np.isin(labels[ends[overwrite]], ("y", "am"))
        detections += int(test(artificial, 399)[1] <= 0.05)

    energy, p = test(outcome, 3999)
    return dict(
        pages=len(cells), sites=len(obs), false_hits=false_hits, forced60=detections, energy=round(energy, 6), p=p
    )
