"""
Views for VM2 from layer 1's tables (box.wheel.geometry_vm, format vm2_geometry/2; README.md beside this file,
"Formát tabulek pro vrstvu 1").

Layer 1 gives, for every output ring k, arrays [T_k, 68, 2]: T_k the rotations (the choices of the pairs between
ring 2's disc and ring k's), 68 the place of the pointer on row 2, 2 the side (0 the thread's, 1 across the centre for
the ruler); `item` (the item crossed, -1 a gap) and `cut` (signs of the wheel left of the line) among them. Every
ring and kind of piece (whole, before the line, after it) is one grid view: READ v, rho, q with rho = the rotation's
index in ring k's table and q = 2 x place + side; a gap or an empty piece fails the path. The same fields go into
tables for TAB (`ITEM3`, `CUT3`, `THROUGH3`: index rho x 136 + q), so a program can test for a gap before it reads
and take another way there (the bench as the wheel's failure signal) instead of failing.
"""

from __future__ import annotations

import numpy as np

from vm2 import core
from box.wheel import geometry_vm

PIECES = ("whole", "before", "after")
SIDES = 2
PLACES = 68


def geometry_world(
    tables: geometry_vm.Tables, rings: tuple[int, ...] = (1, 3, 4), pieces: tuple[str, ...] = PIECES
) -> tuple[core.World, dict[str, np.ndarray]]:
    """
    The world of the views `r{k}.{piece}` (every item on its own) and, where the tables carry runs (mode joined or
    both), `r{k}.{piece}.joined` (a line on a run of neighbouring marks reads the run, cut at `run_cut`; elsewhere
    the item); the TAB tables of their fields (ITEM, CUT, THROUGH, and RUN, RUNCUT, RUNTHROUGH where there are runs).

    Raises:
        ValueError: Tables of another format.
    """
    if tables.meta.get("format") != geometry_vm.FORMAT:
        raise ValueError(f"tables of format {tables.meta.get('format')!r}, expected {geometry_vm.FORMAT!r}")

    units: dict[str, int] = {}
    cores: dict[tuple[int, ...], int] = {}
    names, kinds, a, b, offs, cols, picks = [], [], [], [], [0], [], []
    tabs: dict[str, np.ndarray] = {}
    for k in rings:
        if f"ring{k}_item" not in tables.arrays:
            continue
        ring = tables.meta["rings"][str(k)]
        item = tables.arrays[f"ring{k}_item"].astype(np.int64).reshape(-1)
        cut = tables.arrays[f"ring{k}_cut"].astype(np.int64).reshape(-1)
        rotations = tables.arrays[f"ring{k}_item"].shape[0]
        for field in ("item", "cut", "through", "run", "run_cut", "run_through"):
            if f"ring{k}_{field}" in tables.arrays:
                tabs[f"{field.replace('_', '').upper()}{k}"] = (
                    tables.arrays[f"ring{k}_{field}"].astype(np.int32).reshape(-1)
                )
        separate = [tuple(s[0] for s in it["signs"]) for it in ring["items"]]
        readings = [("", item, cut, separate, None)]
        if f"ring{k}_run" in tables.arrays and ring.get("runs"):
            run = tables.arrays[f"ring{k}_run"].astype(np.int64).reshape(-1)
            run_cut = tables.arrays[f"ring{k}_run_cut"].astype(np.int64).reshape(-1)
            joined = [tuple(s[0] for s in r["signs"]) for r in ring["runs"]]
            readings.append((".joined", run, run_cut, joined, (item, cut, separate)))
        for suffix, which, at, signs, fallback in readings:
            for piece in pieces:
                lookup = pieces_of(which, at, signs, piece, units, cores)
                if fallback is not None:
                    lookup = np.where(which >= 0, lookup, pieces_of(*fallback[:2], fallback[2], piece, units, cores))
                names.append(f"r{k}.{piece}{suffix}")
                kinds.append(1)
                a.append(rotations)
                b.append(PLACES * SIDES)
                cols.append(lookup)
                picks.append(np.maximum(lookup, 0))
                offs.append(offs[-1] + len(lookup))
    core_off = np.zeros(len(cores) + 1, dtype=np.int32)
    core_units: list[int] = []
    for piece, k in sorted(cores.items(), key=lambda x: x[1]):
        core_units += piece
        core_off[k + 1] = len(core_units)
    cell_col = np.concatenate(cols) if cols else np.zeros(0, dtype=np.int32)
    world = core.World(
        names=names,
        view_kind=np.array(kinds),
        view_a=np.array(a),
        view_b=np.array(b),
        view_cell_off=np.array(offs),
        cell_col=cell_col,
        pick_core=np.concatenate(picks) if picks else cell_col,
        pick_glyph=np.full(len(cell_col), -1),
        core_off=core_off,
        core_units=np.array(core_units or [0]),
        units=list(units),
        unit_feat=np.zeros((1, max(1, len(units)))),
    )
    return world, tabs


def pieces_of(
    which: np.ndarray, at: np.ndarray, signs: list[tuple[str, ...]], piece: str, units: dict, cores: dict
) -> np.ndarray:
    """Per cell the piece id of the item (or run) `which` cut at `at`; -1 for a gap or an empty piece."""
    width = max(len(s) for s in signs) + 1
    key = np.where(which >= 0, which * width + np.clip(at, 0, width - 1), -1)
    ids = {}
    for value in np.unique(key[key >= 0]).tolist():
        it, c = divmod(value, width)
        part = signs[it] if piece == "whole" else signs[it][:c] if piece == "before" else signs[it][c:]
        if part:
            ids[value] = cores.setdefault(tuple(units.setdefault(u, len(units)) for u in part), len(cores))
    return np.array([ids.get(v, -1) for v in key.tolist()], dtype=np.int32)


def cell(rotation: int, place: int, side: int = 0) -> tuple[int, int]:
    """(rho, q) of READ for a rotation index of the ring's table, the pointer's place and the side."""
    return rotation, place * SIDES + side
