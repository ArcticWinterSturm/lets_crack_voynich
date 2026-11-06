"""
Does any program of a span family read a page of the manuscript better than the same atoms dealt among its words?

Question  The span between two threads (spans.py) passed its control on plants (spans_check.py). On f58r or f66r
          (his reading where there is one, box.sources): which programs of the family read the words better than
          the paragraph's atoms dealt among them, and is the best of them outside the family's own spread?
Measure   stage 1, every program: the strict flat reading (straighten.Tables, per paragraph its best table, no
          language) of the page and of its atoms: flat dW = words read - words read of the atoms. Stage 2, the
          TOP programs by flat dW and RANDOM others: scoring.score_program as in the control, dV and dW over atoms.
          The best is read against the family: z by median / MAD of flat dW over the programs that read anything,
          and against the family null: the same stage 1 with a second deal of the atoms as the text (null dW), the
          best of the family on the null beside the best on the page, the same number of programs.
          Beside it the babble of the page (neighbouring words the same, one unit apart; spans_check.babble_of).
Null      the atoms null (the same code and freedom) inside every number, `--null positional` the atoms dealt only
          within their place in the word (first, middle, last, only; reading.positional_dealt): a span's last letter
          writes a tail, so what a free deal does to the words' ends must not count; the family as the spread.
          `--plant` reads the control's plant (valid draw, 4 % slips) instead of the page: the null's check.
Control   spans_check.py (arc_one: the true program dW +0.34 over atoms, the false ones near 0).
Merges    nothing beyond the wheel's units; a word with several spellings is read in all of them.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/spans_page.py --page f58r --output arc_one > results/<dir>/spans_page_f58r_run.txt
"""

from __future__ import annotations

import json
import time
import random
import argparse
import multiprocessing

import numpy as np

from box import report
from box import sources
from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import spans_check as chk

TOP = 6
RANDOM = 3
LATIN_WORDS = 40
SEED = 5807
PLANT_SEED = 11
NULLS = {"atoms": rd.dealt_words, "positional": rd.positional_dealt}

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(args.page)), flush=True)
    config = (args.page, args.output, args.null, args.plant)
    init_worker(config)
    if args.latin:
        for name in args.latin.split(","):
            print_latin(name)
        return

    family = _WORKER["family"]
    if args.sample:
        others = [name for name in family if name != args.plant]
        family = ([args.plant] if args.plant else []) + random.Random(SEED).sample(others, args.sample)
    ctx = _WORKER["ctx"]
    print(
        f"page {args.page}{' as a plant of ' + args.plant if args.plant else ''}, axis {args.output}, null {args.null}, "
        f"{len(family)} programs of the family's {len(_WORKER['family'])}",
        flush=True,
    )
    if args.plant:
        print(f"plant: lost per paragraph {_WORKER['lost']}, F 0, slips {chk.ERRORS}", flush=True)
    print(f"babble of the page: {json.dumps(chk.babble_of(ctx.sections))}\n", flush=True)

    progress = report.Progress(report.job_name(), total=len(family), part="flat", unit="program")
    flat = []
    with multiprocessing.Pool(args.workers, initializer=init_worker, initargs=(config,)) as pool:
        for row in pool.imap_unordered(flat_row, family):
            flat.append(row)
            print(json.dumps(row), flush=True)
            progress.advance(1, row["program"])
        print_spread(flat)
        ranked = sorted(flat, key=lambda r: -r["flat_dW"])
        rest = [r["program"] for r in ranked[args.top :]]
        chosen = [r["program"] for r in ranked[: args.top]]
        chosen += random.Random(SEED).sample(rest, min(args.random, len(rest)))
        progress.expect(len(chosen))
        for row in pool.imap_unordered(full_row, chosen):
            print(json.dumps(row), flush=True)
            progress.advance(1, row["program"])
    progress.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--page", default="f58r")
    p.add_argument("--output", choices=st.SPANS, default="arc_one")
    p.add_argument("--top", type=int, default=TOP)
    p.add_argument("--random", type=int, default=RANDOM)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--latin", default="", help="only these programs: their numbers and paragraph 1 in Latin")
    p.add_argument("--null", choices=NULLS, default="atoms", help="atoms dealt among the words, or within their place")
    p.add_argument("--plant", default="", help="a true program: read its plant (valid draw, slips) instead of the page")
    p.add_argument("--sample", type=int, default=0, help="only this many programs of the family (and the plant's)")
    return p.parse_args()


def print_latin(name: str) -> None:
    """A program's numbers, its key and the first LATIN_WORDS words of paragraph 1: Latin over the wheel's pieces."""
    ctx = _WORKER["ctx"]
    program = chk.program_named(name)
    record, stage = sc.score_program(ctx, sp.SpanProgram(program), ctx.composer.span_book(program))
    print(json.dumps(chk.numbers_of_record(record) | {"settings": record["text"].get("settings")}), flush=True)
    if stage.got is None:
        print(f"{name}: nothing read\n", flush=True)
        return
    mapping = stage.got.solution.mapping
    print(f"{name}  sign -> letter: " + " ".join(f"{s}:{models.LATIN[x]}" for s, x in zip(ctx.wheel.row, mapping)))
    latin, wheel = [], []
    for chains, places, pieces in list(zip(ctx.sections[0], stage.got.reading.sections[0], stage.got.read.pieces[0]))[
        :LATIN_WORDS
    ]:
        if places is None:
            latin.append("-")
            wheel.append("".join(x for unit in chains[0] for x in unit[0][0]))
            continue
        latin.append("".join(models.LATIN[mapping[x]] for x in places))
        wheel.append(".".join("".join(piece) for piece in pieces))
    print("  latin: " + " ".join(latin))
    print("  wheel: " + " ".join(wheel) + "\n", flush=True)


def init_worker(config: tuple[str, str, str, str]) -> None:
    """config: page, axis, null (NULLS), the true program of a plant read instead of the page ('' none)."""
    if _WORKER.get("key") == config:
        return
    page, output, null, plant = config
    wheel = st.Wheel()
    wheel.add_spans()
    lines = rd.manuscript_lines(page)
    ctx = sc.Context.of(rd.manuscript_sections(page), wheel=wheel, lines=lines)
    if plant:
        made = plant_of(ctx, output, plant)
        ctx = ctx.with_page(made.plant.sections)
        _WORKER["lost"] = [round(x, 3) for x in made.lost]
    deal = NULLS[null]
    rng = random.Random(SEED)
    atoms = rd.page_of(ctx.universe, [deal(s, rng) for s in ctx.sections], lines=lines)
    second = rd.page_of(ctx.universe, [deal(s, rng) for s in ctx.sections], lines=lines)
    _WORKER.update(
        key=config,
        ctx=ctx,
        atoms=atoms,
        second=second,
        family=[p.name for p in sp.family(ctx.composer, output)],
    )


def plant_of(ctx: sc.Context, output: str, name: str) -> sp.SpanPlant:
    """The control's realistic plant: the valid draw PLANT_SEED, the scribe's slips, no filler (spans_check.py)."""
    program = chk.program_named(name)
    book = ctx.composer.span_book(program)
    shape = pl.lengths_of(ctx.sections)
    text = pl.latin_letters(8000)[(PLANT_SEED * chk.TEXT_STEP) % chk.TEXT_ROOM :]
    settings, permutation, _ = sp.draw(ctx.universe, book, output, text, shape, PLANT_SEED, False)
    units = pl.UnitsOfPage.of(ctx.sections)
    return sp.write(ctx.universe, book, output, settings, shape, text, PLANT_SEED, permutation, chk.ERRORS, units)


def flat_row(name: str) -> dict:
    """Stage 1: the strict flat reading of the page and of its atoms, per paragraph its best table."""
    started = time.perf_counter()
    ctx = _WORKER["ctx"]
    program = chk.program_named(name)
    book = ctx.composer.span_book(program)
    reader = rd.Reader(sp.SpanWalk(program.output))
    text = words_read(sg.Tables.of(ctx.universe, book, ctx.page, reader))
    atoms = words_read(sg.Tables.of(ctx.universe, book, _WORKER["atoms"], reader))
    second = words_read(sg.Tables.of(ctx.universe, book, _WORKER["second"], reader))
    return {
        "program": name,
        "flat_words": round(text, 4),
        "flat_atoms": round(atoms, 4),
        "flat_dW": round(text - atoms, 4),
        "null_dW": round(second - atoms, 4),
        "seconds": round(time.perf_counter() - started, 1),
    }


def words_read(tables: sg.Tables) -> float:
    """The share of the page's words its paragraphs' best flat tables read."""
    read = total = 0
    for reads, candidates in zip(tables.flat, tables.candidates):
        if not candidates:
            continue
        words = reads[candidates[0]].reading.sections[0]
        read += sum(w is not None for w in words)
        total += len(words)
    return read / max(1, total)


def full_row(name: str) -> dict:
    """Stage 2: the program through score_program, dV and dW over the atoms as in the control."""
    started = time.perf_counter()
    row = chk.numbers_of(_WORKER["ctx"], chk.program_named(name))
    return row | {"stage": "full", "seconds": round(time.perf_counter() - started)}


def print_spread(rows: list[dict]) -> None:
    """The family's flat dW: median, MAD, the best with its z."""
    alive = np.array([r["flat_dW"] for r in rows if r["flat_words"] > 0])
    if not len(alive):
        print("\nno program reads a word\n", flush=True)
        return
    median = float(np.median(alive))
    mad = float(np.median(np.abs(alive - median))) or 1e-9
    best = max(rows, key=lambda r: r["flat_dW"])
    null_best = max(rows, key=lambda r: r["null_dW"])
    z = (best["flat_dW"] - median) / (1.4826 * mad)
    print(
        f"\nflat dW over {len(alive)} programs that read: median {median:+.4f}, MAD {mad:.4f}, "
        f"p90 {np.percentile(alive, 90):+.4f}, max {alive.max():+.4f} ({best['program']}, z {z:+.1f}); "
        f"family null: best null dW {null_best['null_dW']:+.4f} ({null_best['program']})\n",
        flush=True,
    )


if __name__ == "__main__":
    main()
