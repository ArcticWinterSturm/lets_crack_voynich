"""
Every reading of a word as VM2's lattice (the canon: alternatives by occurrence, a word takes the reading the wheel
composes), for an old Machine's views (profile legacy: wheel_vm's world and scorer, vm2.legacy) or layer 1's world
(program 0).

vm2.legacy.lattice_of reads one reading a word (Page.canonical, the shortest, then the first in order: every `sh`
read as `d e e`). Here a word of the letter unit is the minimal automaton of all its readings
(readback.minimal_automaton, one end class), its nodes numbered in topological order; a span is a path of 1 to
`longest` units between two nodes, so two spans may share (a, b) with different units. vm2_decode runs over the
spans in order of a and keeps the best per (b, state, letter), which is the best reading through every node: no core
change needed. On a page where every word has one reading the lattice is legacy.lattice_of bit for bit
(tests/bruteforcers/test_f58r_blind.py).

Weights (as readback.Lattice, mode `all`): a span of a word with one reading weighs P(span | piece) / P(span | book
units), as legacy. A span of a word with several readings weighs P(span | piece) / rho^len(span), rho = (the book
mass of all the word's readings)^(1 / its length): a whole reading then scores log2 P(the reading | machine) /
P(the word | book units) (readings of one length, as on f58r), not a bonus for a reading of rare units, and a slip
of the word stays the core's one slip cost (log2 ERR, as for any word). A row is its span and its word's rho.

The verbose unit (a letter -> a whole word) stays legacy: one span over the whole word, the best of its readings.

What the WORD block reads (length, last unit and its class, the a + c x i + n and e markers) is the canonical
reading's; a marker way is kept only where every reading of the word ends in the marker's units (the automaton's
tail is one chain), else dropped. Both are limits of the driver, not of the core (README.md, "Meze").
"""

from __future__ import annotations

import math
import itertools
from dataclasses import dataclass

import numpy as np

import wheel_vm as vm
from vm2 import asm
from vm2 import core
from vm2 import legacy
from box import sources
from box.wheel import readback


@dataclass
class Spans:
    """The program-free, language-free part of a page's lattice under one set of views (built once a page and views)."""

    word_type: np.ndarray
    type_len: list[int]
    canon: list[tuple[str, ...]]
    tails: list
    span_off: list[int]
    span_a: list[int]
    span_b: list[int]
    span_row: list[int]
    row_views: np.ndarray
    view_ncols: np.ndarray
    view_w_off: np.ndarray
    logW: np.ndarray
    slip_k: list[int]
    slip_cost: float
    keys: list[tuple] | None = None


@dataclass
class Shape:
    """Spans with one program's ways a word may end; `under(language)` is the core.Lattice."""

    spans: Spans
    way_off: list[int]
    way_end: list[int]
    way_ntail: list[int]
    way_tail: np.ndarray
    way_inputs: list[list[tuple[int, ...]]]

    def under(self, log_start: np.ndarray, log_bigram: np.ndarray) -> core.Lattice:
        s = self.spans
        return core.Lattice(
            log_start=log_start,
            log_bigram=np.asarray(log_bigram).reshape(-1),
            slip_cost=s.slip_cost,
            word_type=s.word_type,
            type_len=s.type_len,
            span_off=s.span_off,
            span_a=s.span_a,
            span_b=s.span_b,
            span_row=s.span_row,
            row_views=s.row_views,
            view_ncols=s.view_ncols,
            view_w_off=s.view_w_off,
            logW=s.logW,
            slip_k=s.slip_k,
            way_off=self.way_off,
            way_end=self.way_end,
            way_ntail=self.way_ntail,
            way_tail=self.way_tail,
            way_inputs=self.way_inputs,
        )


def spans_of(machine: vm.Machine) -> Spans:
    """The spans and log W of the old Machine's page and views."""
    verbose = machine.unit == "verbose"
    longest = max(v.longest for v in machine.views)
    rows, layout = word_spans(machine.page, machine.world.units, verbose, longest)
    row_views, view_ncols, view_w_off, logW = legacy_weights(machine, list(rows))
    slip_k = [0 if machine.features(c)[15] > 0 else machine.features(c)[7] for c in layout["canon"]]
    return Spans(
        machine._word_type,
        row_views=row_views,
        view_ncols=view_ncols,
        view_w_off=view_w_off,
        logW=logW,
        slip_k=slip_k,
        slip_cost=machine._log2_err,
        keys=list(rows),
        **layout,
    )


def shape(spans: Spans, machine: vm.Machine, image: np.ndarray) -> Shape:
    """The ways of the program `image` (its marker: legacy.lattice_of's marker_ways) on the spans."""
    hasmark = legacy.header(image, "hasmark")[0]
    markkind = legacy.header(image, "markkind")[0]
    markrun = legacy.header(image, "markrun")[0]
    e_unit = int(machine._mark_unit[0])
    way_off, way_end, way_ntail, way_tail, way_inputs = [0], [], [], [], []
    for n, canon, tail_at in zip(spans.type_len, spans.canon, spans.tails):
        ft = machine.features(canon)
        ways = [(n, (), (ft[0], ft[1], ft[2]))]
        if hasmark and markkind == 0:
            at = tail_at((canon[-1],)) if ft[3] > 0 and len(canon) >= 2 else None
            if at is not None:
                ways.append((at, (int(machine._mark_unit[ft[3]]),), (ft[4], ft[5], ft[6])))
        elif hasmark:
            first = min(ft[8], 3) if markrun and ft[8] > 1 else 1
            for c in range(first, min(ft[8], 3) + 1):
                at = tail_at(("e",) * c) if len(canon) - c >= 1 else None
                if at is not None:
                    ways.append((at, (e_unit,) * c, (len(canon) - c, ft[9 + 2 * (c - 1)], ft[10 + 2 * (c - 1)])))
        add_ways(ways, way_off, way_end, way_ntail, way_tail, way_inputs)
    return Shape(spans, way_off, way_end, way_ntail, np.array(way_tail, dtype=np.int16), way_inputs)


def plain_shape(spans: Spans) -> Shape:
    """Every word ends with its units (a program without a WORD block: program 0)."""
    way_off, way_end, way_ntail, way_tail, way_inputs = [0], [], [], [], []
    for n, canon in zip(spans.type_len, spans.canon):
        add_ways([(n, (), (len(canon), 0, 0))], way_off, way_end, way_ntail, way_tail, way_inputs)
    return Shape(spans, way_off, way_end, way_ntail, np.array(way_tail, dtype=np.int16), way_inputs)


def add_ways(ways: list, way_off: list, way_end: list, way_ntail: list, way_tail: list, way_inputs: list) -> None:
    for end, tail, _ in ways:
        way_end.append(end)
        way_ntail.append(len(tail))
        way_tail.append(list(tail) + [0] * (asm.MAXPUT - len(tail)))
    way_inputs.append([tuple(int(x) for x in inputs) for _, _, inputs in ways])
    way_off.append(len(way_end))


def word_spans(page: readback.Page, units: readback.UnitModel, verbose: bool, longest: int) -> tuple[dict, dict]:
    """Rows (key -> index) and, per word type, its nodes, canonical reading, tail finder and spans."""
    rows: dict[tuple, int] = {}
    span_a, span_b, span_row, span_off = [], [], [], [0]
    type_len, canon_of, tails = [], [], []
    for readings in page.types:
        chosen = sorted(readings, key=lambda r: (len(r), r))
        canon = chosen[0]
        weighted = len(chosen) > 1 and not verbose
        if verbose:
            n = len(canon)
            spans = [(0, n, ("v", tuple(chosen)))]
            tails.append(lambda tail, n=n: n - len(tail))
        else:
            after, ends = readback.minimal_automaton([(r, 0) for r in chosen])
            n = len(after) - 1
            if sorted(ends) != [n] or after[n]:
                raise ValueError(f"readings of {canon} end at nodes {sorted(ends)}: one end node expected")
            log_rho = word_log_rho(chosen, units, len(canon)) if weighted else None
            spans = [
                (a, b, ("w", span, log_rho) if weighted else ("l", span))
                for a in range(n)
                for span, b in walk(after, a, longest)
            ]
            tails.append(tail_chain(after, n))
        for a, b, key in spans:
            rows.setdefault(key, len(rows))
            span_a.append(a)
            span_b.append(b)
            span_row.append(rows[key])
        span_off.append(len(span_a))
        type_len.append(n)
        canon_of.append(canon)
    layout = dict(
        type_len=type_len,
        canon=canon_of,
        tails=tails,
        span_off=span_off,
        span_a=span_a,
        span_b=span_b,
        span_row=span_row,
    )
    return rows, layout


def walk(after: tuple[dict[str, int], ...], node: int, longest: int) -> list[tuple[tuple[str, ...], int]]:
    """Every (span, node it ends at) of 1 to `longest` units from node (readback.Lattice.spans)."""
    out = []
    level = [((), node)]
    for _ in range(longest):
        level = [(span + (unit,), target) for span, at in level for unit, target in sorted(after[at].items())]
        if not level:
            break
        out += level
    return out


def tail_chain(after: tuple[dict[str, int], ...], final: int):
    """
    The node where `tail` starts when every reading ends in it through one chain of nodes (a marker way ends there),
    else None.
    """
    into: dict[int, list[tuple[int, str]]] = {}
    for node, edges in enumerate(after):
        for unit, target in edges.items():
            into.setdefault(target, []).append((node, unit))

    def start(tail: tuple[str, ...]) -> int | None:
        node = final
        for unit in reversed(tail):
            edges = into.get(node, [])
            if len(edges) != 1 or edges[0][1] != unit:
                return None
            node = edges[0][0]
        return node

    return start


def word_log_rho(readings: list[tuple[str, ...]], units: readback.UnitModel, length: int) -> float:
    """log2 rho of a word: the book mass of all its readings to the power 1 / its length (rounded: a row's key)."""
    total = sum(math.prod(units.p(u) for u in r) for r in readings)
    return round(math.log2(total) / max(1, length), 9)


def row_log_mass(rows: list[tuple], units: readback.UnitModel) -> np.ndarray:
    """Per row the log2 factor on its plain ratio: 0, or the book mass of the span's units over rho^len(span)."""
    return np.array(
        [sum(math.log2(units.p(u)) for u in key[1]) - len(key[1]) * key[2] if key[0] == "w" else 0.0 for key in rows],
        dtype=np.float32,
    )


def legacy_weights(machine: vm.Machine, rows: list[tuple]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Per view log2 W [row, column] over `rows` (keys: ("l", span) the plain ratio, as wheel_vm.Machine; ("w", span)
    the ratio times the book mass of the span's units; ("v", readings) a verbose word, the best ratio of its
    readings); which views a row reads (bit mask), columns per view, offsets.
    """
    ratio = machine.reader.span_ratio
    log_mass = row_log_mass(rows, machine.world.units)
    spans = [list(key[1]) if key[0] == "v" else [key[1]] for key in rows]
    row_views = np.zeros(len(rows), dtype=np.uint64)
    logs, ncols, offs = [], [], [0]
    for v, view in enumerate(machine.views):
        W = view.weights(spans, ratio, machine.q_anchor)
        row_views |= (W.max(1) > 0).astype(np.uint64) << np.uint64(v)
        with np.errstate(divide="ignore"):
            L = np.log2(W) + log_mass[:, None]
        logs.append(L.reshape(-1))
        ncols.append(L.shape[1])
        offs.append(offs[-1] + L.size)
    return row_views, np.array(ncols), np.array(offs[:-1], dtype=np.int64), np.concatenate(logs)


def layer1_world(
    base: core.World, page: readback.Page, world: readback.World, reader: readback.Reader
) -> tuple[core.World, Spans]:
    """
    Layer 1's views (vm2.views.geometry_world) for a page in the text's units: a piece's wheel signs read through the
    canon (box.sources.CANON.units, every reading), a cell's column = its piece (columns per view), W [row, piece] =
    the best P(span | a reading of the piece) / P(span | book units) as wheel_vm.View.weights (the span ends in the
    piece's last unit, holds it and at most FOREIGN_SPAN x its length + 2 units).
    """
    cores = [base.piece(k) for k in range(len(base.core_off) - 1)]
    readings_of = [tuple(dict.fromkeys(piece_readings(c))) for c in cores]
    longest = readback.FOREIGN_SPAN * max(len(r) for rs in readings_of for r in rs) + 2
    rows, layout = word_spans(page, world.units, False, longest)
    keys = list(rows)
    log_mass = row_log_mass(keys, world.units)
    cell_col, row_views = [], np.zeros(len(keys), dtype=np.uint64)
    logs, ncols, offs = [], [], [0]
    for v in range(len(base.names)):
        cells = base.cell_col[base.view_cell_off[v] : base.view_cell_off[v + 1]]
        pieces = sorted(set(cells[cells >= 0].tolist()))
        local = {p: k for k, p in enumerate(pieces)}
        cell_col.append(np.array([local.get(int(c), -1) for c in cells], dtype=np.int32))
        W = np.zeros((len(keys), len(pieces)), dtype=np.float32)
        by_last: dict[str, list[tuple[int, tuple[str, ...]]]] = {}
        for k, p in enumerate(pieces):
            for r in readings_of[p]:
                by_last.setdefault(r[-1], []).append((k, r))
        for i, key in enumerate(keys):
            span = key[1]
            for k, r in by_last.get(span[-1], ()):
                if len(r) <= len(span) <= readback.FOREIGN_SPAN * len(r) + 2:
                    W[i, k] = max(W[i, k], reader.span_ratio(span, r))
        row_views |= (W.max(1) > 0).astype(np.uint64) << np.uint64(v)
        with np.errstate(divide="ignore"):
            L = np.log2(W) + log_mass[:, None]
        logs.append(L.reshape(-1))
        ncols.append(L.shape[1])
        offs.append(offs[-1] + L.size)
    out = core.World(
        names=base.names,
        view_kind=base.view_kind,
        view_a=base.view_a,
        view_b=base.view_b,
        view_cell_off=base.view_cell_off,
        cell_col=np.concatenate(cell_col),
        pick_core=base.pick_core,
        pick_glyph=base.pick_glyph,
        core_off=base.core_off,
        core_units=base.core_units,
        units=base.units,
        unit_feat=base.unit_feat,
    )
    slip_k = [max(1, round(len(c) * (1 - readback.FOREIGN))) for c in layout["canon"]]
    spans = Spans(
        page.type_of,
        row_views=row_views,
        view_ncols=np.array(ncols),
        view_w_off=np.array(offs[:-1], dtype=np.int64),
        logW=np.concatenate(logs),
        slip_k=slip_k,
        slip_cost=float(np.log2(readback.ERR)),
        keys=keys,
        **layout,
    )
    return out, spans


def piece_readings(signs: tuple[str, ...]) -> list[tuple[str, ...]]:
    """A piece of layer 1 (wheel signs, `c h` and `s h` merged) in the text's units: every canonical reading."""
    units = sources.CANON.units("".join(signs))
    return [tuple(itertools.chain.from_iterable(choice)) for choice in itertools.product(*units)]
