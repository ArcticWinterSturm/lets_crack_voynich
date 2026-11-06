"""
Does more text under one key lift the true program out of the manuscript's tail when much of the page is foreign?

Question  null_power.py: on one page the fit of the text over its atoms (dV = V(text) - V(atoms), dW = words read of the
          text - of the atoms) shows the true program up to a foreign share F ~0.2 and drowns it in the tail of the
          manuscript's programs at F 0.3 to 0.5. A key shared by k pages, settings free per paragraph, adds the truth's
          fit page by page while a false program's luck should not add up. Power curve over k = 1, 2, 4 pages.
Measure   per case the record of scoring.score_program over all the pages at once (one key, a setting per paragraph):
          dV, dW, gain_words, gain_order; dV also per page.
Null      the atoms null of every record (the same code and freedom); beside it the background: programs of wave 1
          (the best by dV over f58r in the checkpoints and drawn ones, without `any`) over the real f58r and the real
          f58r + f58v, the nearest real section (hand 3, language A; f58v only in ZL).
Control   plants of the true programs q1+next2+thread4+item and q1+opposite+find4+thread1+unit (the two the measure
          sees on one page), favourable and valid draws of practical.py, 4 % slips, F 0.3 and 0.5, in the shape of
          f58r once, twice, four times and of f58r + f58v. One draw (key and three settings) per plant, the three
          settings repeated over the paragraphs; the reading does not know them.
Merges    the 17 classes of the plain text (latin17). The context is the waves' (no reading through cuts, the wheel
          with the fixed cuts' tables when the program's output is one).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/page_power.py --workers 2 > results/<dir>/page_power_run.txt
"""

from __future__ import annotations

import json
import time
import argparse
import multiprocessing
from dataclasses import dataclass

from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import practical as pr
from bruteforcers.short_programs import short_programs as lamac

TRUE_PROGRAMS = ("q1+next2+thread4+item", "q1+opposite+find4+thread1+unit")
SHAPES = {
    "f58r": ("f58r",),
    "f58r*2": ("f58r", "f58r"),
    "f58r+f58v": ("f58r", "f58v"),
    "f58r*4": ("f58r", "f58r", "f58r", "f58r"),
}
FOREIGN = (0.3, 0.5)
DRAWS = (("favourable", 41), ("valid", 51))
BACKGROUND_SHAPES = ("f58r", "f58r+f58v")
BACKGROUND = (
    "q3+find4+opposite+thread1+unitafter",
    "q1+opposite+find4+thread1+waround3",
    "q1+find4+above+opposite+waround3",
    "para+find4+find1+opposite+wprev2",
    "q1+find4+thread1+wnext2",
    "q3+find4+find3+below+unitafter",
    "q1+above+opposite+bench2+wprev2",
    "q4+thread4+unit",
    "q1+opposite+find4+unit",
    "para+find3+below+opposite+after",
)
PLAIN_LETTERS = 30000
PREDICTION = """\
k = 1 repeats null_power (F 0.3 at the edge of the manuscript's tail, F 0.5 inside it). With k pages the truth's dV grows
about k times; the background's best programs over f58r + f58v grow less per page than on f58r alone (their lead was
partly luck). Truth out of the background at F 0.3 from k = 2, at F 0.5 from k = 4 (extrapolated: about 6 pages)."""

_WORKER: dict = {}


@dataclass(frozen=True)
class Case:
    kind: str
    shape: str
    program: str
    draw: str = ""
    seed: int = 0
    foreign: float = 0.0


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    print(sources.banner(sources.page("f58v")), flush=True)
    print(PREDICTION, flush=True)
    cases = cases_by_cost(args.only)
    print(f"{len(cases)} cases, {args.workers} workers\n", flush=True)
    with multiprocessing.Pool(args.workers, initializer=init_worker, maxtasksperchild=4) as pool:
        for row in pool.imap_unordered(run_case, cases):
            print(json.dumps(row), flush=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--only", default="", help="shapes to run, comma separated (default all)")
    return p.parse_args()


def cases_by_cost(only: str) -> list[Case]:
    """One page first, so the curve fills from its cheap end; the background beside its shapes."""
    shapes = only.split(",") if only else list(SHAPES)
    cases = []
    for shape in sorted(shapes, key=lambda s: len(SHAPES[s])):
        cases += [
            Case("plant", shape, program, draw, seed, foreign)
            for foreign in FOREIGN
            for program in TRUE_PROGRAMS
            for draw, seed in DRAWS
        ]
        if shape in BACKGROUND_SHAPES:
            cases += [Case("manuscript", shape, program) for program in BACKGROUND]
    return cases


def init_worker() -> None:
    _WORKER["plain"] = pl.latin_letters(PLAIN_LETTERS)
    _WORKER["contexts"] = {}


def context_of(shape: str, fixed_cuts: bool) -> sc.Context:
    """The waves' context over the pages of a shape (built once per worker)."""
    key = (shape, fixed_cuts)
    if key not in _WORKER["contexts"]:
        pages = SHAPES[shape]
        sections = [s for page in pages for s in rd.manuscript_sections(page)]
        lines = [line for page in pages for line in rd.manuscript_lines(page)]
        _WORKER["contexts"][key] = sc.Context.of(sections, wheel=st.Wheel(fixed_cuts=fixed_cuts), lines=lines)
    return _WORKER["contexts"][key]


def run_case(case: Case) -> dict:
    started = time.perf_counter()
    program = lamac.program_named(case.program)
    ctx = context_of(case.shape, lamac.has_fixed_cuts([program]))
    row: dict = {
        "kind": case.kind,
        "shape": case.shape,
        "pages": len(SHAPES[case.shape]),
        "program": case.program,
        "draw": case.draw,
        "seed": case.seed,
        "foreign": case.foreign,
    }
    if case.kind == "plant":
        try:
            made = written_plant(ctx, program, case)
        except ValueError as e:
            return row | {"no_draw": str(e)}

        ctx = ctx.with_page(made.sections)
        row["written"] = made.written
    record, _ = sc.score_program(ctx, program)
    return row | numbers_of(record, row["pages"]) | {"seconds": round(time.perf_counter() - started)}


def written_plant(ctx: sc.Context, program: st.Program, case: Case) -> pl.Plant:
    """
    The plant over all paragraphs of the shape: one draw (key, three settings) of practical.py, the settings repeated
    over the paragraphs, 4 % slips and the foreign share of the case.
    """
    book = ctx.book(program)
    text = _WORKER["plain"][(case.seed * pr.TEXT_STEP) % pr.TEXT_ROOM :]
    choose = pl.favourable_draw if case.draw == "favourable" else pl.valid_draw
    trio, permutation = choose(book, text, case.seed)
    settings = [trio[k % len(trio)] for k in range(len(ctx.sections))]
    return pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections, case.foreign),
        text,
        case.seed,
        pr.ERRORS,
        case.foreign,
        pl.UnitsOfPage.of(ctx.sections),
        permutation,
        None,
        ctx.lines,
    )


def numbers_of(record: dict, pages: int) -> dict:
    text, atoms = record["text"], record["atoms"]
    both = text.get("V") is not None and atoms.get("V") is not None
    return {
        "dropped": record["dropped"],
        "words": text.get("words_read"),
        "atoms_words": atoms.get("words_read"),
        "dV": round(text["V"] - atoms["V"], 1) if both else None,
        "dV_per_page": round((text["V"] - atoms["V"]) / pages, 1) if both else None,
        "dW": round(text["words_read"] - atoms["words_read"], 3) if both else None,
        "gain_words": record["gain_words"],
        "gain_order": record["gain_order"],
    }


if __name__ == "__main__":
    main()
