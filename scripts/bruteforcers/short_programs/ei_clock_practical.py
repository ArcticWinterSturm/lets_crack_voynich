"""
The practical test of wave 3 (the e / i step by a clock, short_programs_eiclock.py) before the pool, practical.py's threshold
unchanged (RemoteFox 3 Nov 2026: "musí to fungovat prakticky správně"). The cracker gets a planted text and knows neither
program, clock, key nor settings; what it shows must have the text readably in it.

Question  Is a text planted with each clock (letter, word, line on a fixed quarter and a fixed cut; the quarter of a walk; a
          register beside a walk; the quarter of a driven walk) readable at place 1 of the screen over the families of the
          wave, and does a text planted without a step read as before the clocks were added?
Measure   practical.READABLE_UP_TO_DUPLICATES / READABLE_EXACT of every straightened program of the screen against the
          plant's letters. `before`: the screen over wave 1's fixed quarter, walks (+1 / -1 / +2, driven) and fixed cuts;
          `after`: the same with the clock spaces. One run gives both: the spaces are independent, `all` merges by V.
Clocks    two spaces, as cascade.py's walks: groups of a program and a variation (fixed and cuts) or a walk's base and a
          variation (walks), the leading KEPT_GROUPS by coverage of their whole book (copy and varied, a bound for every
          clock of the group), every clock program of those read on the first words of the richest paragraph under the
          SCREEN_SETTINGS settings that cover most of it, the leading cs.KEPT_WALKS by words and bits to the straightener.
Null      none (nothing is claimed about a text): the reserve (reserve.py eiclock) holds the null of the pieces dealt.
Control   this is the control; the plants are clean (no scribe's slips: the cracker has no tolerance of them yet, I261).
Merges    nothing beyond latin17's classes.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/ei_clock_practical.py --workers 3 > results/2026-11-04_short_programs_eiclocks/practical_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import argparse
import multiprocessing
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import control
from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_wave
from bruteforcers.short_programs import ei_clocks as space
from bruteforcers.short_programs import cascade as cs
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import practical as pr
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_eiclock as wave

KEPT_GROUPS = 12
KEPT_WALK_GROUPS = 8
SCREEN_SETTINGS = 8
PREDICTION = """\
With a clock: the true program first on `after` or a program of its very book, readable, where the program given reads the
  text (ceiling); on `before` the varied words are not read, so the text is not readable or only on a favourable draw.
Without a step: the same first readable place on `after` as on `before`, or a program with a clock reading the same text
  above it (its copy's book is a part of its own)."""
CLOCK_PLANTS = (
    ("word fixed fav", "favourable", "q1+opposite+find4+thread1+item~i+1@word:01", 1),
    ("letter fixed val", "valid", "q1+opposite+find4+thread1+item~i+1@letter:01", 11),
    ("line fixed val", "valid", "q2+find4+thread1+item~e+1@line:01", 11),
    ("word fixed fav", "favourable", "q2+find4+above+opposite+item~i-1@word:011", 1),
    ("letter fixed fav", "favourable", "q2+opposite+opposite2+below+item~opposite@letter:001", 1),
    ("word fixed fav", "favourable", "q2+find4+thread1+item~e-1@word:0001", 2),
    ("word cut fav", "favourable", "q1+opposite+find4+thread1+unit~i+1@word:01", 1),
    ("quarter walk val", "valid", "next.letter+opposite+find4+thread1+item~i+1@quarter:0101", 11),
    ("quarter walk val", "valid", "next.word+find4+thread1+item~opposite@quarter:0011", 11),
    ("register walk val", "valid", "next.letter+opposite+find4+thread1+item~i+1@word:01", 11),
    ("register walk val", "valid", "next.word+find4+thread1+item~opposite@line:01", 11),
    ("quarter driven val", "valid", "place.driven+opposite+find4+thread1+item~i+1@quarter:0110", 11),
)
PLAIN_PLANTS = pr.WAVE2_PLAIN_PLANTS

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
        "short_programs_eiclock_practical",
        control.Rule(holds="plants_not_readable <= 0", checks=(), power=None, show=(), prediction=PREDICTION),
        pr.measure_label,
        seed=lamac.SEED,
        script=__file__,
    )
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    print(pr.THRESHOLD, flush=True)
    cases = [Case(*row) for row in CLOCK_PLANTS] + [Case(*row) for row in PLAIN_PLANTS]
    if args.only:
        wanted = {tuple(x.rsplit(":", 1)) for x in args.only.split(",")}
        cases = [c for c in cases if (c.program, str(c.seed)) in wanted]
    print(f"plants: {len(cases)}; spaces: fixed, walks, cuts (before), clocks fixed, clocks walks (after)", flush=True)
    done = pr.load_done(args.results)
    todo = [c for c in cases if name_of(c) not in done]
    rows = list(done.values())
    with (
        multiprocessing.Pool(args.workers, init_worker, maxtasksperchild=2) as pool,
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
    p.add_argument("--results", default="eiclock_practical_rows.jsonl", help="one line per plant: a rerun goes on")
    p.add_argument("--only", default="", help="plants by program:seed, comma separated")
    p.add_argument("--summary", action="store_true")
    return p.parse_args()


def name_of(case: Case) -> str:
    return f"{case.label}|{case.program}|{case.seed}"


def init_worker() -> None:
    pr.init_worker(2)
    ctx = pr._WORKER["ctx"]
    _WORKER["lists"] = ei_wave.lists(ctx, ())
    _WORKER["groups"] = clock_groups()


def clock_groups() -> dict[str, list[tuple[str, str]]]:
    """
    The groups of the clock spaces: (program, variation) on a fixed quarter or cut, (walk's base, variation) over every
    walk; their programs are made only for the groups kept (group_programs).
    """
    fixed = [
        (space.base_of(name), variation)
        for kind in ("fixed", "cuts")
        for variation in space.VARIATIONS
        for name in space.wave2()[kind][variation]
    ]
    walks = [(base, variation) for variation in space.VARIATIONS for base in space.walk_bases(variation)]
    return {"clocks fixed": fixed, "clocks walks": walks}


def group_programs(group: tuple[str, str]) -> list[ei.ClockProgram]:
    """Every clock program of a group, all periods (module, Clocks)."""
    base, variation = group
    out = []
    if base.split("+")[0] in st.INPUTS:
        program = ei.program_named(base)
        for clock in ("letter", "word", "line"):
            for period in space.PERIODS:
                out += [ei.ClockProgram(program, ei.EiStep(variation, clock, p)) for p in space.patterns(clock, period)]
        return out
    kept = dict(zip(space.walk_bases(variation), space.bundled()["quarter"][variation]))[base]
    for walk in space.kind_walks("walks") + space.kind_walks("driven"):
        program = ei.program_named(f"{walk.name}+{base}")
        out += [ei.ClockProgram(program, ei.EiStep(variation, "quarter", tuple(map(int, p)))) for p in kept]
        if walk.drive is None:
            for clock in ("letter", "word", "line"):
                for period in space.PERIODS:
                    out += [ei.ClockProgram(program, ei.EiStep(variation, clock, p)) for p in space.patterns(clock, period)]
    return out


def make_plant(case: Case) -> tuple[ei.ClockProgram | st.Program, pl.Plant]:
    """The plant of a case: the draw on the copy's book (the settings are the copy's), written with the clock."""
    ctx = pr._WORKER["ctx"]
    program = ei.program_named(case.program)
    copy = program.program if isinstance(program, ei.ClockProgram) else program
    text = rotated(pr._WORKER["plain"], case.seed)
    choose = pl.favourable_draw if case.draw == "favourable" else pl.valid_draw
    settings, permutation = choose(ctx.book(copy), text, case.seed, copy.walk)
    return program, wave.write_plant(ctx, program, settings, text, case.seed, permutation)


def rotated(plain: list[int], seed: int) -> list[int]:
    """The held-out Latin from the seed's place on, the beginning after it: the whole text whatever the place."""
    at = (seed * pr.TEXT_STEP) % pr.TEXT_ROOM
    return plain[at:] + plain[:at]


def run_case(case: Case) -> dict:
    started = time.perf_counter()
    row: dict = {"name": name_of(case), "label": case.label, "program": case.program, "seed": case.seed}
    try:
        program, made = make_plant(case)
    except ValueError as e:
        return row | {"no_draw": str(e)}
    ctx = pr._WORKER["ctx"].with_page(made.sections)
    copy = program.program if isinstance(program, ei.ClockProgram) else program
    copy_book = ctx.book(copy)
    copy_words = [
        rd.read(ctx.universe, copy_book[t : t + 1], ctx.paragraph_pages()[k], walk=copy.walk).words_read
        for k, t in enumerate(made.settings)
    ]
    lists = _WORKER["lists"]
    row |= {
        "written": made.written,
        "left": round(made.left_out / max(1, made.left_out + made.written), 3),
        "settings": made.settings,
        "copy_words": [round(x, 3) for x in copy_words],
        "ceiling": pr.ceiling(ctx, program, made),
        "spaces": {},
    }
    results = {
        "fixed": cs.show_fixed(ctx, lists["fixed"], case.seed),
        "walks": cs.show_walks(ctx, lists["bases"], ei_wave.walks(), case.seed, ei_wave.walk_of_base),
        "cuts": cs.show_fixed(ctx, lists["cuts"], case.seed),
    }
    for name, groups in _WORKER["groups"].items():
        kept = KEPT_GROUPS if name == "clocks fixed" else KEPT_WALK_GROUPS
        results[name] = show_clocks(ctx, groups, kept, case.seed)
    for name, result in results.items():
        row["spaces"][name] = pr.space_row(result, made, program, ctx)
    for name, spaces in (("before", ("fixed", "walks", "cuts")), ("all", tuple(results))):
        merged = cs.Result(
            shown=sorted(
                (s for n in spaces for s in results[n].shown if s.value is not None), key=lambda s: -s.value
            ),
            seconds={n: sum(results[n].seconds.values()) for n in spaces},
        )
        row["spaces"][name] = pr.space_row(merged, made, program, ctx)
    row["seconds"] = round(time.perf_counter() - started)
    return row


def show_clocks(ctx: sc.Context, groups: list[tuple[str, str]], kept_groups: int, seed: int) -> cs.Result:
    """The cascade over the clock programs (module, Clocks)."""
    out = cs.Result()
    started = time.perf_counter()
    coverage = rd.Coverage(ctx.universe, ctx.page)
    richest = int(np.argmax([len(words) for words in ctx.page.words]))
    bounds = []
    for k, group in enumerate(groups):
        per = coverage.per_setting(union_book(ctx, group))
        bounds.append((float(per.max(0).sum()), k, per[:, richest]))
    bounds.sort(key=lambda row: -row[0])
    out.order["coverage"] = [base_name(groups[k][0]) for _, k, _ in bounds]
    out.seconds["coverage"] = time.perf_counter() - started
    out.asked["coverage"] = len(groups)

    started = time.perf_counter()
    screen = rd.page_of(
        ctx.universe,
        [ctx.page.words[richest][: cs.SCREEN_WORDS]],
        lines=[ctx.page.lines[richest][: cs.SCREEN_WORDS]],
    )
    screened = []
    for _, k, per in bounds[:kept_groups]:
        settings = [t for t in np.argsort(-per, kind="stable").tolist() if per[t] > 0][:SCREEN_SETTINGS]
        for program in group_programs(groups[k]):
            book = ctx.book(program)
            best = (0, -np.inf)
            for t in settings:
                got = rd.read(ctx.universe, book[t : t + 1], screen, walk=program.walk)
                best = max(best, (sum(w is not None for w in got.reading.sections[0]), got.value))
            screened.append((best, program))
    screened.sort(key=lambda row: (-row[0][0], -row[0][1]))
    out.order["screen"] = [p.name for _, p in screened]
    out.seconds["screen"] = time.perf_counter() - started
    out.asked["screen"] = len(screened)
    return cs.straightened(ctx, [p for _, p in screened[: cs.KEPT_WALKS]], coverage, seed, out)


def base_name(base: str) -> str:
    """A group's base as practical.lost_at looks it up (the steps and the output)."""
    head, _, rest = base.partition("+")
    return rest if head in st.INPUTS else base


def union_book(ctx: sc.Context, group: tuple[str, str]) -> np.ndarray:
    """
    A book whose cells hold every piece any clock of the group can write, the coverage's bound for all of them: the copy
    and the varied columns side by side (a fixed quarter's clock book; a walk's base under a register of its own, whose
    book is the same for every walk).
    """
    base, variation = group
    if base.split("+")[0] in st.INPUTS:
        return ctx.book(ei.ClockProgram(ei.program_named(base), ei.EiStep(variation, "word", (0, 1))))
    return ctx.book(ei.ClockProgram(ei.program_named(f"next.letter+{base}"), ei.EiStep(variation, "word", (0, 1))))


def print_case(row: dict) -> None:
    head = f"{row['label']:18s} {row['seed']:3d} {row['program']:58s}"
    if row.get("no_draw"):
        print(f"{head} no draw: {row['no_draw']}", flush=True)
        return
    c = row["ceiling"]
    spaces = " | ".join(
        f"{n}: first readable {row['spaces'][n]['first_readable']}, true at {row['spaces'][n]['true_rank']}"
        for n in ("before", "all")
    )
    print(
        f"{head} left {row['left']:.3f} copy reads {row['copy_words']} | true key {c['true_up']:.3f}/{c['true_exact']:.3f} "
        f"program given {c['up']:.3f}/{c['exact']:.3f} | {spaces} | {row['seconds']} s",
        flush=True,
    )
    print(f"    truth {c['truth']}\n    read  {c['latin']}", flush=True)
    for name in ("all", "before"):
        for k, r in enumerate(row["spaces"][name]["screen"][: pr.LEADING_ROWS]):
            if "value" in r:
                print(
                    f"      {name} #{k + 1} {r['program']:58s} V {r['value']:9.1f} back {r['up']:.3f}/{r['exact']:.3f} words {r['words']:.2f}",
                    flush=True,
                )
    for name in ("clocks fixed", "clocks walks"):
        s = row["spaces"][name]
        print(f"      {name}: asked {s['asked']} seconds {s['seconds']}; true program: {s['lost_at']}", flush=True)


def print_summary(rows: list[dict]) -> None:
    """Per kind of plant: first readable on `before` and on `all` (after), the program given and the true key readable."""
    print("\nsummary, readable = practical.py's threshold; places on `before` (wave 1) and `all` (with the clocks):")
    kinds: dict[str, list[dict]] = {}
    for row in rows:
        kinds.setdefault(row["label"], []).append(row)
    for label, group in sorted(kinds.items()):
        drawn = [r for r in group if not r.get("no_draw")]
        before = [r["spaces"]["before"]["first_readable"] for r in drawn]
        after = [r["spaces"]["all"]["first_readable"] for r in drawn]
        given = sum(r["ceiling"]["up"] >= pr.READABLE_UP_TO_DUPLICATES and r["ceiling"]["exact"] >= pr.READABLE_EXACT for r in drawn)
        true = sum(
            r["ceiling"]["true_up"] >= pr.READABLE_UP_TO_DUPLICATES and r["ceiling"]["true_exact"] >= pr.READABLE_EXACT
            for r in drawn
        )
        print(
            f"  {label:20s} plants {len(drawn)} | before: places {before} | after: places {after} | at 1 after {after.count(1)}/{len(drawn)} | "
            f"program given readable {given}/{len(drawn)}, true key {true}/{len(drawn)} | no draw {len(group) - len(drawn)}",
            flush=True,
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
