"""
Does the measure of I281 see a word grammar A:B:Z where the text was written by one, and not where it was not?

Question  RemoteFox 6 Nov 2026: the letters of a word copied by different operations by their place in the word
          (word_grammar.py). Before the manuscript: on plants written by a true grammar (f58r's shape, no filler), does
          the true grammar read the text better than the atoms dealt among the words, clearly, and better than false
          grammars over the same steps; and does a grammar read no better than its atoms a text written without one?
Measure   scoring.score_program, the very code of the waves: per reader dW = words read of the text - of the atoms,
          dV = V(text) - V(atoms), and beside them against the words null (text - words dealt among their places).
Null      the atoms null inside score_program (the paragraph's atoms dealt among its words, the same program, the same
          freedom); the null plant: a text written by a plain program (one cut for every letter) read by grammars.
Control   this is the control (a unittest of the machinery, not a claim about the manuscript); the rule is written
          before the run (PREDICTION) and the verdict printed at the end.
Merges    the 17 classes of the plain text (latin17), as the waves; units as the wheel's.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/word_grammar_control.py --workers 2 > results/<dir>/word_grammar_control_run.txt
"""

from __future__ import annotations

import json
import time
import argparse
import multiprocessing
from dataclasses import dataclass

import numpy as np

from box import report
from box import control
from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import word_grammar as wg

TRUE_GRAMMARS = (
    "q1+abz:first1.r3:sign.r1:item.r4",
    "q2+opposite+abz:before.r3:first2.r4:after.r4",
)
FALSE_GRAMMARS = {
    TRUE_GRAMMARS[0]: (
        "q1+abz:item.r4:sign.r1:first1.r3",
        "q1+abz:first1.r3:item.r4:sign.r1",
        "q1+abz:first1.r1:sign.r1:item.r4",
        "q1+abz1z:first1.r3:sign.r1:item.r4",
        "q1+thread4+item",
    ),
    TRUE_GRAMMARS[1]: (
        "q2+opposite+abz:after.r4:first2.r4:before.r3",
        "q2+opposite+abz:before.r3:after.r4:first2.r4",
        "q2+opposite+abz:before.r4:first2.r4:after.r4",
        "q2+opposite+abz1z:before.r3:first2.r4:after.r4",
        "q2+opposite+thread4+after",
    ),
}
NULL_PLANTS = {
    "q1+thread4+item": ("q1+thread4+item", TRUE_GRAMMARS[0], "q1+abz:item.r4:item.r4:item.r4"),
    "q2+opposite+thread3+before": (
        "q2+opposite+thread3+before",
        TRUE_GRAMMARS[1],
        "q2+opposite+abz:before.r3:before.r3:before.r3",
    ),
}
DRAWS = (("favourable", 1), ("valid", 11))
TEXT_STEP = 531
TEXT_ROOM = 6000
ERRORS = 0.04
TRUTH_DW = 0.15
PREDICTION = f"""\
Prediction (written before the run):
- grammar plants, clean and with {ERRORS:.0%} scribe's slips, favourable and valid draws: the true grammar dW against
  the atoms >= +{TRUTH_DW} (I281's truth was +0.25 to +0.60) and dV > 0; it reads more words than every false grammar
  over the same steps and has the highest V among the readers of its plant.
- null plants (written by a plain program, no grammar): no grammar reaches dW >= +{TRUTH_DW} unless it writes the same
  book as the plain program (a grammar of three equal roles is the plain program itself and must read it).
Passes when every grammar plant holds and no null plant's grammar other than the equal-roles one does."""

_WORKER: dict = {}


@dataclass(frozen=True)
class Case:
    plant: str
    draw: str
    seed: int
    slips: bool
    readers: tuple[str, ...]


def main() -> None:
    args = parse_args()
    box = control.Control(
        "word_grammar_control",
        control.Rule(holds="plants_failed <= 0", checks=(), power=None, show=(), prediction=PREDICTION),
        lambda data, rng: {"plants_failed": 0.0},
        seed=sc.SEED,
        script=__file__,
    )
    print(box.header(sources.banner(sources.page(args.page))), flush=True)
    print(PREDICTION + "\n", flush=True)
    cases = cases_of(args.only_clean)
    if args.only:
        cases = [c for c in cases if case_key(c) in args.only.split(",")]
    progress = report.Progress(report.job_name(), total=sum(len(c.readers) for c in cases), part="plant")
    rows = []
    with multiprocessing.Pool(args.workers, init_worker, (args.page,)) as pool:
        for row in pool.imap_unordered(run_case, cases):
            rows.append(row)
            print_case(row)
            progress.advance(len(row["readers"]), row["plant"])
    progress.finish()
    print_verdict(rows)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--page", default=rd.PAGE)
    p.add_argument("--only-clean", action="store_true", help="no plants with slips (a quick probe)")
    p.add_argument(
        "--only", default="", help="cases by plant|draw|clean or slips, comma separated (a run cut in parts)"
    )
    return p.parse_args()


def cases_of(only_clean: bool) -> list[Case]:
    slips = (False,) if only_clean else (False, True)
    out = [
        Case(plant, draw, seed + (40 if slip else 0), slip, (plant,) + FALSE_GRAMMARS[plant])
        for plant in TRUE_GRAMMARS
        for draw, seed in DRAWS
        for slip in slips
    ]
    out += [Case(plant, "valid", 11, False, readers) for plant, readers in NULL_PLANTS.items()]
    return out


def case_key(case: Case) -> str:
    return f"{case.plant}|{case.draw}|{'slips' if case.slips else 'clean'}"


def init_worker(page: str) -> None:
    ctx = wg.context(page)
    _WORKER.update(ctx=ctx, plain=pl.latin_letters(8000), units=pl.UnitsOfPage.of(ctx.sections))


def run_case(case: Case) -> dict:
    """One plant and every reader of it through score_program."""
    started = time.perf_counter()
    ctx = _WORKER["ctx"]
    row: dict = {"plant": case.plant, "draw": case.draw, "seed": case.seed, "slips": case.slips, "readers": {}}
    try:
        made = make_plant(ctx, case)
    except ValueError as e:
        return row | {"no_draw": str(e)}

    row["written"], row["left_out"] = made.written, made.left_out
    row["letters_per_word"] = np.bincount([len(p) for s in made.truth for p in s]).tolist()
    plant_ctx = ctx.with_page(made.sections)
    for reader in case.readers:
        record, _ = sc.score_program(plant_ctx, wg.program_named(reader))
        row["readers"][reader] = numbers_of(record)
    row["seconds"] = round(time.perf_counter() - started)
    return row


def make_plant(ctx: wg.Context, case: Case) -> pl.Plant:
    program = wg.program_named(case.plant)
    book = ctx.book(program)
    text = _WORKER["plain"][(case.seed * TEXT_STEP) % TEXT_ROOM :]
    walk = program.walk if isinstance(program, wg.GrammarProgram) else None
    choose = pl.favourable_draw if case.draw == "favourable" else pl.valid_draw
    settings, permutation = choose(book, text, case.seed, walk)
    errors = ERRORS if case.slips else 0.0
    if walk is None:
        return pl.write(
            ctx.universe,
            book,
            settings,
            pl.lengths_of(ctx.sections),
            text,
            case.seed,
            errors,
            0.0,
            _WORKER["units"],
            permutation,
        )
    return wg.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        text,
        case.seed,
        errors,
        _WORKER["units"],
        permutation,
    )


def numbers_of(record: dict) -> dict:
    text, atoms, words = record["text"], record["atoms"], record["words"]
    return {
        "dropped": record["dropped"],
        "V": text.get("V"),
        "words": text.get("words_read"),
        "dW_atoms": difference(text.get("words_read"), atoms.get("words_read")),
        "dV_atoms": difference(text.get("V"), atoms.get("V")),
        "dW_words": difference(text.get("words_read"), words.get("words_read")),
        "dV_words": record["gain_words"],
    }


def difference(a: float | None, b: float | None) -> float | None:
    return None if a is None or b is None else round(a - b, 4)


def print_case(row: dict) -> None:
    print(json.dumps(row), flush=True)
    if "no_draw" in row:
        print(f"  {row['plant']} {row['draw']}: no draw ({row['no_draw']})\n", flush=True)
        return

    tag = "slips" if row["slips"] else "clean"
    print(
        f"  {row['plant']}  {row['draw']} {tag}  letters/word {row['letters_per_word']}  left out {row['left_out']}",
        flush=True,
    )
    for reader, got in row["readers"].items():
        print(
            f"    {reader:<52} V {fmt(got['V'], 1):>9}  words {fmt(got['words'], 3):>6}  dW {fmt(got['dW_atoms'], 3):>7}"
            f"  dV {fmt(got['dV_atoms'], 0):>6}  | words null dW {fmt(got['dW_words'], 3):>7} dV {fmt(got['dV_words'], 0):>6}"
            + (f"  dropped {got['dropped']}" if got["dropped"] else ""),
            flush=True,
        )
    print(flush=True)


def fmt(x: float | None, digits: int) -> str:
    return "-" if x is None else f"{x:.{digits}f}"


def print_verdict(rows: list[dict]) -> None:
    failed = []
    for row in rows:
        if "no_draw" in row:
            continue
        name = f"{row['plant']} {row['draw']} {'slips' if row['slips'] else 'clean'}"
        readers = row["readers"]
        if row["plant"] in NULL_PLANTS:
            equal_roles = NULL_PLANTS[row["plant"]][2]
            for reader, got in readers.items():
                if reader not in (row["plant"], equal_roles) and (got["dW_atoms"] or 0) >= TRUTH_DW:
                    failed.append(f"{name}: {reader} dW {got['dW_atoms']}")
            continue
        truth = readers[row["plant"]]
        if (truth["dW_atoms"] or 0) < TRUTH_DW or (truth["dV_atoms"] or 0) <= 0:
            failed.append(f"{name}: truth dW {truth['dW_atoms']} dV {truth['dV_atoms']}")
        for reader, got in readers.items():
            if reader != row["plant"] and (got["words"] or 0) >= (truth["words"] or 0):
                failed.append(f"{name}: {reader} reads {got['words']} >= truth {truth['words']}")
            if reader != row["plant"] and (got["V"] or -1e18) >= (truth["V"] or -1e18):
                failed.append(f"{name}: {reader} V {got['V']} >= truth {truth['V']}")
    print("verdict: " + ("control passes" if not failed else f"control fails ({len(failed)})"), flush=True)
    for line in failed:
        print(f"  {line}", flush=True)


if __name__ == "__main__":
    main()
