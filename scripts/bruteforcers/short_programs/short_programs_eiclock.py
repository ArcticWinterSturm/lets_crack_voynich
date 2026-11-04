"""
Wave 3 of the short programs over f58r: the programs of wave 2's list with the e / i step by a clock of the reading, the
letter of the word, the word, the line or the quarter a walk stands on (RemoteFox 4 Nov 2026: "udělal bych to pozpátku,
ale všechno"; 3 Nov: "musíme najít něco co vygeneruje qokeedy i qokedy vedle sebe, protože v textu to definitivně je i za
sebou"; README data/results/2026-11-04_short_programs_eiclocks/).

Question  as short_programs.py: does a program of 1 to 3 scribe's steps, its copied piece written as it is or varied by the
          state of a clock (a register of the reading, never a free choice), read f58r into Latin better than the same
          pieces out of order?
Text      his reading of f58r through box.sources, unsure "defined", three paragraphs, words as chains of the wheel's units:
          never bare EVA. The universe holds the cuts and every e / i variation of every piece (Context.of(ei=True)).
Program   ei_step.ClockProgram; the families and their order in ei_clocks.py (bundled: short_programs_w2.json, the list of
          wave 2, and short_programs_w3ei.json, the patterns of the clock `quarter` kept per base).
Measure   scoring.score_program, as waves 1 and 2. Null: scoring.py (dealt, words, atoms), same program, same code.
Control   ei_clock_practical.py (README there, "Praktický test"); `--text plant` runs this very job on one plant.
Register  its own (this file and scoring.score_program): short_programs.py and short_programs_ei.py, their registrations
          and floors stay as they run. Verdict: short_programs_eiclock_floor.py.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_eiclock.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_eiclock.py run --family w3eifix_word2_ip1 --part 0 --parts 3 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_eiclock.py run --programs 'q1+opposite+find4+thread1+item~i+1@word:01'
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_eiclock.py jobs --kinds fixed > short_programs_w3eifix_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_eiclock.py cost
"""

from __future__ import annotations

import sys
import json
import argparse
from pathlib import Path

from box import report
from box import control
from box import sources
from box.score import search_result
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import ei_clocks as space
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_ei as wave2

SEED = lamac.SEED
WAVE_NAME = "w3ei"
# Seconds a program on one x86 core, one thread, per kind and clock: the cheap stage plus the share passing it times the
# full record (wave_cost.py --wave 3, results/2026-11-04_short_programs_eiclocks/wave_cost_run.txt, samples of 8 cheap and
# 3 full); fixed x word and walks x quarter from the wave's own jobs measured there ("Úlohy": 9.9 and 33.7 s, the samples
# said 13.1 and 35.7).
SECONDS_X86: dict[tuple[str, str], float] = {
    ("fixed", "letter"): 23.8,
    ("fixed", "word"): 9.9,
    ("fixed", "line"): 13.3,
    ("cuts", "letter"): 54.9,
    ("cuts", "word"): 40.3,
    ("cuts", "line"): 40.7,
    ("walks", "letter"): 17.5,
    ("walks", "word"): 19.3,
    ("walks", "line"): 39.8,
    ("walks", "quarter"): 33.7,
    ("driven", "quarter"): 16.5,
}
PREDICTION = """\
Plants (ei_clock_practical.py, before this job goes to the pool): the true program with its clock readable at place 1 of the
  screen over the families of wave 1 and wave 3; plants without a step read as before the clocks were added.
f58r: as waves 1 and 2, gain_order grows with the letters read whatever the program. No program with z >= 3 on both
  gains over its family is the expected answer; a candidate must then read a second page."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(),
    power=None,
    show=("gain_order", "gain_words", "gain_c_dealt", "gain_c_atoms", "z"),
    prediction=PREDICTION,
)
PLANT_PROGRAM = "q1+opposite+find4+thread1+item~i+1@word:01"


def main() -> None:
    args = parse_args()
    {"run": run, "list": write_list, "jobs": jobs, "cost": cost}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs", "cost"))
    p.add_argument("--family", default=None, help="run: the family's tag (w3eifix_word2_ip1)")
    p.add_argument("--part", type=int, default=None, help="run: every --parts-th program of the family from this one")
    p.add_argument("--parts", type=int, default=None, help="run: how many interleaved parts the family is cut into")
    p.add_argument("--programs", default="", help="run: programs by name, comma separated (a probe)")
    p.add_argument("--kinds", default=",".join(space.KINDS), help="jobs, cost: comma separated")
    p.add_argument("--clocks", default=",".join(space.CLOCKS), help="jobs, cost: comma separated")
    p.add_argument("--periods", default=",".join(map(str, space.PERIODS)), help="jobs, cost: comma separated")
    p.add_argument("--variations", default=",".join(space.VARIATIONS), help="jobs, cost: comma separated")
    p.add_argument("--text", choices=("manuscript", "plant"), default="manuscript")
    p.add_argument("--plant-program", default=PLANT_PROGRAM, help="the plant's program, with its clock")
    p.add_argument("--plant-seed", type=int, default=lamac.PLANT_SEED)
    p.add_argument("--unsure", choices=("defined",), default="defined", help="his _ in braces (box.sources)")
    p.add_argument("--hours", type=float, default=1.0, help="jobs: core-hours on x86 a job")
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs_eiclock", RULE, sc.score_program, seed=SEED, script=__file__)


def selected(args: argparse.Namespace) -> list[space.Family]:
    return space.families(
        tuple(args.kinds.split(",")),
        tuple(args.clocks.split(",")),
        tuple(int(x) for x in args.periods.split(",")),
        tuple(args.variations.split(",")),
    )


def write_list(args: argparse.Namespace) -> None:
    """The patterns of the clock `quarter` kept per walk's base and variation: scripts/short_programs_w3ei.json."""
    ctx = wave2.context(args.unsure)
    data: dict = {"variations": list(space.VARIATIONS), "quarter": {}}
    for variation in space.VARIATIONS:
        data["quarter"][variation] = [
            space.kept_quarter_patterns(ctx, base, variation) for base in space.walk_bases(variation)
        ]
    path = Path(__file__).resolve().parents[2] / space.W3_FILE
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    space.bundled.cache_clear()
    print(f"{path.name}:")
    for family in space.families():
        print(f"  {family.tag:28s} {space.size(family):7d} programs")


def chosen_programs(args: argparse.Namespace) -> list[ei.ClockProgram]:
    if args.programs:
        return [ei.program_named(name) for name in args.programs.split(",")]
    if args.family is None:
        raise ValueError("run takes --programs or --family")
    family = space.family_named(args.family)
    total = space.size(family)
    if args.parts is None:
        return space.programs(family, range(total))
    if not 0 <= (args.part or 0) < args.parts:
        raise ValueError(f"--part is one of 0 .. {args.parts - 1}, not {args.part}")
    return space.programs(family, range(args.part or 0, total, args.parts))


def plant_sections(ctx: sc.Context, args: argparse.Namespace) -> list:
    """The words of the job's plant: a favourable draw of the plant's program on its copy's book, written with its clock."""
    program = ei.program_named(args.plant_program)
    plain = pl.latin_letters(8000)
    copy = ctx.book(program.program)
    settings, permutation = pl.favourable_draw(copy, plain, args.plant_seed, program.program.walk)
    return write_plant(ctx, program, settings, plain, args.plant_seed, permutation).sections


def write_plant(ctx: sc.Context, program, settings: list[int], plain: list[int], seed: int, permutation, **scribe):
    """
    A plant of a program with or without a clock: plant.write, or ei_step.write for a register beside a walk.

    Raises:
        ValueError: The plain text ran out (too many letters fall into the gaps); a StopIteration would end the loop
            of a pool's imap silently.
    """
    try:
        return written(ctx, program, settings, plain, seed, permutation, **scribe)
    except StopIteration as e:
        raise ValueError(f"the plain text ran out writing {program.name}: too many letters fall into gaps") from e


def written(ctx: sc.Context, program, settings: list[int], plain: list[int], seed: int, permutation, **scribe):
    book = ctx.book(program)
    if isinstance(program, ei.ClockProgram) and isinstance(program.walk, ei.ClockWalk):
        made, _ = ei.write(
            ctx.universe,
            book,
            settings,
            pl.lengths_of(ctx.sections, scribe.get("foreign", 0.0)),
            plain,
            seed,
            program.program.walk,
            program.step,
            ctx.lines,
            permutation=permutation,
            **scribe,
        )
        return made
    return pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections, scribe.get("foreign", 0.0)),
        plain,
        seed,
        scribe.get("errors", 0.0),
        scribe.get("foreign", 0.0),
        scribe.get("units"),
        permutation,
        program.walk,
        ctx.lines,
    )


def run(args: argparse.Namespace) -> None:
    box = control_box()
    text = sources.page(rd.PAGE, unsure=args.unsure)
    print(box.header(sources.banner(text)), flush=True)
    programs = chosen_programs(args)
    ctx = wave2.context(args.unsure)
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


def seconds_of(family: space.Family) -> float:
    """Seconds a program of the family on one x86 core (SECONDS_X86 by kind and clock)."""
    key = (family.kind, family.clock)
    if key not in SECONDS_X86:
        raise ValueError(f"no measured seconds for {key}: wave_cost.py --wave 3 first")
    return SECONDS_X86[key]


def jobs(args: argparse.Namespace) -> None:
    """
    The job lines of the chosen families, about `--hours` core-hours on x86 each. A job takes every N-th program of its
    family (--part k --parts N): programs differ by tens of times in cost and the list is ordered.
    """
    for family in selected(args):
        parts = max(1, round(space.size(family) * seconds_of(family) / (args.hours * 3600)))
        for part in range(parts):
            print(
                f"short_programs_eiclock: run --family {family.tag} --part {part} --parts {parts} "
                f"--job short_programs_{family.tag}_{part:04d}"
            )


def cost(args: argparse.Namespace) -> None:
    """Programs and core-hours per family, then per kind x clock x period and per kind x clock."""
    total = 0.0
    by_clock: dict[str, list[float]] = {}
    for family in selected(args):
        n = space.size(family)
        hours = n * seconds_of(family) / 3600
        total += hours
        key = f"{family.kind} {family.clock_tag}"
        row = by_clock.setdefault(key, [0, 0.0])
        row[0] += n
        row[1] += hours
        print(f"  {family.tag:28s} {n:8d} programs {hours:9.1f} core-hours", flush=True)
    print("per kind x clock x period (all variations chosen):")
    for key, (n, hours) in by_clock.items():
        print(f"  {key:22s} {n:8d} programs {hours:9.1f} core-hours")
    print(f"everything chosen: {total:.1f} core-hours")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
