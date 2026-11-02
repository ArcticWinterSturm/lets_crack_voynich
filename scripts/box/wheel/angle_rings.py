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


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
