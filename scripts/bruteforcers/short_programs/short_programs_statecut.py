"""
Wave 3 of the short programs over f58r: the cuts driven by a state (state_cuts.py; RemoteFox 3 Nov 2026: "opiš dva nebo
tři znaky pod nití, v podstatě odřízni nití doprava nebo doleva", "oil a tak je v rukopisu fakt málo"; 4 Nov: "udělal
bych to pozpátku, ale všechno"; README data/results/2026-11-04_short_programs_statecuts/).

Question  as short_programs.py: does a program of 1 to 3 scribe's steps on one quarter, copying the first piece of a word
          by one fixed cut and the rest by another (`first`), or two cuts in turns letter by letter (`turns`), read f58r
          into Latin better than the same pieces out of order?
Text      his reading of f58r through box.sources, unsure "defined", three paragraphs, words as chains of the wheel's units:
          never bare EVA. The wheel with the tables of the fixed cuts (as wave 1's w1cut).
Program   state_cuts.StateCutProgram: the book holds A and B as two slots, the phase is a register of the reading.
Measure   scoring.score_program, as waves 1 and 2. Null: scoring.py (dealt, words, atoms), same program, same code.
Control   statecut_practical.py practical (plants with a state cut on favourable and valid draws, the cracker over every
          family of this wave); `--text plant` runs this very job on one plant.
Families  per kind and pair of rules (state_cuts.RULES: item, sign, the 7 by the thread, the windows of 2 and 3 signs):
          first 132, turns 66. The list is bundled (scripts/short_programs_w3cut.json).
Register  its own (this file and scoring.score_program): the registrations of waves 1 and 2 stay. Verdict:
          short_programs_statecut_floor.py.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_statecut.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_statecut.py run --family first:before:sign --part 0 --parts 4 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_statecut.py run --programs 'q1+next2+thread4+first:before:unit'
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_statecut.py cost --workers 3 > results/2026-11-04_short_programs_statecuts/cost_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_statecut.py jobs --kind first > short_programs_w3cutfirst_jobs.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
import resource
import multiprocessing
from pathlib import Path

from box import job
from box import report
from box import control
from box import sources
from box.score import search_result
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import state_cuts as sx
from bruteforcers.short_programs import short_programs as lamac

SEED = lamac.SEED
WAVE_NAME = "w3cut"
JOB_NAMES = {"first": "w3cutfirst", "turns": "w3cutturns"}
PREDICTION = """\
Plants (statecut_practical.py practical, before this job goes to the pool): a text written with a state cut readable on
  the screen of all families of the wave, on favourable and valid draws, for at least two pairs of rules.
f58r: as waves 1 and 2, gain_order grows with the letters read whatever the program; the families with `sign` read nearly
  every word (sign composes any word sign by sign), so their V is high for that reason alone. No program with z >= 3 on
  both gains over its family is the expected answer; a candidate must then read a second page."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(),
    power=None,
    show=("gain_order", "gain_words", "gain_c_dealt", "gain_c_atoms", "z"),
    prediction=PREDICTION,
)
PLANT_PROGRAM = "q1+next2+thread4+first:before:unit"
# Seconds a program on one x86 core, one thread, per family: the cheap stage plus the share passing it times the full
# record (cost_run.txt of the README's folder; families not sampled take their kind's mean). Filled by `cost`.
SECONDS_FILE = "short_programs_w3cut_seconds.json"
COST_FILTER = 8
COST_SCORE = 4
COST_SEED = 5


def main() -> None:
    args = parse_args()
    {"run": run, "list": write_list, "jobs": jobs, "cost": cost}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs", "cost"))
    p.add_argument("--family", default=None, help="run: a family, kind:A:B (first:before:sign, turns:sign:unit)")
    p.add_argument("--kind", choices=sx.KINDS, default=None, help="jobs: the kind whose families get job lines")
    p.add_argument("--part", type=int, default=None, help="run: every --parts-th program of the family from this one")
    p.add_argument("--parts", type=int, default=None, help="run: how many interleaved parts the family is cut into")
    p.add_argument("--programs", default="", help="run: programs by name, comma separated (a probe)")
    p.add_argument("--text", choices=("manuscript", "plant"), default="manuscript")
    p.add_argument("--plant-program", default=PLANT_PROGRAM)
    p.add_argument("--plant-seed", type=int, default=lamac.PLANT_SEED)
    p.add_argument("--unsure", choices=("defined",), default="defined", help="his _ in braces (box.sources)")
    p.add_argument("--hours", type=float, default=1.0, help="jobs: core-hours on x86 a job")
    p.add_argument("--workers", type=int, default=3, help="cost: processes")
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs_statecut", RULE, sc.score_program, seed=SEED, script=__file__)


def write_list(args: argparse.Namespace) -> None:
    data = sx.write_list()
    path = sx.save_list(data)
    sizes = {key: len(v) for key, v in data["families"].items()}
    print(f"{path.name}: {sum(sizes.values())} programs over {len(data['bases'])} bases; left out {data['counts']}")
    for kind in sx.KINDS:
        mine = {k: n for k, n in sizes.items() if k.startswith(kind)}
        plain = sum(n for k, n in mine.items() if not sx.has_sign(k))
        print(f"  {kind}: {len(mine)} families, {sum(mine.values())} programs ({plain} without sign)")
    for key, n in sizes.items():
        print(f"  {key:28s} {n}")


def chosen_programs(args: argparse.Namespace) -> list:
    if args.programs:
        return [sx.program_named(name) for name in args.programs.split(",")]
    if args.family is None:
        raise ValueError("run takes --programs or --family kind:A:B")
    if args.family not in sx.bundled()["families"]:
        raise ValueError(f"no family {args.family!r} in {sx.LIST_FILE}")
    programs = sx.family_programs(args.family)
    if args.parts is None:
        return programs
    if not 0 <= (args.part or 0) < args.parts:
        raise ValueError(f"--part is one of 0 .. {args.parts - 1}, not {args.part}")
    return programs[args.part or 0 :: args.parts]


def plant_sections(ctx: sx.Context, args: argparse.Namespace) -> list:
    """The words of the job's plant: a favourable draw of the plant's program."""
    program = sx.program_named(args.plant_program)
    book = ctx.book(program)
    plain = pl.latin_letters(8000)
    settings, permutation = pl.favourable_draw(book, plain, args.plant_seed, program.walk)
    return pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        plain,
        args.plant_seed,
        permutation=permutation,
        walk=program.walk,
        lines=ctx.lines,
    ).sections


def run(args: argparse.Namespace) -> None:
    box = control_box()
    text = sources.page(rd.PAGE, unsure=args.unsure)
    print(box.header(sources.banner(text)), flush=True)
    programs = chosen_programs(args)
    ctx = sx.context(unsure=args.unsure)
    if args.text == "plant":
        ctx = ctx.with_page(plant_sections(ctx, args))
    path = Path(args.checkpoint) if args.checkpoint else None
    record = lamac.load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "wave": WAVE_NAME,
        "family": args.family,
        "text": args.text,
        "plant_program": args.plant_program if args.text == "plant" else None,
        "unsure": args.unsure,
        "gap": "letter",
        "ties": ctx.ties,
        "languages": ctx.languages.names,
        "programs": [p.name for p in programs],
        "records": [],
    }

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    done = len(record["records"])
    progress = report.Progress(
        report.job_name(path), total=len(programs), part=WAVE_NAME, unit="prog", done=done, checkpoint=checkpoint
    )
    for program in programs[done:]:
        got, _ = sc.score_program(ctx, program)
        record["records"].append(got)
        print(lamac.summary_line(got), flush=True)
        progress.advance(1, program.name)
    record["finished"] = True
    record["dropped"] = lamac.dropped_counts(record["records"])
    print(f"cheap stage: {record['dropped']} of {len(record['records'])} programs", flush=True)
    progress.finish()
    checkpoint()


def job_prefix(family: str) -> str:
    """The family part of a job's name (docs/distributed/rodiny/rodiny.toml): w3cutfirst_before-sign, w3cutturns_sign-unit."""
    kind, a, b = family.split(":")
    return f"{JOB_NAMES[kind]}_{a}-{b}"


def seconds_of() -> dict[str, float]:
    return json.loads(job.bundle_file(SECONDS_FILE).read_text())


def jobs(args: argparse.Namespace) -> None:
    """
    The job lines of every family of a kind, about `--hours` core-hours on x86 each. A job takes every N-th program of its
    family (--part k --parts N): programs differ by tens of times in cost and the list is ordered.
    """
    if args.kind is None:
        raise ValueError("jobs are written per kind: --kind first or turns")
    seconds = seconds_of()
    for family, members in sx.bundled()["families"].items():
        if not family.startswith(f"{args.kind}:") or not members:
            continue
        parts = max(1, round(len(members) * seconds[family] / (args.hours * 3600)))
        for part in range(parts):
            print(
                f"short_programs_statecut: run --family {family} --part {part} --parts {parts} "
                f"--job short_programs_{job_prefix(family)}_{part:04d}"
            )


_COST: dict = {}


def cost_worker() -> None:
    _COST["ctx"] = sx.context()


def cheap_of(name: str) -> tuple[str, float, str | None]:
    ctx = _COST["ctx"]
    program = sx.program_named(name)
    started = time.perf_counter()
    book = ctx.book(program)
    if not (book >= 0).any():
        return name, time.perf_counter() - started, "no setting"
    shape = sc.output_shape(sc.flat_reading(ctx, book, program, ctx.reader(program)))
    return name, time.perf_counter() - started, sc.why_dropped(shape)


def score_of(name: str) -> tuple[float, int]:
    started = time.perf_counter()
    sc.score_program(_COST["ctx"], sx.program_named(name))
    return time.perf_counter() - started, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


def cost(args: argparse.Namespace) -> None:
    """
    Core-hours per family on one x86 core: the cheap stage on COST_FILTER programs of every family, the full record on
    one live program of COST_SCORE families per group, pooled per group (kind, with / without sign) (a full record of a program is the
    straightener's, which depends on how much it reads more than on the pair). Writes scripts/short_programs_w3cut_seconds.json.
    """
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    rng = random.Random(COST_SEED)
    data = sx.bundled()
    samples = {}
    for family, members in data["families"].items():
        names = [p.name for p in sx.family_programs(family, data)]
        rng.shuffle(names)
        samples[family] = (len(members), names[:COST_FILTER])
    measured: dict[str, tuple] = {}
    with multiprocessing.Pool(args.workers, cost_worker, maxtasksperchild=40) as pool:
        cheap = dict(zip(samples, pool.map(cheap_many, [names for _, names in samples.values()])))
        live = {family: [c[0] for c in rows if c[2] is None] for family, rows in cheap.items()}
        by_group: dict[str, list[str]] = {}
        for family in live:
            if live[family]:
                by_group.setdefault(group_of(family), []).append(family)
        to_score = [(f, live[f][0]) for fams in by_group.values() for f in rng.sample(fams, min(COST_SCORE, len(fams)))]
        scored = dict(zip([f for f, _ in to_score], pool.map(score_of, [n for _, n in to_score])))
    groups: dict[str, list[float]] = {}
    for family, (seconds, _) in scored.items():
        groups.setdefault(group_of(family), []).append(seconds)
    pooled = {g: sum(v) / len(v) for g, v in groups.items()}
    print("full record pooled: " + ", ".join(f"{g} {s:.0f} s ({len(groups[g])})" for g, s in sorted(pooled.items())), flush=True)
    out: dict[str, float] = {}
    totals: dict[str, float] = {}
    print("family | programs | cheap s, passes | full s pooled, peak MB | core-hours")
    for family, (count, names) in samples.items():
        rows = cheap[family]
        share = len(live[family]) / max(1, len(rows))
        cheap_s = sum(c[1] for c in rows) / max(1, len(rows))
        full = pooled.get(group_of(family), max(pooled.values(), default=0.0))
        per = cheap_s + share * full
        out[family] = round(per, 1)
        hours = count * per / 3600
        totals[group_of(family)] = totals.get(group_of(family), 0.0) + hours
        peak = scored.get(family, (0, 0))[1]
        measured[family] = (count, cheap_s, share, full, peak, hours)
        print(f"{family:28s} {count:5d} | {cheap_s:5.2f} s, {share:.2f} | {full:6.0f} s, {peak} MB | {hours:7.1f}", flush=True)
    for g, hours in sorted(totals.items()):
        print(f"total {g}: {hours:.0f} core-hours", flush=True)
    print(f"everything: {sum(totals.values()):.0f} core-hours", flush=True)
    path = Path(__file__).resolve().parents[2] / SECONDS_FILE
    path.write_text(json.dumps(out, indent=0, sort_keys=True) + "\n")


def cheap_many(names: list[str]) -> list[tuple[str, float, str | None]]:
    return [cheap_of(name) for name in names]


def group_of(family: str) -> str:
    kind = family.split(":")[0]
    return f"{kind} {'with sign' if sx.has_sign(family) else 'without sign'}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
