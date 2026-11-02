"""
The cracker's unit test (RemoteFox 2 Nov 2026: "pokud nefunguje tahle jednoduchá záměna jako unittest, tak je to
piece of shit", "speciálně když mu doslova dáme ten program jen obráceně"). No claim about the manuscript: a program
given, its substitution and settings unknown.

Question  Given the program backwards, does the straightener return the text up to duplicates, on any valid draw and
          from any start?
Measure   plant.up_to_duplicates: the letter returned is one of the letters that write the same piece under the true
          setting; three starts per plant; `stable` = the lowest of them at least STABLE. Chance: the same measure under
          a random substitution.
Ceiling   the true key given and improved by ascent on the same objective (a key next to the truth): what the objective
          itself can hold. The found key scoring above it while reading less than it is a limit of the objective and of
          the text (`limit`); scoring below it is a failure of the search (`search`).
Null      none here: gate.py holds the program's nulls and its place among the programs.
Control   favourable and valid draws of the gate program, other programs, scribe's slips, a program under his strict
          rule.
Merges    programs by name only; plain text in latin17's 17 classes; a plain text from another place per seed.

Run from data/ (at most three processes):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/unit_test.py \
    > results/2026-11-02_short_programs/unit_test_run.txt
"""

from __future__ import annotations

import sys
import time
import argparse
import multiprocessing
from dataclasses import dataclass

import numpy as np

from box import sources
from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import pieces as pc
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg

GATE_PROGRAM = "q1+next2+thread4+item"
OTHER_PROGRAMS = ("q2+find4+item", "q3+below+sign")
STRICT_PROGRAM = "q1+below+bench2+item"
FAVOURABLE_SEEDS = (1, 2, 3, 4, 5)
VALID_SEEDS = tuple(range(11, 21))
OTHER_SEEDS = (31, 32)
STRICT_SEEDS = (41, 42)
SLIP_SEEDS = (51, 52)
STARTS = (1, 2, 3)
STABLE = 0.9
TEXT_STEP = 531
TEXT_ROOM = 6000
ERRORS = 0.04
FOREIGN = 0.1
CHANCE_DRAWS = 8

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)))
    print(
        f"up to duplicates; stable: the lowest of {len(STARTS)} starts >= {STABLE}. "
        f"Left out of a paragraph at most {pl.LEFT_OUT_MAX} on valid draws.",
        flush=True,
    )
    with multiprocessing.Pool(args.workers, init_worker) as pool:
        rows = []
        for row in pool.imap(run_plant, plants_of_the_test(args.quick)):
            rows.append(row)
            print_row(row)
    print_summary(rows)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=3)
    p.add_argument("--quick", action="store_true", help="two plants of each kind")
    return p.parse_args()


@dataclass(frozen=True)
class Draw:
    """One plant of the test."""

    kind: str
    program: str
    seed: int
    gap: str = "letter"
    slips: bool = False


def plants_of_the_test(quick: bool = False) -> list[Draw]:
    take = (lambda seeds: seeds[:2]) if quick else (lambda seeds: seeds)
    draws = [Draw("favourable", GATE_PROGRAM, s) for s in take(FAVOURABLE_SEEDS)]
    draws += [Draw("valid", GATE_PROGRAM, s) for s in take(VALID_SEEDS)]
    draws += [Draw("valid", name, s) for name in OTHER_PROGRAMS for s in take(OTHER_SEEDS)]
    draws += [Draw("valid", STRICT_PROGRAM, s, gap="setting") for s in take(STRICT_SEEDS)]
    draws += [Draw("favourable", GATE_PROGRAM, s, slips=True) for s in take(SLIP_SEEDS)]
    return draws


def init_worker() -> None:
    ctx = sc.Context.of(rd.manuscript_sections())
    _WORKER.update(ctx=ctx, plain=pl.latin_letters(8000), units=pl.UnitsOfPage.of(ctx.sections), latin=models.latin())


def program_of(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def make_plant(ctx: sc.Context, draw: Draw, name: str) -> tuple[np.ndarray, pl.Plant, sc.Context]:
    """The plant of a draw, the text from its own place of the held-out Latin."""
    book = ctx.composer.codebook(program_of(name), draw.gap)
    text = _WORKER["plain"][(draw.seed * TEXT_STEP) % TEXT_ROOM :]
    choose = pl.favourable_draw if draw.kind == "favourable" else pl.valid_draw
    settings, permutation = choose(book, text, draw.seed)
    if draw.slips:
        made = pl.write(
            ctx.universe,
            book,
            settings,
            pl.lengths_of(ctx.sections, FOREIGN),
            text,
            draw.seed,
            ERRORS,
            FOREIGN,
            _WORKER["units"],
            permutation,
        )
    else:
        made = pl.write(
            ctx.universe, book, settings, pl.lengths_of(ctx.sections), text, draw.seed, permutation=permutation
        )
    return book, made, ctx.with_page(made.sections)


def run_plant(draw: Draw, straighten=sg.straighten) -> dict:
    """One plant: its shape, the ceiling next to the truth, every start."""
    ctx = _WORKER["ctx"]
    latin = _WORKER["latin"]
    name = draw.program
    try:
        book, made, plant_ctx = make_plant(ctx, draw, name)
    except ValueError as e:
        return {"draw": draw, "program": name, "no_draw": str(e)}
    ceiling = ceiling_next_to_the_truth(plant_ctx, book, made, latin)
    runs = []
    for start in STARTS:
        started = time.perf_counter()
        got = straighten(plant_ctx.universe, book, plant_ctx.page, start)
        back = pl.up_to_duplicates(got.solution.mapping, got.read, made, book)
        runs.append(
            back
            | {
                "fit": getattr(got, "fit", None),
                "seconds": time.perf_counter() - started,
                "off": [pl.table_distance(book, a, b) if a >= 0 else 17 for a, b in zip(got.settings, made.settings)],
            }
        )
    left = made.left_out / max(1, made.left_out + made.written)
    pieces = [len(set(book[t].reshape(-1).tolist()) - {-1}) for t in made.settings]
    return {
        "draw": draw,
        "program": name,
        "pieces": pieces,
        "left": left,
        "letters": made.written,
        "ceiling": ceiling,
        "runs": runs,
        "chance": chance_of(book, made, plant_ctx, latin),
    }


def ceiling_next_to_the_truth(ctx: sc.Context, book: np.ndarray, made: pl.Plant, latin: models.Latin) -> dict:
    """The true key and settings, then ascent on the objective: its fit, what it reads, the true key's own numbers."""
    objective = pc.Objective(latin)
    tables = sg.Tables.of(ctx.universe, book, ctx.page)
    settings = true_tables(tables, book, made)
    key = pl.true_key(made)
    true_read = tables.read(key, settings, latin, "language")
    near, fit = pc.ascend(objective.exact, key, tables.streams(settings), np.random.default_rng(0))
    near_read = tables.read(near, settings, latin, "language")
    return {
        "true": pl.up_to_duplicates(key, true_read, made, book)["up_to_duplicates"],
        "true_exact": pl.up_to_duplicates(key, true_read, made, book)["exact"],
        "near": pl.up_to_duplicates(near, near_read, made, book)["up_to_duplicates"],
        "fit": fit,
    }


def true_tables(tables: sg.Tables, book: np.ndarray, made: pl.Plant) -> list[int]:
    """The plant's settings as the representatives of their tables (settings of one turn have one table)."""
    out = []
    for k, setting in enumerate(made.settings):
        same = [t for t in tables.flat[k] if (book[t] == book[setting]).all()]
        out.append(same[0])
    return out


def chance_of(book: np.ndarray, made: pl.Plant, ctx: sc.Context, latin: models.Latin) -> float:
    """The measure under random substitutions and the true settings: how much it gives away."""
    tables = sg.Tables.of(ctx.universe, book, ctx.page)
    settings = true_tables(tables, book, made)
    rng = np.random.default_rng(made.written)
    values = []
    for _ in range(CHANCE_DRAWS):
        key = rng.permutation(np.argsort(-latin.uni)[: rd.LETTERS])
        values.append(
            pl.up_to_duplicates(key, tables.read(key, settings, latin, "language"), made, book)["up_to_duplicates"]
        )
    return float(np.mean(values))


def verdict_of(row: dict) -> str:
    """stable, or why not: `limit` when the worst start scores above the key next to the truth, else `search`."""
    runs = row["runs"]
    worst = min(runs, key=lambda r: r["up_to_duplicates"])
    if worst["up_to_duplicates"] >= STABLE:
        return "stable"
    if row["ceiling"]["near"] < STABLE:
        return "ceiling"
    fit = worst["fit"]
    return "limit" if fit is not None and fit > row["ceiling"]["fit"] else "search"


def print_row(row: dict) -> None:
    draw = row["draw"]
    label = draw.kind + ("+slips" if draw.slips else "") + ("+strict" if draw.gap == "setting" else "")
    head = f"{label:17s} {draw.seed:4d} {row['program']:26s}"
    if row.get("no_draw"):
        print(f"{head} no valid draw: {row['no_draw']}", flush=True)
        return
    cells = " ".join(f"{r['up_to_duplicates']:.3f} ({r['exact']:.3f}; {sum(r['off'])})" for r in row["runs"])
    print(
        f"{head} pieces {row['pieces']!s:12s} left {row['left']:5.3f} chance {row['chance']:5.3f} | "
        f"true {row['ceiling']['true']:5.3f} near {row['ceiling']['near']:5.3f} | starts, up to duplicates (exact; "
        f"settings off): {cells} | {verdict_of(row)}",
        flush=True,
    )


def print_summary(rows: list[dict]) -> None:
    done = [row for row in rows if not row.get("no_draw")]
    counts: dict[str, int] = {}
    for row in done:
        counts[verdict_of(row)] = counts.get(verdict_of(row), 0) + 1
    seconds = [r["seconds"] for row in done for r in row["runs"]]
    print(
        f"\nverdicts: {counts}; no valid draw: {len(rows) - len(done)}; a straightening {np.mean(seconds):.0f} s mean, "
        f"{max(seconds):.0f} s at most (one x86 core)"
    )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
