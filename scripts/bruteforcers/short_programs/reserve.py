"""
How much the freedom of a reader costs (RemoteFox 3 Nov 2026 on the cuts: "co když to bylo z tohohle slova. co když z tohohle";
the risk is that with more ways through a word anything can be read). No claim about the manuscript.

Question  How does the margin of the true key over the key found change with the reader: whole items, one fixed cut
          (before / after the thread), every cut through the thread, every cut of the item hit? How many false programs of
          the space read as well as the truth?
Measure   `reserve`: V (best path) and the sum over all paths (straighten.path_sum) under the true key minus under the key
          found; negative = a false key beats the truth and no search can fix that. Beside it the letters back. Gain over the
          pieces dealt among the words (the null of scoring.py), by the same reader. `false`: on a plant, a random sample of
          the whole space: the share of programs whose flat reading reaches WORDS_NEAR of the true program's words; on
          those the quick straightener: the share with V at or above the true program's.
Null      the pieces dealt, same reader. Control: whole items through every reader must still read (unit test of the path).
Merges    nothing beyond latin17's classes.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/reserve.py reserve > results/2026-11-03_short_programs_walks/reserve_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/reserve.py false > results/2026-11-03_short_programs_walks/false_programs_run.txt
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
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import short_programs as lamac

PROGRAM = "q1+next2+thread4+item"
READERS = (None, "before", "after", "thread", "free")
PLANT_CUTS = (None, "before", "after")
SEEDS = (1, 2)
TEXT_STEP = 531
TEXT_ROOM = 6000
WORDS_NEAR = 0.9
SAMPLE = 240
QUICK_NEAR = 16
FALSE_PLANTS = (("q1+next2+thread4+item", 1), ("next.letter+find4+item", 11), ("next.word+find4+item", 13))

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    if args.command == "reserve":
        run_reserve(args.workers)
    else:
        run_false(args.workers)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("reserve", "false"))
    p.add_argument("--workers", type=int, default=4)
    return p.parse_args()


def init_worker() -> None:
    lines = rd.manuscript_lines()
    ctx = sc.Context.of(rd.manuscript_sections(), lines=lines, all_cuts=True)
    _WORKER.update(ctx=ctx, plain=pl.latin_letters(8000), latin=models.latin(), lines=lines)


def run_reserve(workers: int) -> None:
    jobs = [(cut, reader, seed) for seed in SEEDS for cut in PLANT_CUTS for reader in READERS if allowed(cut, reader)]
    print(
        "plant cut | reader | seed | true key back (up to dup/exact), V, sum | found back, V, sum | reserve V, sum | gain over dealt | seconds",
        flush=True,
    )
    with multiprocessing.Pool(workers, init_worker) as pool:
        for row in pool.imap(reserve_of, jobs):
            print(row, flush=True)


def allowed(cut: str | None, reader: str | None) -> bool:
    """A reader that holds what the plant wrote; `before` cannot read `after`."""
    return reader != ("after" if cut == "before" else "before" if cut == "after" else "") and (
        cut is None or reader is not None
    )


def reserve_of(job: tuple) -> str:
    cut, reader, seed = job
    ctx = _WORKER["ctx"]
    latin = _WORKER["latin"]
    program = lamac.program_named(PROGRAM)
    write_book = ctx.composer.cut_book(program, cut) if cut else ctx.composer.codebook(program)
    text = _WORKER["plain"][(seed * TEXT_STEP) % TEXT_ROOM :]
    settings, permutation = pl.favourable_draw(write_book, text, seed)
    made = pl.write(
        ctx.universe,
        write_book,
        settings,
        pl.lengths_of(ctx.sections),
        text,
        seed,
        permutation=permutation,
        lines=_WORKER["lines"],
    )
    plant = ctx.with_page(made.sections, reader)
    book = plant.book(program)
    rd_reader = plant.reader(program)
    tables = sg.Tables.of(plant.universe, book, plant.page, rd_reader)
    key = pl.true_key(made)
    chosen = [next(t for t in tables.flat[k] if (book[t] == book[s]).all()) for k, s in enumerate(settings)]
    true_read = tables.read(key, chosen, latin, "language")
    true_back = pl.up_to_duplicates(key, true_read, made)
    true_sum = sg.path_sum(tables, key, chosen, latin)

    started = time.perf_counter()
    got = sg.straighten(plant.universe, book, plant.page, seed, reader=rd_reader)
    seconds = time.perf_counter() - started
    found_back = pl.up_to_duplicates(got.solution.mapping, got.read, made)
    found_sum = sg.path_sum(tables, got.solution.mapping, got.settings, latin)
    dealt = rd.page_of(
        plant.universe, rd.dealt_pieces(plant.sections, got.read.pieces, random.Random(seed)), lines=_WORKER["lines"]
    )
    null = sg.straighten(plant.universe, book, dealt, seed + 1, reader=rd_reader, **sg.QUICK)
    gain = got.value - null.value
    return (
        f"{str(cut):7s} | {str(reader):7s} | {seed} | {true_back['up_to_duplicates']:.3f}/{true_back['exact']:.3f} V {true_read.value:8.1f} sum {true_sum:8.1f} | "
        f"{found_back['up_to_duplicates']:.3f}/{found_back['exact']:.3f} V {got.value:8.1f} sum {found_sum:8.1f} | "
        f"{true_read.value - got.value:+7.1f} {true_sum - found_sum:+7.1f} | {gain:+7.1f} | {seconds:.0f}"
    )


def run_false(workers: int) -> None:
    print(
        f"sample of {SAMPLE} programs of the whole space per plant; near: flat words >= {WORDS_NEAR} of the true program's",
        flush=True,
    )
    with multiprocessing.Pool(workers, init_worker) as pool:
        for name, seed in FALSE_PLANTS:
            for row in false_rows(pool, name, seed):
                print(row, flush=True)


def false_rows(pool, name: str, seed: int) -> list[str]:
    ctx = sc.Context.of(rd.manuscript_sections(), lines=rd.manuscript_lines())
    plain = pl.latin_letters(8000)[(seed * TEXT_STEP) % TEXT_ROOM :]
    program = lamac.program_named(name)
    book = ctx.composer.codebook(program)
    choose = pl.favourable_draw if program.walk is None else pl.valid_draw
    settings, permutation = choose(book, plain, seed, program.walk)
    rng = random.Random(seed)
    bases = lamac.wave_bases()
    walks = st.walks()
    sample = [lamac.walk_program(rng.choice(walks).name, rng.choice(bases)).name for _ in range(SAMPLE)]
    payload = [(name, seed, other) for other in [name] + sample]
    rows = pool.map(flat_words, payload, chunksize=4)
    truth = rows[0]
    near = [r for r in rows[1:] if r[1] >= WORDS_NEAR * truth[1]]
    quick = pool.map(
        quick_value, [(name, seed, r[0]) for r in [truth] + sorted(near, key=lambda r: -r[1])[:QUICK_NEAR]]
    )
    above = sum(q[1] is not None and q[1] >= quick[0][1] for q in quick[1:])
    size = len(bases) * len(walks)
    expected_near = size * len(near) / SAMPLE
    tried = max(1, len(quick) - 1)
    return [
        f"{name} seed {seed}: true words {truth[1]:.3f}, V quick {quick[0][1]:.1f}; near {len(near)} of {SAMPLE}; of {tried} straightened with V >= true: {above}",
        f"  whole space {size} programs: about {expected_near:.0f} near, about {expected_near * above / tried:.0f} above the truth by V",
        "  " + ", ".join(f"{q[0]} {q[1]:.0f}" for q in sorted(quick[1:], key=lambda q: -(q[1] or -1e9))[:5]),
    ]


def plant_context(name: str, seed: int) -> sc.Context:
    ctx = _WORKER["ctx"]
    plain = _WORKER["plain"][(seed * TEXT_STEP) % TEXT_ROOM :]
    program = lamac.program_named(name)
    book = ctx.composer.codebook(program)
    choose = pl.favourable_draw if program.walk is None else pl.valid_draw
    settings, permutation = choose(book, plain, seed, program.walk)
    made = pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        plain,
        seed,
        permutation=permutation,
        walk=program.walk,
        lines=_WORKER["lines"],
    )
    return ctx.with_page(made.sections)


def flat_words(job: tuple) -> tuple[str, float]:
    name, seed, other = job
    plant = _WORKER.setdefault(("plant", name, seed), plant_context(name, seed))
    program = lamac.program_named(other)
    tables = sg.Tables.of(plant.universe, plant.book(program), plant.page, plant.reader(program))
    read = sum(
        sum(w is not None for w in tables.flat[k][leading[0]].reading.sections[0])
        for k, leading in enumerate(tables.candidates)
        if leading
    )
    return other, read / sum(len(words) for words in plant.page.words)


def quick_value(job: tuple) -> tuple[str, float | None]:
    name, seed, other = job
    plant = _WORKER.setdefault(("plant", name, seed), plant_context(name, seed))
    program = lamac.program_named(other)
    got = sg.straighten(plant.universe, plant.book(program), plant.page, seed, reader=plant.reader(program), **sg.QUICK)
    return other, None if got is None else got.value


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
