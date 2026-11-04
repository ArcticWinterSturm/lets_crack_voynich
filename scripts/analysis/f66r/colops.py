"""
Question: is the column of signs beside the lines of f66r a sequence of operations on the wheel f57v? (Agent's
hypotheses H3 and H4, docs/pozorovani/kolo_pouziti_2026-11-04.md: `o` = back to the drawn position, any other sign
= one fixed step of the turning disc; two `o` stand on rows without text, so at least those are operations, not
settings of a line.)

Measure, without any rule of which sign does what: the lines of f66r (his reading from paper) are the sections of
the straightener of the short programs (bruteforcers.short_programs.straighten): one setting per line, one key
(place -> Latin letter) for the page, chosen by exact() as in the waves. Over the settings it chose:
  rel    pairs of lines with the same column sign (not o) whose step of the beak from the line before is the same
         (mod 68; no step across an empty o row, none between settings of different cuts or beaks);
  o      pairs of lines with the sign o (lines 2, 7, 29) with the same setting;
  abs    beside: pairs with the same sign and the same place of the row mod 17 (the shape of I245, an absolute
         position);
  rel+o  the statistic of the verdict.
Null: the column signs dealt among the 32 lines of text (the empty o rows stay), NULL_DEALS deals, the same chosen
settings; p = (1 + deals >= real) / (1 + deals), z = (real - null mean) / null sd.

Control (box.control, registered before any measurement): plants = Latin (plant.latin_letters) written by a short
program over the lines of f66r (their lengths in units) with the setting of every line driven by the column
(o = a start place p0, an empty o row as well; every other sign one fixed step; two signs may share a step),
drawn only in a family of settings where the tables differ between places (>= 90 %) and every line loses at most
plant.LEFT_OUT_MAX of its letters; negative plants = the same with a place drawn anew for every line. Plants must
give p <= 0.05 in >= 90 %, negative plants in <= 10 %. No scribe's slips (the plant of the short programs).

Manuscript: every program of candidates() (up to two steps through another ring, one quarter, output item, sign or
one of five fixed cuts, books that differ by setting: 1 563) read over f66r; the verdict row counts the programs
with p <= 0.05 against 5 % of them (binomial z). No power is declared: a page the programs hardly read (median 0.18
of the words in the first sample) gives settings that are ties, so "no" cannot be said, only "weak".

Merges: nothing beyond the short programs' reading (vm2.lattices.chains_of, sh and ch signs of the wheel, a bench
gallows in its readings); ZL r/s kept apart.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/f66r/colops.py control --seeds 2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/f66r/colops.py page --part 0 --parts 26 --quick
"""

from __future__ import annotations

import math
import time
import random
import argparse

import numpy as np

from box import control
from box import report
from box import sources
from vm2 import lattices
from box.sources import f66r
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg

COLUMN = (
    "y",
    "o",
    "s",
    "sh",
    "y",
    "d",
    "o",
    "f",
    "169",
    "x",
    "air",
    "d",
    "sh",
    "y",
    "f",
    "f",
    "y",
    "d",
    "s",
    "f",
    "e",
    "172",
    "x",
    "t",
    "172",
    "l",
    "r",
    "t",
    "o",
    "x",
    "p",
    "d",
)
EMPTY_AFTER = (17, 24)
NULL_DEALS = 2000
SEED = 1104
DISTINCT_TABLES = 0.9
DRIVE_TRIES = 20000
OUTPUTS = ("item", "sign", "unit", "before", "after", "unitbefore", "unitafter")
CONTROL_PROGRAMS = ("q1+below+bench2+unit", "q1+below+bench2+item")
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("plant", ("plant",), "p <= 0.05", "at least 0.9"),
        control.Check("negative", ("negative plant",), "p <= 0.05", "at most 0.1"),
    ),
    power=None,
    show=("rel+o", "null mean", "p", "rel", "o", "abs", "right"),
    prediction=(
        "plants driven by the column: rel+o far over the null (p < 0.01), most settings read back with a fixed cut;\n"
        "negative plants: p about uniform; f66r: about 5 % of the programs at p <= 0.05, the programs do not read the\n"
        "page, so weak"
    ),
    changes=(
        "the first control drew a family of settings whose disc the program does not use (the true table equal under\n"
        "71 settings); plants now only in families where the tables differ (DISTINCT_TABLES); the registered control\n"
        "of 4 Nov 20:37 found no drive with a different step for every sign: two signs may now share a step"
    ),
)


def main() -> None:
    args = parse_args()
    run = control.Control("f66r_colops", RULE, measure, seed=SEED, spec=None, script=__file__, streams="row")
    print(run.header(sources.banner(f66r.lines("paper")[0][0])), flush=True)
    wheel = st.Wheel(fixed_cuts=True)
    universe = rd.Universe.of(wheel)
    composer = st.Composer(wheel)
    coordinates = setting_coordinates(wheel)
    if args.mode == "control":
        control_rows(run, universe, composer, coordinates, args.seeds)
    else:
        page_rows(run, universe, composer, coordinates, args.part, args.parts, args.quick)
    print(run.report(run.verdict()), flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    sub = parser.add_subparsers(dest="mode", required=True)
    controls = sub.add_parser("control", help="plants driven by the column and negative plants")
    controls.add_argument("--seeds", type=int, default=2)
    page = sub.add_parser("page", help="the programs of candidates() over f66r, interleaved part k of n")
    page.add_argument("--part", type=int, default=0)
    page.add_argument("--parts", type=int, default=1)
    page.add_argument("--quick", action="store_true", help="the straightener's QUICK options")
    return parser.parse_args()


def measure(data: tuple[list[int], list[tuple]], rng: random.Random) -> dict:
    """rel+o of the chosen settings against the column dealt among the lines; rel, o, abs beside."""
    settings, coordinates = data
    rel, opairs, absolute = statistic(settings, COLUMN, coordinates)
    nulls = []
    for _ in range(NULL_DEALS):
        dealt = list(COLUMN)
        rng.shuffle(dealt)
        nulls.append(sum(statistic(settings, dealt, coordinates)[:2]))
    real = rel + opairs
    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    p = (1 + sum(1 for x in nulls if x >= real)) / (1 + len(nulls))
    return {
        "rel+o": real,
        "null mean": mean,
        "null sd": sd,
        "excess": real - mean,
        "z": (real - mean) / sd if sd else math.nan,
        "p": p,
        "rel": rel,
        "o": opairs,
        "abs": absolute,
    }


def statistic(
    settings: list[int], column: tuple[str, ...] | list[str], coordinates: list[tuple]
) -> tuple[int, int, int]:
    """(rel, o, abs) of the module for one column."""
    steps: list[int | None] = [None] * len(column)
    for k in range(1, len(column)):
        if k in EMPTY_AFTER or settings[k - 1] < 0 or settings[k] < 0:
            continue

        before, after = coordinates[settings[k - 1]], coordinates[settings[k]]
        if before[:2] == after[:2] and before[2] is not None and after[2] is not None:
            steps[k] = (after[2] - before[2]) % st.PLACES
    rel = opairs = absolute = 0
    for i in range(len(column)):
        for j in range(i + 1, len(column)):
            if column[i] != column[j]:
                continue

            if column[i] == "o":
                opairs += settings[i] >= 0 and settings[i] == settings[j]
                continue

            rel += steps[i] is not None and steps[i] == steps[j]
            places = [coordinates[s][2] if s >= 0 else None for s in (settings[i], settings[j])]
            absolute += None not in places and places[0] % st.QUARTER == places[1] % st.QUARTER
    return rel, opairs, absolute


def control_rows(
    run: control.Control, universe: rd.Universe, composer: st.Composer, coordinates: list[tuple], seeds: int
) -> None:
    progress = report.Progress(report.job_name(), total=len(CONTROL_PROGRAMS) * seeds * 2, unit="plant")
    plain = pl.latin_letters(pl.PAGE_LETTERS)
    shares = np.bincount(plain, minlength=pl.ALPHABET) / len(plain)
    sections = page_sections()
    for name in CONTROL_PROGRAMS:
        program = program_named(name)
        book = composer.codebook(program)
        for seed in range(1, seeds + 1):
            for kind, drawn in (("plant", False), ("negative plant", True)):
                settings = column_settings(book, coordinates, run.stream("drive", name, seed, kind), drawn, shares)
                made = pl.write(universe, book, settings, pl.lengths_of(sections), plain, seed)
                got = sg.straighten(universe, book, rd.page_of(universe, made.sections), seed)
                row = run.candidate(kind, f"{name} seed {seed}", (got.settings, coordinates))
                row.values["right"] = sum(a == b for a, b in zip(got.settings, settings))
                progress.advance(1, f"{name} {seed} {kind}")
    progress.finish()


def page_rows(
    run: control.Control,
    universe: rd.Universe,
    composer: st.Composer,
    coordinates: list[tuple],
    part: int,
    parts: int,
    quick: bool,
) -> None:
    page = rd.page_of(universe, page_sections())
    mine = candidates(composer, coordinates)[part::parts]
    progress = report.Progress(report.job_name(), total=len(mine), unit="prog")
    options = sg.QUICK if quick else {}
    ps = []
    for program in mine:
        started = time.time()
        got = sg.straighten(universe, composer.codebook(program), page, 1, **options)
        if got is None:
            print(f"R {program.name} none", flush=True)
            progress.advance(1, program.name)
            continue

        row = run.manuscript(f"f66r {program.name}", (got.settings, coordinates), verdict=False)
        ps.append(row.values["p"])
        print(
            f"R {program.name} V={got.value:.0f} words={got.read.words_read:.2f} rel+o={row.values['rel+o']} "
            f"null={row.values['null mean']:.2f} p={row.values['p']:.4f} abs={row.values['abs']} "
            f"settings={got.settings} t={time.time() - started:.0f}",
            flush=True,
        )
        progress.advance(1, program.name)
    run.manuscript(f"f66r part {part} of {parts}", ps, measure=share_of_small_p)
    progress.finish()


def share_of_small_p(ps: list[float], rng: random.Random) -> dict:
    """Programs at p <= 0.05 against 5 % of them: binomial z."""
    n = len(ps)
    k = sum(p <= 0.05 for p in ps)
    sd = math.sqrt(n * 0.05 * 0.95) if n else math.nan
    return {
        "rel+o": k,
        "null mean": 0.05 * n,
        "null sd": sd,
        "z": (k - 0.05 * n) / sd if sd else math.nan,
        "p": math.nan,
        "rel": n,
        "o": 0,
        "abs": 0,
    }


def page_sections() -> list[list[list[lattices.Chain]]]:
    """The 32 lines of f66r in his reading from paper, every line a section."""
    return [[lattices.chains_of(word, bench_units=True) for word in line] for line in f66r.lines("paper")]


def candidates(composer: st.Composer, coordinates: list[tuple]) -> list[st.Program]:
    """Programs up to 2 steps through another ring, one quarter, outputs OUTPUTS, whose books differ by setting."""
    out = []
    for program in st.programs(max_steps=2, outputs=OUTPUTS):
        if program.input == "any" or not st.goes_through_another_ring(program.steps):
            continue

        book = composer.codebook(program)
        if len({book[k].tobytes() for k in range(len(coordinates)) if (book[k] >= 0).any()}) >= 8:
            out.append(program)
    return out


def column_settings(
    book: np.ndarray, coordinates: list[tuple], rng: random.Random, drawn: bool, shares: np.ndarray
) -> list[int]:
    """
    The setting of every line driven by the column (o -> p0, any other sign one fixed step), or drawn anew per line.

    Raises:
        ValueError: No family of settings lets every line stay valid.
    """
    by_coordinate = {c: k for k, c in enumerate(coordinates)}
    families = sorted({c[:2] for k, c in enumerate(coordinates) if c[2] is not None and (book[k] >= 0).any()})
    for _ in range(DRIVE_TRIES):
        layout, anchor = rng.choice(families)
        good = [p for p in range(st.PLACES) if valid(book, by_coordinate[(layout, anchor, p)], shares)]
        distinct = {book[by_coordinate[(layout, anchor, p)]].tobytes() for p in good}
        if len(good) < 8 or len(distinct) < DISTINCT_TABLES * len(good):
            continue

        settings = drive(good, rng, drawn)
        if settings is not None:
            return [by_coordinate[(layout, anchor, p)] for p in settings]
    raise ValueError("no family of settings with every line valid")


def valid(book: np.ndarray, setting: int, shares: np.ndarray) -> bool:
    return bool((book[setting] >= 0).any()) and pl.lost_share(book, setting, shares, None) <= pl.LEFT_OUT_MAX


def drive(good: list[int], rng: random.Random, drawn: bool) -> list[int] | None:
    """
    Places per line from the column: o -> p0, a sign's step chosen at its first use, searched with backtracking
    (steps tried in random order) so that every line stays on a valid place; drawn: a valid place per line.
    """
    if drawn:
        return [rng.choice(good) for _ in COLUMN]

    allowed = set(good)
    for start in rng.sample(good, len(good)):
        found = steps_from(0, start, start, {}, allowed, rng)
        if found is not None:
            return found
    return None


def steps_from(
    line: int, place: int, start: int, steps: dict[str, int], allowed: set[int], rng: random.Random
) -> list[int] | None:
    """The places of lines line.. given the place before line, or None when no choice of new steps keeps them valid."""
    if line == len(COLUMN):
        return []

    sign = COLUMN[line]
    if sign == "o":
        choices = [(start, None)]
    elif sign in steps:
        choices = [((place + steps[sign]) % st.PLACES, None)]
    else:
        choices = [((place + d) % st.PLACES, d) for d in rng.sample(range(1, st.PLACES), st.PLACES - 1)]
    for here, step in choices:
        if here not in allowed:
            continue

        known = steps if step is None else {**steps, sign: step}
        before_next = start if line + 1 in EMPTY_AFTER else here
        rest = steps_from(line + 1, before_next, start, known, allowed, rng)
        if rest is not None:
            return [here] + rest
    return None


def setting_coordinates(wheel: st.Wheel) -> list[tuple]:
    """Per setting (layout, beak as (ring, place) or None, place of the row it aims at or None)."""
    return [(s.layout, None if s.anchor is None else (s.anchor.ring, s.anchor.place), s.target) for s in wheel.settings]


def program_named(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


if __name__ == "__main__":
    main()
