"""
Wave 2 of the short programs over f58r: the programs of wave 1 with the e / i step by paragraph (RemoteFox 3 Nov 2026:
"musíme najít něco co vygeneruje qokeedy i qokedy vedle sebe, protože v textu to definitivně je i za sebou"; the
controller 3 Nov: the subset opposite, i+1, i-1 by paragraph; README data/results/2026-11-03_ei_wave2/).

Question  as short_programs.py: does a program of 1 to 3 scribe's steps, its copied piece written as it is or varied by a
          state chosen per paragraph, read f58r into Latin better than the same pieces out of order?
Text      his reading of f58r through box.sources, unsure "defined", three paragraphs, words as chains of the wheel's units:
          never bare EVA. The universe holds the cuts and every e / i variation of every piece (Context.of(ei=True)).
Program   ei_step.ParaProgram: the book is the program's settings twice, as copied and then varied (ei_step.para_book), so a
          paragraph's state is chosen at its start like its setting and every reader takes it as an ordinary book.
Measure   scoring.score_program, as wave 1. Null: scoring.py (dealt, words, atoms), same program, same code.
Control   practical.py --wave 2 (the plant found first with the step 10 of 10, without it 3 of 10); `--text plant` runs this
          very job on one plant.
Merges    a variation that changes no cell a copy writes is not listed (ei_step.varies): that program is wave 1's.
Families  fixed (one quarter, short_programs_w1.json), cuts (the fixed cuts by the thread on one quarter,
          short_programs_w1cut.json), walks (+1 / -1 / +2 by letter, word or line over the bases of short_programs_w1.json)
          and driven (the same bases x the five driven walks); each under a variation. The list is bundled
          (scripts/short_programs_w2.json, all five variations); the jobs take VARIATIONS unless told otherwise.
Register  its own (this file and scoring.score_program): wave 1's short_programs.py, its registration and its floor stay
          as they run. Verdict: short_programs_ei_floor.py.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_ei.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_ei.py run --kind fixed --variation i+1 --part 0 --parts 2 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_ei.py run --programs 'q1+opposite+find4+thread1+item~i+1@para'
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_ei.py jobs --kind fixed > short_programs_w2fix_jobs.txt
"""

from __future__ import annotations

import sys
import json
import argparse
import functools
from pathlib import Path

from box import job
from box import report
from box import control
from box import sources
from box.score import search_result
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_wave
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import short_programs as lamac

SEED = lamac.SEED
WAVE_FILE = "short_programs_w2.json"
WAVE_NAME = "w2"
KINDS = ("fixed", "cuts", "walks", "driven")
VARIATIONS = ("opposite", "i+1", "i-1")
TAGS = {"opposite": "opp", "i+1": "ip1", "i-1": "im1", "e+1": "ep1", "e-1": "em1"}
JOB_NAMES = {"fixed": "w2fix", "cuts": "w2cut", "walks": "w2step", "driven": "w2drive"}
# Seconds a program on one x86 core, one thread: the cheap stage plus the share passing it times the full record. The
# cheap stage and the shares from results/2026-11-03_ei_wave2/wave_cost_run.txt (samples of 10 per family); the full
# record per kind and the shares of fixed i+1 / i-1, cuts i+1 and walks opposite from the wave's own jobs measured (README
# there, "Úlohy": fixed 85 s, cuts 86 s, walks 142 s, driven 129 x 142 / 123 s; the samples said 107, 57, 123, 129).
SECONDS_X86 = {
    ("fixed", "opposite"): 17.8,
    ("cuts", "opposite"): 69.7,
    ("walks", "opposite"): 50.0,
    ("driven", "opposite"): 46.3,
    ("fixed", "i+1"): 12.4,
    ("cuts", "i+1"): 59.1,
    ("walks", "i+1"): 15.6,
    ("driven", "i+1"): 16.0,
    ("fixed", "i-1"): 6.7,
    ("cuts", "i-1"): 61.1,
    ("walks", "i-1"): 31.8,
    ("driven", "i-1"): 17.2,
    ("fixed", "e+1"): 26.6,
    ("cuts", "e+1"): 53.1,
    ("walks", "e+1"): 1.7,
    ("driven", "e+1"): 47.3,
    ("fixed", "e-1"): 35.2,
    ("cuts", "e-1"): 52.7,
    ("walks", "e-1"): 45.0,
    ("driven", "e-1"): 77.2,
}
PREDICTION = """\
Plants (practical.py --wave 2, before this job goes to the pool): the true program with its step first on the screen of
  every family in 10 of 10, readable; the same program without the step under it.
f58r: as wave 1, gain_order grows with the letters read whatever the program; a program with the step reads at least what
  its copy reads (the copy's settings are half of its book), so the step alone lifts V by a little on many programs. No
  program with z >= 3 on both gains over its family is the expected answer; a candidate must then read a second page."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(),
    power=None,
    show=("gain_order", "gain_words", "gain_c_dealt", "gain_c_atoms", "z"),
    prediction=PREDICTION,
)
PLANT_PROGRAM = "q1+opposite+find4+thread1+item~i+1@para"


def main() -> None:
    args = parse_args()
    {"run": run, "list": write_list, "jobs": jobs}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs"))
    p.add_argument("--kind", choices=KINDS, default=None, help="run, jobs: the family of programs")
    p.add_argument(
        "--variation", choices=ei_wave.VARIATIONS, default=None, help="run: the variation of the copied piece"
    )
    p.add_argument(
        "--variations",
        default=",".join(VARIATIONS),
        help="jobs: the variations, comma separated (the list holds all of ei_wave.VARIATIONS)",
    )
    p.add_argument("--part", type=int, default=None, help="run: every --parts-th program of the family from this one")
    p.add_argument("--parts", type=int, default=None, help="run: how many interleaved parts the family is cut into")
    p.add_argument("--programs", default="", help="run: programs by name, comma separated (a probe)")
    p.add_argument("--text", choices=("manuscript", "plant"), default="manuscript")
    p.add_argument("--plant-program", default=PLANT_PROGRAM, help="the plant's program, with its step")
    p.add_argument("--plant-seed", type=int, default=lamac.PLANT_SEED)
    p.add_argument("--unsure", choices=("defined",), default="defined", help="his _ in braces (box.sources)")
    p.add_argument("--hours", type=float, default=1.0, help="jobs: core-hours on x86 a job")
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs_ei", RULE, sc.score_program, seed=SEED, script=__file__)


def context(unsure: str = "defined") -> sc.Context:
    """The context of every job of the wave: the wheel with its cuts and the e / i variants (the floor builds the same)."""
    return sc.Context.of(
        rd.manuscript_sections(rd.PAGE, unsure), lines=rd.manuscript_lines(rd.PAGE, unsure), all_cuts=True, ei=True
    )


def write_list(args: argparse.Namespace) -> None:
    """Every program of the wave under each variation that changes its book: scripts/short_programs_w2.json."""
    ctx = context(args.unsure)
    lists = ei_wave.lists(ctx, ei_wave.VARIATIONS)
    data: dict = {"variations": list(ei_wave.VARIATIONS), "angle_rings": st.angle_rings.fingerprint()}
    for key in ("fixed", "cuts", "bases"):
        names = [p if isinstance(p, str) else p.name for p in lists[key]]
        data[key] = {v: [n for n in names if ei_wave.variation_of(n) == v] for v in ei_wave.VARIATIONS}
    path = Path(__file__).resolve().parents[2] / WAVE_FILE
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"{path.name}:")
    for kind in KINDS:
        sizes = {v: family_size(kind, v) for v in ei_wave.VARIATIONS}
        print(f"  {kind:7s} " + ", ".join(f"{v} {n}" for v, n in sizes.items()))


@functools.cache
def bundled() -> dict:
    return json.loads(job.bundle_file(WAVE_FILE).read_text())


def kind_walks(kind: str) -> list[st.Walk]:
    """walks: +1 / -1 / +2 by letter, word or line; driven: the five driven walks (as wave 1's step and driven)."""
    return [w for w in ei_wave.walks() if (w.drive is not None) == (kind == "driven")]


def family_size(kind: str, variation: str) -> int:
    if kind in ("fixed", "cuts"):
        return len(bundled()[kind][variation])
    return len(bundled()["bases"][variation]) * len(kind_walks(kind))


def family_programs(kind: str, variation: str, indices: range) -> list[st.Program | ei.ParaProgram]:
    """The programs of a family by position: fixed and cuts as listed; walks as wave 1's, base by base, every walk."""
    if kind in ("fixed", "cuts"):
        names = bundled()[kind][variation]
        return [ei.program_named(names[k]) for k in indices]
    bases = bundled()["bases"][variation]
    walks = kind_walks(kind)
    return [ei_wave.walk_of_base(walks[k % len(walks)].name, bases[k // len(walks)]) for k in indices]


def chosen_programs(args: argparse.Namespace) -> list[st.Program | ei.ParaProgram]:
    if args.programs:
        return [ei.program_named(name) for name in args.programs.split(",")]
    if args.kind is None or args.variation is None:
        raise ValueError("run takes --programs, or --kind and --variation")
    size = family_size(args.kind, args.variation)
    if args.parts is None:
        return family_programs(args.kind, args.variation, range(size))
    if not 0 <= (args.part or 0) < args.parts:
        raise ValueError(f"--part is one of 0 .. {args.parts - 1}, not {args.part}")
    return family_programs(args.kind, args.variation, range(args.part or 0, size, args.parts))


def plant_sections(ctx: sc.Context, args: argparse.Namespace) -> list:
    """The words of the job's plant: a favourable draw of the plant's program, both states among the paragraphs."""
    program = ei.program_named(args.plant_program)
    book = ctx.book(program)
    plain = pl.latin_letters(8000)
    if isinstance(program, ei.ParaProgram):
        settings, permutation = ei.draw(book, plain, args.plant_seed, program.walk, True)
    else:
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
    ctx = context(args.unsure)
    if args.text == "plant":
        ctx = ctx.with_page(plant_sections(ctx, args))
    path = Path(args.checkpoint) if args.checkpoint else None
    record = lamac.load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "wave": WAVE_NAME,
        "kind": args.kind,
        "variation": args.variation,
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


def job_prefix(kind: str, variation: str) -> str:
    """The family part of a job's name (docs/distributed/rodiny/rodiny.toml): w2fix_ip1, w2cut_opp, w2step_im1, w2drive_opp."""
    return f"{JOB_NAMES[kind]}_{TAGS[variation]}"


def jobs(args: argparse.Namespace) -> None:
    """
    The job lines of a family, about `--hours` core-hours on x86 each, per variation. A job takes every N-th program of
    its family (--part k --parts N), as wave 1's: programs differ by tens of times in cost and the list is ordered.
    """
    if args.kind is None:
        raise ValueError("jobs are written per family: --kind fixed, cuts, walks or driven")
    variations = args.variations.split(",")
    unknown = [v for v in variations if v not in ei_wave.VARIATIONS]
    if unknown:
        raise ValueError(f"--variations takes {ei_wave.VARIATIONS}, not {unknown}")
    for variation in variations:
        size = family_size(args.kind, variation)
        parts = max(1, round(size * SECONDS_X86[(args.kind, variation)] / (args.hours * 3600)))
        prefix = job_prefix(args.kind, variation)
        for part in range(parts):
            print(
                f"short_programs_ei: run --kind {args.kind} --variation {variation} --part {part} --parts {parts} "
                f"--job short_programs_{prefix}_{part:04d}"
            )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
