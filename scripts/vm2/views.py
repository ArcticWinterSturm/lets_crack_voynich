"""
Views for VM2 from layer 1's tables (box.wheel.geometry_vm, format vm2_geometry/3; README.md beside this file,
"Formát tabulek pro vrstvu 1").

Layer 1 gives, for every output ring k, arrays [T_k, 68, 2]: T_k the rotations (the choices of the pairs between
ring 2's disc and ring k's), 68 the place of the pointer on row 2, 2 the side (0 the thread's, 1 across the centre for
the ruler); `item` (the item crossed, -1 a gap) and `cut` (signs of the wheel left of the line) among them. Every
ring and kind of piece (whole, before the line, after it) is one grid view: READ v, rho, q with rho = the rotation's
index in ring k's table and q = 2 x place + side; a gap or an empty piece fails the path. The same fields go into
tables for TAB (`ITEM3`, `CUT3`, `THROUGH3`: index rho x 136 + q, with row points rho x 136 x points + q), so a program can test for a gap before it reads
and take another way there (the bench as the wheel's failure signal) instead of failing.

The sign under the line (box.wheel.cut): the pieces `before` and `after` are cut at the tables' `cut`, one rule
for the whole table (meta["under"]). The pieces `before.with`, `before.without`, `after.with` and `after.without`
are cut at the tables' facts `first` and `last` and say themselves whether they hold the sign under the line, so
a program picks the rule by the view it reads, also by its state (RemoteFox 8 Nov 2026: "pokud jo, tak vynechas
znak"): pieces_under(rule) names the views of a rule, and FIRST{k}, LAST{k} and THROUGH{k} are tables for TAB.

Tables built with row points (geometry_vm.build_tables(row_points=...), the point of the thread inside its sign of
the row as an axis) have 68 x points pointer places, the point slowest: q = 2 x (point x 68 + place) + side, and the
shift views move the place within its point.
"""

from __future__ import annotations

import numpy as np

from vm2 import core
from box.wheel import cut
from box.wheel import geometry_vm

WHOLE = "whole"
PIECES = (WHOLE, "before", "after")
PIECE_CUTS = {
    "before": ("before", "cut"),
    "after": ("after", "cut"),
    "before.with": ("before", "last"),
    "before.without": ("before", "first"),
    "after.with": ("after", "first"),
    "after.without": ("after", "last"),
}
RULE_PIECES = {
    cut.BEFORE: ("before.with", "after.without"),
    cut.AFTER: ("before.without", "after.with"),
    cut.SKIP: ("before.without", "after.without"),
    cut.BOTH: ("before.with", "before.without", "after.with", "after.without"),
}
SIDES = 2
PLACES = 68
GALLOWS = ("k", "t", "f", "p")
SHIFT_PLACES = (("k", 6), ("f", 8), ("t", 10))
QUARTER = 17


def geometry_world(
    tables: geometry_vm.Tables,
    rings: tuple[int, ...] = (1, 3, 4),
    pieces: tuple[str, ...] = PIECES,
    neighbours: bool = False,
    bench: bool | str = False,
    shift: bool = False,
    twins: bool = False,
) -> tuple[core.World, dict[str, np.ndarray]]:
    """
    The world of the views `r{k}.{piece}` (every item on its own) and, where the tables carry runs (mode joined or
    both), `r{k}.{piece}.joined` (a line on a run of neighbouring marks reads the run, cut at `run_cut`; elsewhere
    the item); the TAB tables of their fields (ITEM, CUT, THROUGH, FIRST, LAST, and RUN, RUNCUT, RUNTHROUGH,
    RUNFIRST, RUNLAST where there are runs). pieces: any of PIECES and PIECE_CUTS (pieces_under for a rule).

    Layer 4, every family off by default (the world is then the one above, view for view):
      neighbours  `r{k}.right`, `r{k}.left`: the whole item right (clockwise) or left of the line; from a gap the
                  item on that side (layer 1's right / left)
      bench       `r{k}.bench`: the sign the line passes through on ring k in a bench, a unit `[X]` (the bench as
                  the exception when the main ring fails, RemoteFox 1 Nov: "opíšeš znak z dalšího kruhu a zapíšeš
                  ho do lavice"); bench="any" (his words) any sign, "gallows" (doplněk: the book benches only k t
                  f p) only a gallows, any other sign or a gap no cell; the cells also as TAB tables BENCH{k}
      shift       `r{k}.shift.{X}`: the beak moved on by the place of the gallows X of the row (k 7, f/p 9, t 11 from
                  place 1), the whole item there after a bench `[X]` (f or p by the row's quarter there)
      twins       `{view}.err` for every main view (r{k}.{piece}[.joined]): the same cells, so the lattice can weigh a
                  scribe's error (a row's views are a 64-bit mask: 18 main + 18 extra + 18 twins)

    Raises:
        ValueError: Tables of another format, or an unknown piece.
    """
    if tables.meta.get("format") != geometry_vm.FORMAT:
        raise ValueError(f"tables of format {tables.meta.get('format')!r}, expected {geometry_vm.FORMAT!r}")

    unknown = [piece for piece in pieces if piece != WHOLE and piece not in PIECE_CUTS]
    if unknown:
        raise ValueError(f"unknown pieces {unknown}: {WHOLE} or one of {', '.join(PIECE_CUTS)}")

    units: dict[str, int] = {}
    cores: dict[tuple[int, ...], int] = {}
    names, kinds, a, b, offs, cols, picks = [], [], [], [], [0], [], []
    tabs: dict[str, np.ndarray] = {}
    for k in rings:
        if f"ring{k}_item" not in tables.arrays:
            continue
        ring = tables.meta["rings"][str(k)]
        item = tables.arrays[f"ring{k}_item"].astype(np.int64).reshape(-1)
        cuts = {field: tables.arrays[f"ring{k}_{field}"].astype(np.int64).reshape(-1) for field in ("cut", "first", "last")}
        rotations, places = tables.arrays[f"ring{k}_item"].shape[:2]
        for field in ("item", "cut", "through", "first", "last", "run", "run_cut", "run_through", "run_first", "run_last"):
            if f"ring{k}_{field}" in tables.arrays:
                tabs[f"{field.replace('_', '').upper()}{k}"] = (
                    tables.arrays[f"ring{k}_{field}"].astype(np.int32).reshape(-1)
                )
        separate = [tuple(s[0] for s in it["signs"]) for it in ring["items"]]
        readings = [("", item, cuts, separate, None)]
        if f"ring{k}_run" in tables.arrays and ring.get("runs"):
            run = tables.arrays[f"ring{k}_run"].astype(np.int64).reshape(-1)
            run_cuts = {field: tables.arrays[f"ring{k}_run_{field}"].astype(np.int64).reshape(-1) for field in ("cut", "first", "last")}
            joined = [tuple(s[0] for s in r["signs"]) for r in ring["runs"]]
            readings.append((".joined", run, run_cuts, joined, (item, cuts, separate)))
        for suffix, which, at, signs, fallback in readings:
            for piece in pieces:
                side, field = (WHOLE, "cut") if piece == WHOLE else PIECE_CUTS[piece]
                lookup = pieces_of(which, at[field], signs, side, units, cores)
                if fallback is not None:
                    lookup = np.where(which >= 0, lookup, pieces_of(fallback[0], fallback[1][field], fallback[2], side, units, cores))
                names.append(f"r{k}.{piece}{suffix}")
                kinds.append(1)
                a.append(rotations)
                b.append(places * SIDES)
                cols.append(lookup)
                picks.append(np.maximum(lookup, 0))
                offs.append(offs[-1] + len(lookup))
    main = len(names)
    extra: list[tuple[str, np.ndarray]] = []
    for k in rings:
        if f"ring{k}_item" not in tables.arrays:
            continue
        ring = tables.meta["rings"][str(k)]
        item = tables.arrays[f"ring{k}_item"].astype(np.int64)
        signs = [tuple(s[0] for s in it["signs"]) for it in ring["items"]]
        n_items = len(signs)
        if neighbours:
            for side, field in (("right", 1), ("left", -1)):
                beside = tables.arrays[f"ring{k}_{side}"].astype(np.int64)
                which = np.where(item >= 0, (item + field) % n_items, beside).reshape(-1)
                extra.append((f"r{k}.{side}", pieces_of(which, np.zeros_like(which), signs, "whole", units, cores)))
        if bench:
            if bench not in (True, "any", "gallows"):
                raise ValueError(f"bench is any or gallows, not {bench!r}")
            through = tables.arrays[f"ring{k}_through"].astype(np.int64).reshape(-1)
            flat = item.reshape(-1)
            lookup = np.full(len(flat), -1, dtype=np.int32)
            for at in np.flatnonzero((flat >= 0) & (through >= 0)).tolist():
                sign = signs[flat[at]][through[at]]
                if bench == "gallows" and sign not in GALLOWS:
                    continue
                lookup[at] = cores.setdefault((units.setdefault(f"[{sign}]", len(units)),), len(cores))
            extra.append((f"r{k}.bench", lookup))
            tabs[f"BENCH{k}"] = lookup.astype(np.int32)
        if shift:
            row = [it["text"] for it in tables.meta["rings"][str(geometry_vm.POINTER_RING)]["items"]] if str(geometry_vm.POINTER_RING) in tables.meta["rings"] else None
            rotations, places, sides = item.shape
            for label, offset in SHIFT_PLACES:
                at = np.arange(places)
                moved = at - at % PLACES + (at % PLACES + offset) % PLACES
                marks = [label if label != "f" else row_sign(row, int(target) % PLACES) for target in moved]
                mark_id = np.array([0 if x == label else 1 for x in marks])
                there = item[:, moved, :]
                key = np.where(there >= 0, there * 2 + mark_id[None, :, None], -1)
                ids = {}
                for value in np.unique(key[key >= 0]).tolist():
                    it, which = divmod(value, 2)
                    mark = label if which == 0 else "p"
                    piece = (f"[{mark}]",) + signs[it]
                    ids[value] = cores.setdefault(tuple(units.setdefault(u, len(units)) for u in piece), len(cores))
                table = np.full(int(key.max()) + 2 if key.size else 1, -1, dtype=np.int32)
                for value, core_id in ids.items():
                    table[value] = core_id
                lookup = np.where(key >= 0, table[np.maximum(key, 0)], -1).astype(np.int32)
                extra.append((f"r{k}.shift.{label}", lookup.reshape(-1)))
    places = pointer_places(tables)
    for name, lookup in extra:
        rotations = int(len(lookup) // (places * SIDES))
        names.append(name)
        kinds.append(1)
        a.append(rotations)
        b.append(places * SIDES)
        cols.append(lookup)
        picks.append(np.maximum(lookup, 0))
        offs.append(offs[-1] + len(lookup))
    if twins:
        for v in range(main):
            names.append(names[v] + ".err")
            kinds.append(kinds[v])
            a.append(a[v])
            b.append(b[v])
            cols.append(cols[v])
            picks.append(picks[v])
            offs.append(offs[-1] + len(cols[v]))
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


def pieces_under(under: str, tables: geometry_vm.Tables | None = None) -> tuple[str, ...]:
    """
    The pieces of geometry_world that read a rule of box.wheel.cut for the sign under the line: the whole item and
    the pieces before and after the line (two of each under `both`, the alternatives of the rule). `nearer` is
    not a choice between the facts of a table but its field `cut`: it needs `tables` built with it.

    Raises:
        ValueError: An unknown rule, or `nearer` without tables built under it.
    """
    if under == cut.NEARER:
        if tables is None or tables.meta.get("under") != cut.NEARER:
            raise ValueError(f"the rule {cut.NEARER} is the field `cut` of tables built with under={cut.NEARER!r}; pass those tables")
        return PIECES
    if under not in RULE_PIECES:
        raise ValueError(f"unknown rule {under!r} for the sign under the line: one of {', '.join(cut.UNDERS)}")
    return (WHOLE, *RULE_PIECES[under])


def pointer_places(tables: geometry_vm.Tables) -> int:
    """The pointer's places of the tables: the 68 of the row, times the row points where they are an axis."""
    return PLACES * len(tables.meta.get("row_points", (None,)))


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


def row_sign(row: list[str] | None, place: int) -> str:
    """f or p in the quarter of a place of the row: the sign at place 9 of that quarter (f in quarters 1, 2, p in 3, 4)."""
    at = (place // QUARTER) * QUARTER + dict(SHIFT_PLACES)["f"]
    if row is None:
        return "f" if place < 2 * QUARTER else "p"
    return "p" if row[at] == "p" else "f"


def cell(rotation: int, place: int, side: int = 0) -> tuple[int, int]:
    """(rho, q) of READ for a rotation index of the ring's table, the pointer's place and the side."""
    return rotation, place * SIDES + side
