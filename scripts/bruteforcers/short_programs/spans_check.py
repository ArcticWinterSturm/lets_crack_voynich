"""
Does the measure of I281 find a true span program on a plant it wrote, above the false programs of its family?

Question  The span between two threads (spans.py, steps.Composer.span_book): a letter is the run of the output ring
          between its thread and the next letter's thread, 1 to 10 signs, no filler (`arc_*` the shorter way, the main
          axis; `span_*` clockwise only, which the manuscript rules out: a word without a loss would be one run of the
          ring). Before the manuscript: on a plant written by a true program (f58r's word lengths, Latin in 17 classes,
          no paragraph losing more than 0.2 of its letters, clean and with 4 % scribe's slips, no foreign pieces), does
          the true program read its text better than the atoms dealt among the words, and better than the other
          programs of its family read the same text?
Measure   scoring.score_program, the waves' code, the book read strictly (spans.SpanWalk: a letter writes the span to
          the letter it promises, the next one must be that letter): dV = V(text) - V(atoms), dW = words_read(text) -
          words_read(atoms) (I281), gain_words = V(text) - V(words) beside; where the atoms read fewer letters than
          the straightener's floor (50) they have no V: dW is then against 0 words and marked `atoms_below`, dV is
          empty. Beside it the babble of the plant (the agent
          of the wheel 6 Nov 2026: the shorter way copies one arc twice for A B A): the share of neighbouring words that
          are the same, and that differ by one unit.
Null      the atoms null (the paragraph's atoms dealt among its words) and the words null inside each record, by the
          same code and freedom; the false programs of the family (spans.family, the same axis) on the same plant.
Control   this is the control; it reads no manuscript (f58r gives only the word lengths and the units of the slips).
Merges    the 17 classes of the plain text (latin17); the wheel's signs as units.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/spans_check.py --output arc_one > results/<dir>/spans_check_run.txt
"""

from __future__ import annotations

import json
import time
import random
import argparse
import multiprocessing
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc

ERRORS = 0.04
TEXT_STEP = 531
TEXT_ROOM = 6000
DRAWS = (("favourable", 1), ("valid", 11))
SEED_LOSS = 0
LOSS_TRIOS = 3
LOSS_ANNEAL = 1500
PREDICTION = """\
Prediction (written before the run):
  The true program reads clearly more words than the atoms (dW +0.25 or more, the band of I281) and is first by dW and
  dV among the programs of its family on every plant; with 4 % slips dW shrinks but stays first. The false programs sit
  near dW 0: under the strict reading a span must end where the next letter's thread is, which a wrong program meets
  only by chance. If the true program does not stand out, the reading or the measure is broken (a tool, not the idea)."""


@dataclass(frozen=True)
class Case:
    program: str
    draw: str
    seed: int
    slips: bool


_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    if args.loss:
        print_losses(args.loss.split(","))
        return
    print(PREDICTION + "\n", flush=True)
    init_worker(args.output)
    programs = args.programs.split(",") if args.programs else default_programs(args.output)
    cases = [
        Case(p, draw, seed + k, slips)
        for p in programs
        for draw, seed in DRAWS
        for k in range(args.seeds)
        for slips in (False, True)
    ]
    print(
        f"axis {args.output}, family {len(_WORKER['family'])} programs, true programs {programs}, "
        f"{len(cases)} plants, {args.false} false programs a plant\n",
        flush=True,
    )
    progress = report.Progress(report.job_name(), total=len(cases), part="plants", unit="plant")
    with multiprocessing.Pool(args.workers, initializer=init_worker, initargs=(args.output,)) as pool:
        for row in pool.imap_unordered(run_case, [(case, args.output, args.false) for case in cases]):
            print(json.dumps(row), flush=True)
            progress.advance(1, row["program"])
    progress.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--output", choices=st.SPANS, default="arc_one")
    p.add_argument("--programs", default="", help="true programs, comma separated; default two of the family")
    p.add_argument("--seeds", type=int, default=1, help="seeds per kind of draw")
    p.add_argument("--false", type=int, default=8, help="false programs of the family read on every plant")
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--loss", default="", help="only the letters lost: per axis (comma separated) the best draws")
    return p.parse_args()


def print_losses(outputs: list[str]) -> None:
    """
    Before any plant: per axis the bigrams of the plain text whose span cannot be written, the substitution annealed
    on three random tables of every program of the family (an upper bound, a word's last letter takes its tail), and
    for the five best programs the worst paragraph's loss of a favourable draw written on f58r's word lengths.
    """
    rng = np.random.default_rng(SEED_LOSS)
    for output in outputs:
        init_worker(output)
        ctx = _WORKER["ctx"]
        shares = sp.pair_shares(_WORKER["plain"])
        shape = pl.lengths_of(ctx.sections)
        rows = []
        for k, name in enumerate(_WORKER["family"]):
            book = ctx.composer.span_book(program_named(name))
            alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
            tables = list({book[s].tobytes(): s for s in alive}.values())
            best = 1.0
            for _ in range(LOSS_TRIOS):
                trio = random.Random(k).sample(tables, 3)
                misses = [(book[s, :, : st.NP] < 0).astype(float) for s in trio]
                permutation = sp.anneal_permutation(misses, shares, rng, LOSS_ANNEAL)
                best = min(best, float(np.mean([sp.estimated_loss(m, shares, permutation) for m in misses])))
            rows.append((best, name))
        rows.sort()
        estimates = np.array([r[0] for r in rows])
        print(
            f"{output}: family {len(rows)}, bigrams not writable (estimate) min {estimates.min():.3f}, "
            f"p10 {np.percentile(estimates, 10):.3f}, median {np.median(estimates):.3f}",
            flush=True,
        )
        for estimate, name in rows[:5]:
            book = ctx.composer.span_book(program_named(name))
            try:
                _, _, worst = sp.draw(ctx.universe, book, output, _WORKER["plain"], shape, 1, True)
                got = f"favourable draw, worst paragraph {worst:.3f}"
            except ValueError as e:
                got = str(e)
            print(f"  {name:40} estimate {estimate:.3f}  {got}", flush=True)


def default_programs(output: str) -> list[str]:
    return [f"q3+thread4+{output}", f"q1+opposite+thread4+{output}"]


def init_worker(output: str) -> None:
    if _WORKER.get("output") == output:
        return
    wheel = st.Wheel()
    wheel.add_spans()
    lines = rd.manuscript_lines()
    ctx = sc.Context.of(rd.manuscript_sections(), wheel=wheel, lines=lines)
    _WORKER.update(
        output=output,
        ctx=ctx,
        plain=pl.latin_letters(8000),
        units=pl.UnitsOfPage.of(ctx.sections),
        family=[p.name for p in sp.family(ctx.composer, output)],
    )


def run_case(job: tuple[Case, str, int]) -> dict:
    """One plant: the true program and the false ones of its family scored on it."""
    case, output, n_false = job
    started = time.perf_counter()
    ctx = _WORKER["ctx"]
    program = program_named(case.program)
    book = ctx.composer.span_book(program)
    text = _WORKER["plain"][(case.seed * TEXT_STEP) % TEXT_ROOM :]
    shape = pl.lengths_of(ctx.sections)
    row: dict = {"program": case.program, "draw": case.draw, "seed": case.seed, "slips": case.slips}
    try:
        settings, permutation, _ = sp.draw(
            ctx.universe, book, output, text, shape, case.seed, case.draw == "favourable"
        )
    except ValueError as e:
        return row | {"no_draw": str(e)}

    made = sp.write(
        ctx.universe,
        book,
        output,
        settings,
        shape,
        text,
        case.seed,
        permutation,
        ERRORS if case.slips else 0.0,
        _WORKER["units"],
    )
    on_plant = ctx.with_page(made.plant.sections)
    row |= {
        "settings": settings,
        "lost": [round(x, 3) for x in made.lost],
        "written": made.plant.written,
        "babble": babble_of(made.plant.sections),
    }
    row["true"] = numbers_of(on_plant, program)
    others = [name for name in _WORKER["family"] if name != case.program]
    chosen = random.Random(case.seed).sample(others, min(n_false, len(others)))
    row["false"] = [numbers_of(on_plant, program_named(name)) for name in chosen]
    row |= verdict_of(row["true"], row["false"])
    row["seconds"] = round(time.perf_counter() - started)
    return row


def program_named(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def numbers_of(ctx: sc.Context, program: st.Program) -> dict:
    """The numbers of a score_program record that decide: dV, dW over atoms, gain_words, and what was read."""
    record, _ = sc.score_program(ctx, sp.SpanProgram(program), ctx.composer.span_book(program))
    return numbers_of_record(record)


def numbers_of_record(record: dict) -> dict:
    """numbers_of from a score_program record already made."""
    text, atoms = record["text"], record["atoms"]
    out = {
        "program": record["program"],
        "dropped": record["dropped"],
        "gain_words": record["gain_words"],
        "atoms_letters": atoms.get("letters"),
    }
    if text.get("V") is None:
        return out | {"dV": None, "dW": None, "words": None}
    if atoms.get("V") is None:
        return out | {"dV": None, "dW": round(text["words_read"], 3), "words": text["words_read"], "atoms_below": True}
    return out | {
        "dV": round(text["V"] - atoms["V"], 1),
        "dW": round(text["words_read"] - atoms["words_read"], 3),
        "words": text["words_read"],
        "atoms_words": atoms["words_read"],
    }


def verdict_of(true: dict, false: list[dict]) -> dict:
    """The true program's rank by dW and by dV among itself and the false ones (1 = first); None counts as last."""

    def rank(key: str) -> int:
        mine = true[key] if true[key] is not None else -np.inf
        return 1 + sum((row[key] if row[key] is not None else -np.inf) > mine for row in false)

    best_false = max((row["dW"] for row in false if row["dW"] is not None), default=None)
    return {"rank_dW": rank("dW"), "rank_dV": rank("dV"), "best_false_dW": best_false}


def babble_of(sections: list) -> dict:
    """Neighbouring words of a paragraph that are the same, or differ by one unit (its first spelling)."""
    pairs = same = near = 0
    for section in sections:
        words = [tuple(u[0][0] for u in word[0]) for word in section]
        for a, b in zip(words, words[1:]):
            pairs += 1
            same += a == b
            near += a != b and edits(a, b) == 1
    return {"same": round(same / max(1, pairs), 4), "one_unit": round(near / max(1, pairs), 4)}


def edits(a: tuple, b: tuple) -> int:
    """Levenshtein distance of two unit sequences."""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]


if __name__ == "__main__":
    main()
