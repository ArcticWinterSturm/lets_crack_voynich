"""
The wheel of f57v as arrays by angle, built once from the geometry of the scan and shared by every program
(docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md, "Reprezentace kola a programu"; RemoteFox 2 Nov 2026:
"alokuj prostě na každý prouh pole ... a skákej po ní po uhlech", "360 je málo", "tohle uděláš jednou a nemusíš to
nikdy znova počítat").

Arrays   per ring 1 to 4, CELLS cells of 360 / CELLS degrees (0.1), the cell k standing for the drawn angle
         (k + 0.5) x 360 / CELLS of that ring (box.wheel.geometry_vm.cross_angles there): the item crossed (-1 a gap)
         and the sign the line passes through (-1 between signs or in a gap). Beside them per item its text, its
         signs (ch, sh, 169v one sign each, as layer 1), the drawn middle of every sign (the thread goes through the
         middle, RemoteFox 1 Nov) and the run of neighbouring marks it is in (geometry_vm.item_runs, -1 none) with
         the run's signs.
Turns    an angle of ring a seen on ring b is a cell shifted by the turn of b's disc against a's (one shift per disc,
         Rotation.relative), so one array serves every rotation: ring[b][(cell - shift) mod CELLS].
Print    the sha256 of what the arrays are made of (every item's ring, place, text, arc, signs and their arcs, the
         runs, CELLS); load() recomputes it from the geometry and refuses a file of another wheel. Build with
         `cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.wheel.angle_rings build`.
"""

from __future__ import annotations

import sys
import json
import hashlib
import argparse
import functools
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box.sources import wheel as data
from box.wheel import geometry_vm as geo

CELLS = 3600
FILE = "angle_rings.json"
DATA = Path(__file__).resolve().parent / "data"
REBUILD = "cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.wheel.angle_rings build"


@dataclass(frozen=True)
class Ring:
    """One ring by angle: per cell the item and the sign there; per item its text, signs, sign middles (cells), run."""

    item: np.ndarray
    sign: np.ndarray
    texts: tuple[str, ...]
    signs: tuple[tuple[str, ...], ...]
    middles: tuple[tuple[int, ...], ...]
    run: np.ndarray
    run_signs: tuple[tuple[str, ...], ...]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    p.add_argument("command", choices=("build", "check"))
    args = p.parse_args()
    if args.command == "build":
        DATA.mkdir(exist_ok=True)
        (DATA / FILE).write_text(json.dumps(build(), separators=(",", ":")) + "\n")
        print(f"{DATA / FILE}: {CELLS} cells a ring, print {fingerprint()[:12]}")
        return
    rings = load()
    for k, ring in rings.items():
        gaps = float((ring.item < 0).mean())
        print(f"ring {k}: {len(ring.texts)} items, {gaps:.3f} of the cells a gap")


def to_cell(angle: float | np.ndarray) -> np.ndarray:
    """The cell of a drawn angle."""
    return (np.floor(np.asarray(angle) % 360 * CELLS / 360)).astype(np.int64) % CELLS


def build() -> dict:
    centres = (np.arange(CELLS) + 0.5) * 360 / CELLS
    out = {"cells": CELLS, "fingerprint": fingerprint(), "rings": {}}
    for k in geo.RINGS:
        item, _, through, clearance, *_ = geo.cross_angles(k, centres)
        gap = clearance < 0
        items = geo.wheel_items()[k]
        runs = geo.runs(k)
        out["rings"][str(k)] = {
            "item": np.where(gap, -1, item).tolist(),
            "sign": np.where(gap, -1, through).tolist(),
            "texts": [it.text for it in items],
            "signs": [[s.text for s in it.signs] for it in items],
            "middles": [[int(to_cell(middle(s))) for s in it.signs] for it in items],
            "run": geo.item_runs(k).tolist(),
            "run_signs": [[s.text for s in r.signs] for r in runs],
        }
    return out


def middle(sign: geo.Sign) -> float:
    """The drawn angle of the middle of a sign."""
    return (sign.start + ((sign.end - sign.start) % 360) / 2) % 360


def fingerprint() -> str:
    """The sha256 of the geometry the arrays are made of (see the module)."""
    data = {
        "cells": CELLS,
        "items": {
            str(k): [[it.place, it.text, it.start, it.end, [[s.text, s.start, s.end] for s in it.signs]] for it in geo.wheel_items()[k]]
            for k in geo.RINGS
        },
        "runs": {str(k): [list(r.places) for r in geo.runs(k)] for k in geo.RINGS},
    }
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


@functools.cache
def load() -> dict[int, Ring]:
    """
    The arrays of the bundled file.

    Raises:
        ValueError: A file of another geometry or another number of cells.
    """
    local = DATA / FILE
    data = json.loads((local if local.exists() else job.bundle_file(FILE)).read_text())
    if data["cells"] != CELLS or data["fingerprint"] != fingerprint():
        raise ValueError(f"{FILE} was built from another geometry of the wheel (print {data['fingerprint'][:12]}, now {fingerprint()[:12]}): {REBUILD}")
    out = {}
    for k, r in data["rings"].items():
        out[int(k)] = Ring(
            np.array(r["item"], dtype=np.int64),
            np.array(r["sign"], dtype=np.int64),
            tuple(r["texts"]),
            tuple(tuple(s) for s in r["signs"]),
            tuple(tuple(m) for m in r["middles"]),
            np.array(r["run"], dtype=np.int64),
            tuple(tuple(s) for s in r["run_signs"]),
        )
    return out


def dealt(rings: dict[int, Ring], seed: int, which: tuple[int, ...] = (1, 3, 4)) -> dict[int, Ring]:
    """
    The null of a dealt wheel (the brief of the thread's point, 7 Nov 2026: "rozdané kolo (položky rozdané mezi
    místa)"): on the rings `which` the items dealt among the arcs of the items at random, every item's signs spread
    evenly over the arc it lands on (its middles there, no ink gaps between them), no runs of marks. The gaps, the
    arcs and the other rings (the row) stay; so do the stock of items and their signs. Only where an item stands goes.

    Raises:
        ValueError: An item whose arc has fewer cells than it has signs.
    """
    rng = np.random.default_rng(seed)
    out = dict(rings)
    for k in which:
        ring = rings[k]
        order = rng.permutation(len(ring.texts))
        sign = np.full(CELLS, -1, dtype=np.int64)
        middles = []
        for slot, item in enumerate(order.tolist()):
            cells = arc_cells(ring.item, slot)
            count = len(ring.signs[item])
            if len(cells) < count:
                raise ValueError(f"ring {k}: the arc of place {slot} has {len(cells)} cells for {count} signs")
            parts = np.arange(len(cells)) * count // len(cells)
            sign[cells] = parts
            middles.append(tuple(int(cells[(2 * i + 1) * len(cells) // (2 * count)]) for i in range(count)))
        out[k] = Ring(
            ring.item.copy(),
            sign,
            tuple(ring.texts[i] for i in order),
            tuple(ring.signs[i] for i in order),
            tuple(middles),
            np.full(len(ring.texts), -1, dtype=np.int64),
            (),
        )
    return out


CENTRE_ARCS = 0
CENTRE_RAYS = 6


@functools.cache
def centre() -> dict[int, Ring]:
    """
    The inscriptions of the centre as two more rings by angle (the brief of positions, 7 Nov 2026: the centre "jako
    další výstupní zdroj vedle prstenců 1, 3, 4, i nápisy po paprsku čtené od středu ven"), from the measured glyphs
    (box.sources.wheel.glyphs(0)), signs joined as on the rings (geometry_vm.signs_of). CENTRE_ARCS: the four words
    along an arc, a ring like the others (the sign under the thread, gaps between the words). CENTRE_RAYS: the words
    along a ray, read from the centre out; a thread from the centre runs along the ray, so it lies on the whole word
    (sign -1: no sign under it, the word is the piece); where two words of one ray overlap in angle (ocfhor, okear) the
    cell takes the word whose extent is narrowest, the one whose axis the thread is nearest. No runs. The centre turns
    with the innermost disc (box.wheel README, the layouts).
    """
    out = {}
    for key, layout in ((CENTRE_ARCS, "along"), (CENTRE_RAYS, "ray")):
        items = [it for it in data.glyphs(0) if it.layout == layout]
        item = np.full(CELLS, -1, dtype=np.int64)
        sign = np.full(CELLS, -1, dtype=np.int64)
        width = np.full(CELLS, np.inf)
        texts, signs, middles = [], [], []
        for place, it in enumerate(items):
            found = geo.signs_of(it)
            texts.append(it.text)
            signs.append(tuple(s.text for s in found))
            middles.append(tuple(int(to_cell(middle(s))) for s in found))
            extent = (it.end - it.start) % 360
            cells = (to_cell(it.start) + np.arange(int(round(extent * CELLS / 360)) + 1)) % CELLS
            narrower = cells[extent < width[cells]]
            item[narrower] = place
            width[narrower] = extent
            if layout == "ray":
                continue
            for index, s in enumerate(found):
                span = (s.end - s.start) % 360
                inside = (to_cell(s.start) + np.arange(max(1, int(round(span * CELLS / 360))))) % CELLS
                sign[inside] = index
        out[key] = Ring(
            item,
            sign,
            tuple(texts),
            tuple(signs),
            tuple(middles),
            np.full(len(texts), -1, dtype=np.int64),
            (),
        )
    return out


def arc_cells(item: np.ndarray, place: int) -> np.ndarray:
    """The cells of an item's arc clockwise from its first cell (an arc may run across the zero)."""
    cells = np.flatnonzero(item == place)
    inside = np.zeros(CELLS, dtype=bool)
    inside[cells] = True
    starts = cells[~inside[(cells - 1) % CELLS]]
    first = int(starts[0]) if len(starts) else int(cells[0])
    return (np.sort((cells - first) % CELLS) + first) % CELLS


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
