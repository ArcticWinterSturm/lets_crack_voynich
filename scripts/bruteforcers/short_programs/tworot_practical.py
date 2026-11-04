"""
The practical test of wave 4, two turned discs (short_programs_tworot.py, two_turns.py), the gate before the pool with the
threshold of practical.py unchanged (READABLE: up to duplicates >= 0.85 and exactly >= 0.70 of the letters written).

Question  (1) Is a text written with two turns readable on the screen of the programs of one turn and of two turns
          together? (2) Does a text written with one turn stay as readable when the programs of two turns stand beside
          (more settings, more false readings)?
Measure   practical.space_row over cascade.show_fixed: the first readable place on the screen, the true program's place.
          Reserve of the truth: V of the plant read under the true key and the true settings, less the best V of a
          program on the screen that does not read it (bits over the page; > 0: the truth outscores every false
          reading shown, the margin a search needs).
Spaces    quarter plants (ring 1 against the row only 0 or a quarter either way, two_turns.QUARTER_SPACES): their own
          programs and all three lists together.
          one: wave 1's programs of a fixed quarter (one turn, steps.settings); two: the programs of two angles on a
          fixed quarter of every layout (family para; the family sum, one angle of two turns, is not on it); both: one
          cascade over the two lists; driven plants also over their layout's driven programs of the visible walks
          (cascade.show_walks, the walks as the turn's quarters).
Control   this is the control; plants on favourable and valid draws, clean (slips: tolerance.py, a later stage).
Merges    nothing beyond the 17 classes of the plain text; twin settings of a program are one (two_turns.Distinct).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/tworot_practical.py --workers 3 --results tworot_practical_rows.jsonl > results/2026-11-04_short_programs_tworot/practical_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import argparse
import multiprocessing
from dataclasses import dataclass

import numpy as np

from box import control
from box import sources
from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import cascade as cs
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import practical as pr
from bruteforcers.short_programs import two_turns as tt
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_tworot as tworot

PREDICTION = """\
Two turns: favourable draws readable on the screen of both at place 1 or near it, the true program among the first;
  valid draws as wave 1's valid draws, some lost on the wheel's collisions.
One turn beside two: the first readable place no later than on the screen of one turn alone, or one place later where a
  program of two turns reads the same text (a twin); the reserve of the truth smaller (more tables, more false fits).
Driven turn: readable on its layout's driven screen; on the screen of programs per paragraph not (they cannot write it)."""
BOOKS = 5000
TWO_PLANTS = (
    ("two 1|2|34 fav", "favourable", "q1+find1+thread4+item^1.2.34", 1),
    ("two 1|2|34 val", "valid", "q1+find1+thread4+item^1.2.34", 11),
    ("two 1|23|4 fav", "favourable", "q1+find1+thread4+item^1.23.4", 2),
    ("two 1|23|4 val", "valid", "q1+find1+thread4+item^1.23.4", 12),
    ("two 12|3|4 fav", "favourable", "q1+find3+thread4+item^12.3.4", 3),
    ("two 12|3|4 val", "valid", "q1+find3+thread4+item^12.3.4", 13),
)
QUARTER_PLANTS = (
    ("quarter 1|2|34q fav", "favourable", "q1+find1+thread4+item^1.2.34q", 8),
    ("quarter 1|2|34q val", "valid", "q1+find1+thread4+item^1.2.34q", 18),
)
ONE_PLANTS = (
    ("one fav", "favourable", "q1+next2+thread4+item", 1),
    ("one val", "valid", "q1+next2+thread4+item", 11),
    ("one fav", "favourable", "q1+opposite+find4+thread1+item", 2),
)
DRIVEN_PLANTS = (
    ("driven word 1|2|34 fav", "favourable", "q1+find1+thread4+item^1.2.34%next.word", 4),
    ("driven gallows 1|2|34 fav", "favourable", "q1+find1+thread4+item^1.2.34%gallows.driven", 5),
    ("driven word 12|3|4 fav", "favourable", "q1+find3+thread4+item^12.3.4%next.word", 4),
    ("driven gallows 12|3|4 fav", "favourable", "q1+find3+thread4+item^12.3.4%gallows.driven", 5),
    ("driven word 1|2|34 val", "valid", "q1+find1+thread4+item^1.2.34%next.word", 14),
    ("driven word 12|3|4 val", "valid", "q1+find3+thread4+item^12.3.4%next.word", 14),
    ("driven word 12|3|4 fav", "favourable", "q1+find4+above+opposite+item^12.3.4%next.word", 6),
    ("driven word 12|3|4 val", "valid", "q1+find4+above+opposite+item^12.3.4%next.word", 16),
    ("driven gallows 12|3|4 fav", "favourable", "q1+find4+above+opposite+item^12.3.4%gallows.driven", 7),
)

_WORKER: dict = {}


@dataclass(frozen=True)
class Case:
    label: str
    draw: str
    program: str
    seed: int


def main() -> None:
    args = parse_args()
    if args.summary:
        print_summary(list(pr.load_done(args.results).values()))
        return
    box = control.Control(
        "short_programs_tworot_practical",
        control.Rule(holds="plants_not_readable <= 0", checks=(), power=None, show=(), prediction=PREDICTION),
        pr.measure_label,
        seed=lamac.SEED,
        script=__file__,
    )
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    print(pr.THRESHOLD, flush=True)
    cases = [Case(*row) for row in TWO_PLANTS + QUARTER_PLANTS + ONE_PLANTS + DRIVEN_PLANTS]
    if args.only:
        cases = [c for c in cases if case_name(c) in args.only.split(",")]
    print(f"plants: {len(cases)}", flush=True)
    done = pr.load_done(args.results)
    todo = [c for c in cases if case_name(c) not in done]
    rows = list(done.values())
    with (
        multiprocessing.Pool(args.workers, init_worker, maxtasksperchild=1) as pool,
        open(args.results, "a") as out,
    ):
        for row in pool.imap_unordered(run_case, todo):
            rows.append(row)
            out.write(json.dumps(row) + "\n")
            out.flush()
            print_case(row)
    print_summary(rows)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=3)
    p.add_argument("--results", default="tworot_practical_rows.jsonl", help="one line per finished plant")
    p.add_argument("--only", default="", help="plants by label|program|seed, comma separated")
    p.add_argument("--summary", action="store_true", help="only the summary of the rows in --results")
    return p.parse_args()


def case_name(case: Case) -> str:
    return f"{case.label}|{case.program}|{case.seed}"


def init_worker() -> None:
    ctx = tworot.context()
    ctx.kept = BOOKS
    _WORKER.update(
        ctx=ctx,
        plain=pl.latin_letters(8000),
        one=[lamac.program_named(p["name"]) for p in lamac.wave_programs("quarter")],
        two=para_programs(tt.LAYOUTS),
        quarter=para_programs(tt.QUARTER_SPACES),
    )
    pr._WORKER.update(latin=models.latin())


def para_programs(spaces: tuple[str, ...]) -> list[tt.TwoTurnProgram]:
    tags = {tworot.JOB_TAGS[space] for space in spaces}
    families = [family for family in tworot.families("para") if family.split(":")[1] in tags]
    return [p for family in families for p in tworot.family_programs(family)]


def program_of(name: str):
    return tt.program_named(name) if tt.MARK in name else lamac.program_named(name)


def make_plant(case: Case) -> tuple[np.ndarray, pl.Plant]:
    ctx = _WORKER["ctx"]
    program = program_of(case.program)
    book = ctx.book(program)
    text = _WORKER["plain"][(case.seed * pr.TEXT_STEP) % pr.TEXT_ROOM :]
    choose = pl.favourable_draw if case.draw == "favourable" else pl.valid_draw
    settings, permutation = choose(book, text, case.seed, program.walk)
    made = pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        text,
        case.seed,
        permutation=permutation,
        walk=program.walk,
        lines=ctx.lines,
    )
    return book, made


def run_case(case: Case) -> dict:
    started = time.perf_counter()
    row: dict = {"name": case_name(case), "label": case.label, "program": case.program, "seed": case.seed}
    try:
        book, made = make_plant(case)
    except ValueError as e:
        return row | {"no_draw": str(e)}

    ctx = _WORKER["ctx"].with_page(made.sections)
    program = program_of(case.program)
    row |= {
        "written": made.written,
        "left": round(made.left_out / max(1, made.left_out + made.written), 3),
        "settings": made.settings,
        "tables": len(book),
        "pieces": [len(set(book[t].reshape(-1).tolist()) - {-1}) for t in made.settings],
        "ceiling": pr.ceiling(ctx, program, made),
        "spaces": {},
    }
    if isinstance(program, tt.TwoTurnProgram) and program.drive is not None:
        bases = [p.name for p in _WORKER["two"] if p.layout == program.layout]
        walks = [st.walk_named(w) for w in tt.VISIBLE]
        results = {"driven": cs.show_walks(ctx, bases, walks, case.seed, driven_program)}
        results["both"] = cs.show_fixed(ctx, _WORKER["one"] + _WORKER["two"], case.seed)
    elif isinstance(program, tt.TwoTurnProgram) and program.layout in tt.QUARTER_SPACES:
        results = {
            "quarter": cs.show_fixed(ctx, _WORKER["quarter"], case.seed),
            "all": cs.show_fixed(ctx, _WORKER["one"] + _WORKER["two"] + _WORKER["quarter"], case.seed),
        }
    elif isinstance(program, tt.TwoTurnProgram):
        results = {
            "two": cs.show_fixed(ctx, _WORKER["two"], case.seed),
            "both": cs.show_fixed(ctx, _WORKER["one"] + _WORKER["two"], case.seed),
        }
    else:
        results = {
            "one": cs.show_fixed(ctx, _WORKER["one"], case.seed),
            "both": cs.show_fixed(ctx, _WORKER["one"] + _WORKER["two"], case.seed),
        }
    for name, result in results.items():
        row["spaces"][name] = pr.space_row(result, made, program, ctx) | {"reserve": reserve(result, made, row)}
    row["seconds"] = round(time.perf_counter() - started)
    return row


def driven_program(walk: str, base: str) -> tt.TwoTurnProgram:
    return tt.program_named(f"{base}{tt.DRIVE_MARK}{walk}")


def reserve(result: cs.Result, made: pl.Plant, row: dict) -> float | None:
    """The truth's V less the best V of a program on the screen that does not read the plant (None: all read it)."""
    false = [
        shown.value for shown in result.shown if shown.got is not None and not readable(cs.readability(shown, made, pl))
    ]
    if not false:
        return None
    return round(row["ceiling"]["true_value"] - max(false), 1)


def readable(back: dict) -> bool:
    return back["up_to_duplicates"] >= pr.READABLE_UP_TO_DUPLICATES and back["exact"] >= pr.READABLE_EXACT


def print_case(row: dict) -> None:
    head = f"{row['label']:26s} {row['seed']:3d} {row['program']:44s}"
    if row.get("no_draw"):
        print(f"{head} no draw: {row['no_draw']}", flush=True)
        return
    c = row["ceiling"]
    spaces = " | ".join(
        f"{name}: first readable {s['first_readable']}, true at {s['true_rank']}, reserve {s['reserve']}"
        for name, s in row["spaces"].items()
    )
    print(
        f"{head} tables {row['tables']} left {row['left']:.3f} | true key {c['true_up']:.3f}/{c['true_exact']:.3f} V {c['true_value']} "
        f"program given {c['up']:.3f}/{c['exact']:.3f} V {c['value']} | {spaces} | {row['seconds']} s",
        flush=True,
    )
    print(f"    truth {c['truth']}\n    read  {c['latin']}", flush=True)
    for name, s in row["spaces"].items():
        for k, r in enumerate(s["screen"][: pr.LEADING_ROWS]):
            if "value" in r:
                print(
                    f"      {name} #{k + 1} {r['program']:44s} V {r['value']:9.1f} back {r['up']:.3f}/{r['exact']:.3f} words {r['words']:.2f}",
                    flush=True,
                )
                if r.get("latin"):
                    print(f"          {r['latin']}", flush=True)
        print(f"      {name} asked {s['asked']} seconds {s['seconds']}; true program: {s['lost_at']}", flush=True)


def print_summary(rows: list[dict]) -> None:
    print(
        f"\nsummary, readable = up to duplicates >= {pr.READABLE_UP_TO_DUPLICATES} and exactly >= {pr.READABLE_EXACT}:"
    )
    for row in sorted(rows, key=lambda r: r["name"]):
        if row.get("no_draw"):
            print(f"  {row['name']}: no draw", flush=True)
            continue
        c = row["ceiling"]
        given = c["up"] >= pr.READABLE_UP_TO_DUPLICATES and c["exact"] >= pr.READABLE_EXACT
        spaces = "; ".join(
            f"{name} first readable {s['first_readable']} true at {s['true_rank']} reserve {s['reserve']}"
            for name, s in row["spaces"].items()
        )
        print(
            f"  {row['label']:26s} {row['program']:44s} program given {'readable' if given else 'not'} | {spaces}",
            flush=True,
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
