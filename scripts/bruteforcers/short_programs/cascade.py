"""
What the cracker shows for a text: the programs of a space, cheapest question first, the best of them by the straightener's
path bits (V). RemoteFox 3 Nov 2026: "lamač dostane zasazený text, neví program ani klíč ani nastavení" and what counts is
what ends up on the screen. One cascade for plants and for the page: only the sizes differ.

Stages   1  coverage (reading.Coverage, milliseconds): how many words a program can write at all; a walk by the union of
            the quarters of its steps, a bound for all its walks.
         2  walks only: every walk over the leading bases read on the first words of the richest paragraph, under every
            distinct setting (the union of the quarters ties too many settings to choose them by coverage).
         3  the flat reading of the leading programs on the whole page, the filter of nonsense on it (scoring.why_dropped).
         4  the quick straightener (straighten.QUICK) on the leading QUICK_PROGRAMS by flat reading.
         5  the full straightener on the leading FULL_PROGRAMS by V.
Order    by V, the bits of the page's best path: a word not read costs reading.SLIP_COST, so it compares programs on one
         page without a null, and the nulls of scoring.py are for the page's candidates (old order beside it, practical.py).
Limit    what no stage reached is not ranked: `reached` says how many were. Programs under the top by flat reading could still
         outrank on V in principle; a plant's result is a lower bound of what the full wave shows.
"""

from __future__ import annotations

import time
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box.battery import models
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg

KEPT_FIXED = 60
KEPT_BASES = 12
SCREEN_WORDS = 30
KEPT_WALKS = 20
QUICK_PROGRAMS = 16
FULL_PROGRAMS = 2


@dataclass
class Shown:
    """One program in the order of the screen."""

    program: st.Program
    words: float
    flat: float
    value: float | None = None
    got: sg.Straightened | None = None
    stage: str = "flat"
    dropped: str | None = None
    tables: sg.Tables | None = None


@dataclass
class Result:
    """A space over a text: the screen, how many programs were asked at each stage and what it cost."""

    shown: list[Shown] = field(default_factory=list)
    asked: dict[str, int] = field(default_factory=dict)
    seconds: dict[str, float] = field(default_factory=dict)
    order: dict[str, list[str]] = field(default_factory=dict)


def book_of(ctx: sc.Context, program: st.Program) -> np.ndarray:
    return ctx.book(program)


def show_fixed(ctx: sc.Context, programs: list[st.Program], seed: int) -> Result:
    """The cascade over programs without a walk."""
    out = Result()
    started = time.perf_counter()
    coverage = rd.Coverage(ctx.universe, ctx.page)
    bounds = [(float(coverage.per_setting(book_of(ctx, p)).max(0).sum()), k) for k, p in enumerate(programs)]
    out.seconds["coverage"] = time.perf_counter() - started
    out.asked["coverage"] = len(programs)
    ranked = [programs[k].name for _, k in sorted(bounds, key=lambda row: -row[0])]
    out.order["coverage"] = ranked
    kept = [programs[k] for _, k in sorted(bounds, key=lambda row: -row[0])[:KEPT_FIXED]]
    return straightened(ctx, kept, coverage, seed, out)


def show_walks(ctx: sc.Context, bases: list[str], walks: list[st.Walk], seed: int, named) -> Result:
    """The cascade over bases x walks; named(walk, base) makes the program."""
    out = Result()
    started = time.perf_counter()
    coverage = rd.Coverage(ctx.universe, ctx.page)
    bounds = []
    for base in bases:
        book = book_of(ctx, named("next.letter", base))
        bounds.append((float(coverage.per_setting(book).max(0).sum()), base))
    out.order["coverage"] = [base for _, base in sorted(bounds, key=lambda row: -row[0])]
    leading = out.order["coverage"][:KEPT_BASES]
    out.seconds["coverage"] = time.perf_counter() - started
    out.asked["coverage"] = len(bases)

    started = time.perf_counter()
    richest = int(np.argmax([len(words) for words in ctx.page.words]))
    screen = rd.page_of(
        ctx.universe,
        [ctx.page.words[richest][:SCREEN_WORDS]],
        lines=[ctx.page.lines[richest][:SCREEN_WORDS]],
    )
    screened = []
    for base in leading:
        book = book_of(ctx, named("next.letter", base))
        settings = distinct_settings(book)
        for walk in walks:
            read = 0
            for setting in settings:
                got = rd.read(ctx.universe, book[setting : setting + 1], screen, walk=walk, packed=ctx.cuts is not None)
                read = max(read, sum(w is not None for w in got.reading.sections[0]))
            screened.append((read, base, walk.name))
    screened.sort(key=lambda row: -row[0])
    out.order["screen"] = [named(name, base).name for _, base, name in screened]
    out.seconds["screen"] = time.perf_counter() - started
    out.asked["screen"] = len(screened)
    kept = [named(name, base) for _, base, name in screened[:KEPT_WALKS]]
    return straightened(ctx, kept, coverage, seed, out)


def distinct_settings(book: np.ndarray) -> list[int]:
    """One setting per distinct table that writes anything."""
    seen: dict[bytes, int] = {}
    for setting in np.flatnonzero((book >= 0).any((1, 2))).tolist():
        seen.setdefault(book[setting].tobytes(), setting)
    return list(seen.values())


def straightened(ctx: sc.Context, kept: list[st.Program], coverage: rd.Coverage, seed: int, out: Result) -> Result:
    """Stages 3 to 5 over the kept programs: `out.shown` in the order of the screen."""
    started = time.perf_counter()
    rows = [flat_of(ctx, program, coverage) for program in kept]
    out.seconds["flat"] = time.perf_counter() - started
    out.asked["flat"] = len(rows)
    live = sorted((r for r in rows if r.dropped is None), key=lambda r: (-r.words, -r.flat))
    out.order["flat"] = [r.program.name for r in live]
    out.asked["dropped"] = len(rows) - len(live)
    for row in live[QUICK_PROGRAMS:] + [r for r in rows if r.dropped is not None]:
        row.tables = None

    started = time.perf_counter()
    for row in live[:QUICK_PROGRAMS]:
        row.got = sg.straighten(
            ctx.universe,
            book_of(ctx, row.program),
            ctx.page,
            seed,
            reader=ctx.reader(row.program),
            tables=row.tables,
            **sg.QUICK,
        )
        row.tables = None
        row.value = row.got.value if row.got else None
        row.stage = "quick"
    out.seconds["quick"] = time.perf_counter() - started
    out.asked["quick"] = min(len(live), QUICK_PROGRAMS)

    started = time.perf_counter()
    by_value = sorted((r for r in live if r.value is not None), key=lambda r: -r.value)
    for row in by_value[:FULL_PROGRAMS]:
        row.got = sg.straighten(ctx.universe, book_of(ctx, row.program), ctx.page, seed, reader=ctx.reader(row.program))
        row.value = row.got.value if row.got else None
        row.stage = "full"
    out.seconds["full"] = time.perf_counter() - started
    out.asked["full"] = min(len(by_value), FULL_PROGRAMS)
    straight = sorted((r for r in live if r.value is not None), key=lambda r: -r.value)
    out.shown = straight + [r for r in live if r.value is None]
    return out


def flat_of(ctx: sc.Context, program: st.Program, coverage: rd.Coverage) -> Shown:
    """The flat readings under every distinct setting, the best per paragraph, the filter of nonsense on what it wrote."""
    tables = sg.Tables.of(ctx.universe, book_of(ctx, program), ctx.page, ctx.reader(program))
    # Only the candidates are read on (streams, choose, reread, read): sixty programs of thousands of tables each
    # (two turns, two_turns.py) would not fit otherwise.
    tables.flat = [{s: reads[s] for s in leading} for reads, leading in zip(tables.flat, tables.candidates)]
    sections, values = [], []
    for k, leading in enumerate(tables.candidates):
        if leading:
            best = tables.flat[k][leading[0]]
            sections.append(best.reading.sections[0])
            values.append(best.value)
    read = sum(w is not None for s in sections for w in s)
    total = sum(len(words) for words in ctx.page.words)
    row = Shown(program, read / max(1, total), float(sum(values)), tables=tables)
    row.dropped = sc.why_dropped(sc.output_shape(rd.decrypt.Reading(sections or [[]])))
    return row


def readability(row: Shown, made, plant_module) -> dict:
    """The letters of a reading against the plant: exactly and up to duplicates (plant.up_to_duplicates)."""
    return plant_module.up_to_duplicates(row.got.solution.mapping, row.got.read, made)


def latin_of(row: Shown, words: int = 14) -> str:
    """The first words of paragraph 1 of a reading, in Latin; `-` a word not read."""
    section = row.got.reading.sections[0][:words]
    mapping = row.got.solution.mapping
    return " ".join("-" if w is None else "".join(models.LATIN[mapping[x]] for x in w) for w in section)
