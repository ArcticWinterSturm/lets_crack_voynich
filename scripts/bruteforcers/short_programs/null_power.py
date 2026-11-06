"""
Does the floor's own criterion see the true program on a page that looks like the manuscript?

Question  The waves 1 to 4 picked candidates by the gain of a program's reading over its nulls (gain_words = V - V(words),
          gain_order = V - V(dealt), the atoms null beside them), and every wave found the manuscript's gains inside the
          spread of noise, the atoms dealt among the words reading as many words as the text. The practical test checked
          readability by the rank on V, never these gains. Here the true program goes through score_program, the very
          code of the waves, on plants of f58r's shape: favourable and valid draws, clean and with the scribe's slips;
          and the same program over the manuscript beside them.
Measure   per plant the record of scoring.score_program: V of the text and of the nulls atoms / dealt / words, words read
          of the text and of the atoms, gain_words, gain_order. Words read text - atoms is the fit of the words to the
          program (key-free in spirit: the atoms keep the paragraph's inventory and lose the words).
Null      the three nulls of score_program, the same code and freedom as in the waves.
Control   this is a control of the measure, not of the manuscript: what the true program scores where it is true.
Merges    the 17 classes of the plain text (latin17), as the waves.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/null_power.py --workers 2 > results/<dir>/null_power_run.txt
"""

from __future__ import annotations

import json
import time
import argparse
import multiprocessing
from dataclasses import dataclass

from box import sources
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import practical as pr
from bruteforcers.short_programs import short_programs as lamac

PROGRAMS = ("q1+next2+thread4+item", "q1+opposite+find4+thread1+item")
SEEDS = {"favourable": (1, 2), "valid": (11, 12)}
PREDICTION = """\
Favourable clean: gain_words and gain_order far above anything on the manuscript (thousands of bits), text reads many
  more words than the atoms.
Valid with slips (4 % slips, F 0.1): the gains shrink but stay above the manuscript's candidates (+150 to +490 bits in
  wave 4), the text still reads more words than the atoms.
If valid with slips sits where the manuscript sits (gains near zero, atoms read as much as the text), the waves could
  not have seen a true program in the regime the manuscript most likely lives in."""

_WORKER: dict = {}


@dataclass(frozen=True)
class Case:
    program: str
    draw: str
    seed: int
    slips: bool


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    print(PREDICTION, flush=True)
    programs = args.programs.split(",")
    cases = [] if args.slips_only else [Case(p, "manuscript", 0, False) for p in programs]
    cases += [
        Case(p, draw, seed + (40 if slips else 0), slips)
        for p in programs
        for draw, seeds in SEEDS.items()
        for seed in seeds
        for slips in ((True,) if args.slips_only else (False, True))
    ]
    print(
        f"{len(cases)} cases, {args.workers} workers, foreign share with slips {args.foreign}, cuts {args.cuts}\n",
        flush=True,
    )
    with multiprocessing.Pool(args.workers, initializer=init_worker, initargs=(args.foreign, args.cuts)) as pool:
        for row in pool.imap_unordered(run_case, cases):
            print(json.dumps(row | {"foreign": args.foreign if row["slips"] else 0.0, "cuts": args.cuts}), flush=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--foreign", type=float, default=pr.FOREIGN, help="share of foreign pieces in the plants with slips")
    p.add_argument("--programs", default=",".join(PROGRAMS), help="the true programs of the plants, comma separated")
    p.add_argument("--slips-only", action="store_true", help="only the plants with slips, no manuscript")
    p.add_argument(
        "--cuts",
        choices=("thread", "free"),
        default=None,
        help="the plant writes a letter as a segment of the item drawn at every occurrence, read through the same cuts",
    )
    return p.parse_args()


def init_worker(foreign: float, cuts: str | None = None) -> None:
    pr.init_worker()
    pr.FOREIGN = foreign
    _WORKER.update(pr._WORKER)
    _WORKER["cuts"] = cuts


def run_case(case: Case) -> dict:
    """The record of score_program for one plant (or the manuscript), cut to the numbers that decide."""
    started = time.perf_counter()
    ctx = _WORKER["ctx"]
    cuts = _WORKER["cuts"]
    program = lamac.program_named(case.program)
    row: dict = {"program": case.program, "draw": case.draw, "seed": case.seed, "slips": case.slips}
    if case.draw != "manuscript":
        try:
            _, made = pr.make_plant(pr.Case("power", case.draw, case.program, case.seed, case.slips, cuts, cuts))
        except ValueError as e:
            return row | {"no_draw": str(e)}

        ctx = ctx.with_page(made.sections, cuts)
        row["written"] = made.written
    elif cuts:
        ctx = ctx.with_page(ctx.sections, cuts)
    record, _ = sc.score_program(ctx, program)
    return row | numbers_of(record) | {"seconds": round(time.perf_counter() - started)}


def numbers_of(record: dict) -> dict:
    def part(name: str) -> dict:
        got = record[name]
        return {"V": got.get("V"), "words": got.get("words_read")}

    return {
        "dropped": record["dropped"],
        "text": part("text"),
        "atoms": part("atoms"),
        "dealt": part("dealt"),
        "words": part("words"),
        "gain_words": record["gain_words"],
        "gain_order": record["gain_order"],
        "gain_c_atoms": record["gain_c_atoms"],
    }


if __name__ == "__main__":
    main()
