"""
The e / i step and the scribe's tolerance against the straightener (reserve.py's measure, the same code): does a text
written with a state of e / i read, does a reader with the step's freedom or with the tolerance let a false key through
more easily, and does the tolerance read a plant with the scribe's slips? No claim about the manuscript.

Plants    the gate's program (q1+next2+thread4+item) on favourable draws, clean and with the scribe's slips (practical.py:
          4 % of the words one local error, F 0.1 foreign units); a program of ring 1 (where okey / okeey stand) with an
          e / i step by a state (ei_step.write).
Readers   `exact` the program's book, read exactly (the default); `tolerance` the same with reading.SCRIBE_TOLERANCE (a
          piece one unit off, in or out at 8 bits, e and i never); `free <variation>` the book with the variation's
          columns read as free choices of a place (as a book of cuts: the straightener sees the variants, not the state);
          `state <step>`: free for the key, the final reading by the state's own program (ei_step.read).
Measure   per plant and reader: the true key's letters back (up to duplicates / exactly) and V; the key found by
          straighten, its letters back and V; reserve = V(true) - V(found) (negative: a false key beats the truth); the
          gain over the pieces dealt among the words (the null of scoring.py) by the same reader.
Prediction (before the run): the tolerance reads the slips' words that one unit spoils but not those with two or more
          foreign units, and narrows the reserve on clean text; the free variants narrow it too; a step plant read without
          its step loses the varied words.

Run from data/: PYTHONPATH=../scripts python3 ../scripts/bruteforcers/short_programs/ei_practical.py --workers 3 > RESULT
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import multiprocessing

from box import sources
from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import short_programs as lamac

GATE = "q1+next2+thread4+item"
RING1 = "q1+find4+thread1+item"
SEEDS = (1, 2)
TEXT_STEP = 531
TEXT_ROOM = 6000
ERRORS = 0.04
FOREIGN = 0.1
JOBS = (
    *[(GATE, None, False, reader) for reader in ("exact", "tolerance", "free opposite@para:01", "free e+1@para:01")],
    *[(GATE, None, True, reader) for reader in ("exact", "tolerance")],
    *[(RING1, "opposite@word:01", False, reader) for reader in ("exact", "free opposite@word:01")],
    *[(RING1, "e+1@letter:01", False, reader) for reader in ("exact", "free e+1@letter:01")],
)

_WORKER: dict = {}


def init_worker() -> None:
    lines = rd.manuscript_lines()
    ctx = ei.context(rd.manuscript_sections(), lines)
    _WORKER.update(
        ctx=ctx, plain=pl.latin_letters(8000), latin=models.latin(), lines=lines, units=pl.UnitsOfPage.of(ctx.sections)
    )


def planted(name: str, step: str | None, slips: bool, seed: int) -> pl.Plant:
    ctx = _WORKER["ctx"]
    program = lamac.program_named(name)
    base = ctx.composer.codebook(program)
    text = _WORKER["plain"][(seed * TEXT_STEP) % TEXT_ROOM :]
    settings, permutation = pl.favourable_draw(base, text, seed)
    errors, foreign = (ERRORS, FOREIGN) if slips else (0.0, 0.0)
    shape = pl.lengths_of(ctx.sections, foreign)
    if step is None:
        return pl.write(
            ctx.universe,
            base,
            settings,
            shape,
            text,
            seed,
            errors,
            foreign,
            _WORKER["units"],
            permutation,
            None,
            _WORKER["lines"],
        )
    book = ei.book_of(ctx.wheel, ctx.composer, program, ei.step_named(step))
    made, _ = ei.write(
        ctx.universe,
        book,
        settings,
        shape,
        text,
        seed,
        None,
        ei.step_named(step),
        _WORKER["lines"],
        errors,
        foreign,
        _WORKER["units"],
        permutation,
    )
    return made


def run(job: tuple) -> dict:
    name, step, slips, reader, seed = job
    ctx = _WORKER["ctx"]
    latin = _WORKER["latin"]
    started = time.perf_counter()
    rd.TOLERANCE = rd.SCRIBE_TOLERANCE if reader == "tolerance" else None
    made = planted(name, step, slips, seed)
    plant = ctx.with_page(made.sections)
    program = lamac.program_named(name)
    if reader.startswith("free"):
        book = ei.book_of(ctx.wheel, ctx.composer, program, ei.step_named(reader.split()[1]))
        rd_reader = rd.Reader(cuts=True)
    else:
        book = ctx.composer.codebook(program)
        rd_reader = rd.Reader()
    tables = sg.Tables.of(plant.universe, book, plant.page, rd_reader)
    key = pl.true_key(made)
    chosen = []
    for k, s in enumerate(made.settings):
        same = next((t for t in tables.flat[k] if (book[t] == book[s]).all()), None)
        if same is None:
            tables.flat[k][s] = tables.read_one(s, tables.pages[k])
            same = s
        chosen.append(same)
    true_read = tables.read(key, chosen, latin, "language")
    true_back = pl.up_to_duplicates(key, true_read, made)
    got = sg.straighten(plant.universe, book, plant.page, seed, reader=rd_reader)
    found_back = pl.up_to_duplicates(got.solution.mapping, got.read, made)
    dealt = rd.page_of(
        plant.universe, rd.dealt_pieces(plant.sections, got.read.pieces, random.Random(seed)), lines=_WORKER["lines"]
    )
    null = sg.straighten(plant.universe, book, dealt, seed + 1, reader=rd_reader, **sg.QUICK)
    row = {
        "plant": f"{name}{' + ' + step if step else ''}{' + slips' if slips else ''}",
        "reader": reader,
        "seed": seed,
        "true": (
            round(true_back["up_to_duplicates"], 3),
            round(true_back["exact"], 3),
            round(true_read.words_read, 3),
            round(true_read.value, 1),
        ),
        "found": (
            round(found_back["up_to_duplicates"], 3),
            round(found_back["exact"], 3),
            round(got.read.words_read, 3),
            round(got.value, 1),
        ),
        "reserve": round(true_read.value - got.value, 1),
        "gain": round(got.value - (null.value if null else 0.0), 1),
        "seconds": round(time.perf_counter() - started),
    }
    if step is not None and reader.startswith("free"):
        variants = [
            ei.read(plant.universe, book[s : s + 1], one, None, ei.step_named(step)).read.words_read
            for s, one in zip(made.settings, plant.paragraph_pages())
        ]
        row["state_words_true_setting"] = [round(x, 3) for x in variants]
    rd.TOLERANCE = None
    return row


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--workers", type=int, default=3)
    args = p.parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    print(__doc__.split("Prediction")[1].split("Run from")[0].strip(), flush=True)
    print(
        "plant | reader | seed | true key: up/exact, words, V | found: up/exact, words, V | reserve V | gain over dealt | s",
        flush=True,
    )
    jobs = [(*job, seed) for seed in SEEDS for job in JOBS]
    with multiprocessing.Pool(args.workers, init_worker, maxtasksperchild=2) as pool:
        for row in pool.imap(run, jobs):
            extra = (
                f" | state reading under the true settings: words {row['state_words_true_setting']}"
                if "state_words_true_setting" in row
                else ""
            )
            print(
                f"{row['plant']} | {row['reader']} | {row['seed']} | {row['true'][0]:.3f}/{row['true'][1]:.3f}, {row['true'][2]:.2f}, {row['true'][3]:.1f} "
                f"| {row['found'][0]:.3f}/{row['found'][1]:.3f}, {row['found'][2]:.2f}, {row['found'][3]:.1f} | {row['reserve']:+.1f} | {row['gain']:+.1f} | {row['seconds']}{extra}",
                flush=True,
            )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
