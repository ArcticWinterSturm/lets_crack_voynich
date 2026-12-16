"""Measure the drawn f57v and exact angular baselines with the project's crossing model."""

from __future__ import annotations

import csv
import argparse
from pathlib import Path

import numpy as np
from box import sources
from box.wheel import cut
from box.wheel import arcs

ROW = sources.wheel.row()
INNER = cut.ring_atoms(4, cut.UNIT)
Y = [p for p in ROW if p.text == "y"]


def save(path: Path, records: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=records[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def hit(angle: float) -> tuple[str, str, float]:
    crossing = cut.cross(4, angle, cut.UNIT)[0]
    unit = crossing.through[0].text if crossing.through else "-"
    item = crossing.item.text if crossing.item else "-"
    return unit, item, round(crossing.clearance, 5)


def width(span: arcs.Arc) -> float:
    return span[1] - span[0]


def targets(single: bool) -> arcs.Arcs:
    return tuple(
        arcs.arc(a.start, a.end) for atoms in INNER for a in atoms if a.text == "o" and (not single or len(atoms) == 1)
    )


def table() -> list[dict]:
    rows = []
    for p in ROW:
        if p.text not in ("y", "d", "s", "t", "p", "f"):
            continue

        opposite = cut.frame(p.middle, 0, cut.BACK)
        start = arcs.arc(p.start, p.end)
        through = arcs.shifted(start, 180)
        same = ROW[(p.place + 34) % 68]
        unit, item, clearance = hit(opposite)
        cover = sum(width(a) for a in arcs.common((through,), targets(True))) / width(start)
        rows.append(
            dict(
                sign=p.text,
                place=p.place + 1,
                quarter=p.place // 17 + 1,
                start=round(p.middle, 4),
                here=hit(p.middle)[0],
                clockwise=hit(p.middle + 90)[0],
                counterclockwise=hit(p.middle - 90)[0],
                opposite=round(opposite, 4),
                unit=unit,
                item=item,
                item_clearance=clearance,
                fraction_standalone_o=round(cover, 6),
                other_place=same.place + 1,
                other_angle=round(same.middle, 4),
                other_unit=hit(same.middle)[0],
            )
        )
    return rows


def coverage(rays: list[float], spans: arcs.Arcs) -> np.ndarray:
    """The result changes only at an endpoint of a shifted target. Integrate every interval."""
    edges = {0.0, 360.0}
    for ray in rays:
        for span in spans:
            edges.update((ray - v) % 360 for v in span)
    result = np.zeros(len(rays) + 1)
    ordered = sorted(edges)
    for left, right in zip(ordered, ordered[1:]):
        mid = (left + right) / 2
        n = sum(any(arcs.holds(s, cut.frame(ray, mid)) for s in spans) for ray in rays)
        result[n] += right - left
    return result / 360


def verify(rays: list[float], spans: arcs.Arcs, law: np.ndarray) -> None:
    assert np.isclose(law.sum(), 1)
    assert np.isclose(law @ np.arange(len(law)), len(rays) * sum(map(width, spans)) / 360)
    assert np.allclose(law, coverage([(r + 73.2) % 360 for r in rays], tuple(arcs.shifted(s, 73.2) for s in spans)))
    assert np.allclose(law, coverage([(r + 180) % 360 for r in rays], spans))
    for ray in rays:
        for span in spans:
            turn = ray - arcs.middle(span)
            assert hit(cut.frame(ray, turn))[0] == "o"

    grid = (np.arange(360000) + 0.5) / 1000
    count = np.zeros(len(grid), dtype=int)
    for ray in rays:
        for a, b in spans:
            count += (ray - grid - a) % 360 < b - a
    assert np.allclose(law, np.bincount(count, minlength=len(law)) / len(grid), atol=1 / len(grid))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    root.mkdir(exist_ok=True, parents=True)
    print(sources.banner([ROW[0], sources.wheel.glyphs(4)[0]]))
    rows = table()
    save(root / "diameters.tsv", rows)
    for row in rows:
        if row["sign"] == "y" or row["quarter"] == 2:
            print(
                row["place"],
                row["sign"],
                row["start"],
                row["opposite"],
                row["unit"],
                row["item"],
                row["other_angle"],
                row["other_unit"],
            )

    rays = [cut.frame(y.middle, 0, cut.BACK) for y in Y]
    assert len(rays) == 4
    stats = []
    for single in (True, False):
        spans = targets(single)
        prob = coverage(rays, spans)
        verify(rays, spans, prob)
        record = dict(
            target="standalone" if single else "any",
            arcs=len(spans),
            degrees=round(sum(map(width, spans)), 4),
            at_least_one=round(float(prob[1:].sum()), 7),
            at_least_two=round(float(prob[2:].sum()), 7),
            maximum=int(max(np.flatnonzero(prob > 1e-10))),
        )
        print(record)
        stats.append(record)
    save(root / "rotations.tsv", stats)


if __name__ == "__main__":
    main()
