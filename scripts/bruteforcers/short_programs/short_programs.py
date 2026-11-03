"""
The first wave of short programs over f58r (RemoteFox 2 Nov 2026: "zkusit prostě programy délky 1-3 co nejsou úplně
retardované", "chci jednu stránku a pustit to na ní"; README.md beside this file, the VM2 brief,
docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md, "Požadavky 2. 11. 2026").

Question  Does a program of 1 to 3 scribe's steps, one per page, with a setting of the wheel per paragraph, read f58r
          into Latin better than the same pieces out of order?
Text      his reading of f58r through box.sources, unsure "defined" (no alternative with his _), three paragraphs, words
          as chains of the wheel's units (vm2.lattices, profile wheel): never bare EVA.
Measure   scoring.py: flat reading, then the straightener (substitution, settings, reading together); gain_order = the
          path's bits over the page minus the same on the pieces dealt among the read words, gain_words the same on the
          words dealt whole. Family z in the floor.
Null      scoring.py: `dealt` (the pieces out of order), `words` (the words out of order), `atoms` (the units out of
          order), same program, same code.
Control   gate.py on plants (the round trip); `--text plant` runs this very job on one.
Merges    programs with the same code book are read once; the alias count stands in the list (`list`). The Latin of the
          straightener in 23 letters, the reference languages in the 17 classes of the row.

Gap rule  the wave runs under `letter` (the agent's extension, a superset) and every record says whether the program also
          stands under his strict `setting` (strict_settings > 0) and whether the settings it chose do (strict_chosen).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py run --inputs quarter --first 0 --count 3 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py run --programs q2+thread4+item
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py jobs --inputs quarter > short_programs_w1_jobs.txt
"""

from __future__ import annotations

import sys
import json
import argparse
from pathlib import Path

import numpy as np

from box import job
from box import report
from box import control
from box import sources
from box.score import search_result
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc

SEED = 5802
WAVE_FILE = "short_programs_w1.json"
WAVE_NAME = "w1"
PREDICTION = """\
Plants (gate.py, before this job goes to the pool): the true program first by gain_order, its step switched off and other
  programs clearly below, the same pieces out of order no gain.
f58r: gain_order grows with the letters read for any program (the inner order of the manuscript's words, measured
  beforehand: +548 bits on q1+below+sign, +2 bits over the words dealt whole), so programs that output single signs top
  that table for that reason alone. No program with z >= 3 on both gains is the expected answer for a first wave of 1 to
  3 steps; a candidate must then read a second page."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(),
    power=None,
    show=("gain_order", "gain_words", "gain_c_dealt", "gain_c_atoms", "z"),
    prediction=PREDICTION,
)
SECONDS_X86 = {"quarter": 50.0, "any": 25.0, "walk": 150.0}
JOB_NAMES = {"quarter": "w1", "any": "w1any", "walk": "w1walk"}
PLANT_SEED = 1


def main() -> None:
    args = parse_args()
    {"run": run, "list": write_list, "jobs": jobs, "aims": count_aims}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs", "aims"))
    p.add_argument(
        "--inputs",
        choices=("quarter", "any", "walk", "all"),
        default="all",
        help="which programs of the list: one quarter, the quarter walking, or any (its own table, numbers inflated)",
    )
    p.add_argument("--first", type=int, default=0, help="run: the first program of those")
    p.add_argument("--count", type=int, default=0, help="run: how many programs of those")
    p.add_argument("--programs", default="", help="run: programs by name, comma separated (a probe)")
    p.add_argument("--text", choices=("manuscript", "plant"), default="manuscript")
    p.add_argument("--plant-program", default="q2+thread4+item", help="the plant's program")
    p.add_argument("--plant-seed", type=int, default=PLANT_SEED)
    p.add_argument(
        "--unsure",
        choices=("defined",),
        default="defined",
        help="his _ in braces (box.sources); the wildcard is wave 2, the lattice has no unit for it yet",
    )
    p.add_argument("--ties", default="language", help="straighten.TIES: who decides where signs write one piece")
    p.add_argument("--gap", choices=st.GAPS, default="letter", help="the gap rule of the list")
    p.add_argument("--cuts", choices=st.CUT_RULES, default=None, help="run: read through the cuts of this rule")
    p.add_argument("--aim", choices=st.AIMS, default="middle", help="run: where the thread lies on the row's sign")
    p.add_argument("--hours", type=float, default=0.5, help="jobs: core-hours on x86 a job")
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs", RULE, sc.score_program, seed=SEED, script=__file__)


def program_named(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def wave_programs(inputs: str = "all") -> list[dict]:
    """The bundled list of the wave (`list`), all or the programs of one kind of input; walks are never listed one by one."""
    programs = json.loads(job.bundle_file(WAVE_FILE).read_text())["programs"]
    return [p for p in programs if inputs == "all" or input_kind(p) == inputs]


def wave_bases() -> list[str]:
    """The steps and output every walk runs over: programs of `any`'s book, different even up to which quarter is first."""
    return json.loads(job.bundle_file(WAVE_FILE).read_text())["bases"]


def walk_program(walk: str, base: str) -> st.Program:
    return program_named(f"{walk}+{base}")


def walk_programs(first: int, count: int, max_period: int = st.MAX_PERIOD) -> list[st.Program]:
    """A slice of bases x walks, by index: a space of this size is generated, not stored."""
    bases = wave_bases()
    walks = st.walks(max_period)
    size = len(bases) * len(walks)
    return [
        walk_program(walks[k % len(walks)].name, bases[k // len(walks)])
        for k in range(first, min(size, first + count) if count else size)
    ]


def input_kind(program: dict) -> str:
    return "any" if program["choices"] > 1 else "quarter"


def base_of(program: st.Program) -> str:
    return "+".join(program.steps + (program.output,))


def rotations_fingerprint(book: np.ndarray) -> str:
    """The same for a book and its quarters turned: next2 only names another first quarter, and every walk has them all."""
    return min(st.fingerprint(np.roll(book, k, axis=2)) for k in range(st.QUARTERS))


def write_list(args: argparse.Namespace) -> None:
    """The distinct programs under the gap rule, cheapest first: scripts/short_programs_w1.json."""
    wheel = st.Wheel()
    composer = st.Composer(wheel)
    seen: dict[str, dict] = {}
    counts = {"on the row (rule P-A)": 0, "no setting": 0, "identity": 0, "same": 0}
    for program in st.programs(on_the_row=True):
        if not st.goes_through_another_ring(program.steps):
            counts["on the row (rule P-A)"] += 1
            continue
        book = composer.codebook(program, args.gap)
        if not (book >= 0).any():
            counts["no setting"] += 1
            continue
        if st.identity(wheel, book):
            counts["identity"] += 1
            continue
        print_of = st.fingerprint(book)
        if print_of in seen:
            counts["same"] += 1
            seen[print_of]["aliases"] += 1
            continue
        seen[print_of] = {
            "name": program.name,
            "cost": program.cost,
            "choices": program.choices,
            "settings": int((book >= 0).any((1, 2)).sum()),
            "strict_settings": int((book >= 0).any(2).all(1).sum()),
            "same_sign": st.finds_the_same_sign(program.steps),
            "aliases": 1,
        }
    programs = list(seen.values())
    bases: dict[str, str] = {}
    for p in programs:
        program = program_named(p["name"])
        if program.input == "any":
            bases.setdefault(rotations_fingerprint(composer.codebook(program, args.gap)), base_of(program))
    data = {
        "gap": args.gap,
        "angle_rings": st.angle_rings.fingerprint(),
        "counts": counts,
        "programs": programs,
        "bases": list(bases.values()),
    }
    path = Path(__file__).resolve().parents[2] / WAVE_FILE
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    strict = sum(p["strict_settings"] > 0 for p in programs)
    print(f"{path.name}: {len(programs)} programs ({strict} also under the strict rule), left out {counts}")
    print(f"bases of the walks: {len(bases)}; walks to period {st.MAX_PERIOD}: {len(st.walks())}")
    for period in (st.MAX_PERIOD, 5, 6, 8):
        print(
            f"  period up to {period}: {st.walk_counts(period)}, programs {len(bases) * sum(st.walk_counts(period).values())}"
        )


def count_aims(args: argparse.Namespace) -> None:
    """What the aim of the thread costs: over every program of 1 to 3 steps per aim, what lives and how many letters fall out."""
    print(
        "aim | programs with a setting | distinct books | settings alive, mean | letters in a gap, mean over live settings"
    )
    for aim in st.AIMS:
        wheel = st.Wheel(aim)
        composer = st.Composer(wheel)
        alive = settings_alive = 0
        gap_share = 0.0
        prints: set[str] = set()
        total = 0
        for program in st.programs():
            if program.input == "any":
                continue
            total += 1
            book = composer.codebook(program, args.gap)
            live = (book >= 0).any((1, 2))
            if not live.any():
                continue
            alive += 1
            settings_alive += int(live.sum())
            gap_share += float((book[live] < 0).all(2).mean())
            prints.add(st.fingerprint(book))
        print(
            f"{aim:8s} | {alive} of {total} | {len(prints)} | {settings_alive / max(1, alive):.1f} | {gap_share / max(1, alive):.3f}",
            flush=True,
        )


def chosen_programs(args: argparse.Namespace) -> list[st.Program]:
    if args.programs:
        return [program_named(name) for name in args.programs.split(",")]
    if args.inputs == "walk":
        return walk_programs(args.first, args.count)
    wave = wave_programs(args.inputs)
    end = args.first + args.count if args.count else len(wave)
    return [program_named(p["name"]) for p in wave[args.first : end]]


def plant_sections(ctx: sc.Context, args: argparse.Namespace) -> list:
    """The words of the job's plant: the gate's favourable draw of the plant's program."""
    book = ctx.composer.codebook(program_named(args.plant_program), args.gap)
    plain = pl.latin_letters(8000)
    settings, permutation = pl.favourable_draw(book, plain, args.plant_seed)
    return pl.write(
        ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain, args.plant_seed, permutation=permutation
    ).sections


def run(args: argparse.Namespace) -> None:
    box = control_box()
    text = sources.page(rd.PAGE, unsure=args.unsure)
    print(box.header(sources.banner(text)), flush=True)
    ctx = sc.Context.of(
        rd.manuscript_sections(rd.PAGE, args.unsure),
        wheel=st.Wheel(args.aim),
        ties=args.ties,
        cuts=args.cuts,
        lines=rd.manuscript_lines(rd.PAGE, args.unsure),
    )
    if args.text == "plant":
        ctx = ctx.with_page(plant_sections(ctx, args))
    programs = chosen_programs(args)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "text": args.text,
        "unsure": args.unsure,
        "gap": args.gap,
        "ties": args.ties,
        "cuts": args.cuts,
        "aim": args.aim,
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
        book = (
            ctx.composer.cut_book(program, args.cuts, args.gap)
            if args.cuts
            else ctx.composer.codebook(program, args.gap)
        )
        got, _ = sc.score_program(ctx, program, book)
        record["records"].append(got)
        print(summary_line(got), flush=True)
        progress.advance(1, program.name)
    record["finished"] = True
    record["dropped"] = dropped_counts(record["records"])
    print(f"cheap stage: {record['dropped']} of {len(record['records'])} programs", flush=True)
    progress.finish()
    checkpoint()


def summary_line(got: dict) -> str:
    text = got["text"]
    seconds = sum(got["seconds"].values())
    if got["dropped"]:
        return f"{got['program']:34s} letters {text['letters']:5d} DROPPED {got['dropped']} shape {got['shape']} {seconds:.1f}s"
    return f"{got['program']:34s} letters {text['letters']:5d} V {text['V']} C {text['C']} gain_order {got['gain_order']} gain_words {got['gain_words']} gain_c dealt {got['gain_c_dealt']} atoms {got['gain_c_atoms']} strict {got['strict_settings']} {seconds:.0f}s"


def dropped_counts(records: list[dict]) -> dict[str, int]:
    """How many programs the cheap stage stopped, per reason."""
    counts: dict[str, int] = {}
    for got in records:
        if got["dropped"]:
            counts[got["dropped"]] = counts.get(got["dropped"], 0) + 1
    return counts


def load(path: Path | None, registration: str, name: str | None) -> dict | None:
    """A checkpoint this job already wrote, only under the same registration."""
    if path is not None and name is not None:
        job.pull_checkpoint(path)
    if path is None or not path.exists():
        return None
    record = json.loads(path.read_text())
    if record.get("registration") != registration:
        print(
            f"{path}: registration {str(record.get('registration'))[:12]}, not {registration[:12]}: starts afresh",
            file=sys.stderr,
            flush=True,
        )
        return None
    return record


def jobs(args: argparse.Namespace) -> None:
    """The job lines of one kind of input: lists of programs, about `--hours` core-hours on x86 each, cheapest first."""
    if args.inputs == "all":
        raise ValueError("jobs are written per kind of input: --inputs quarter or --inputs any")

    per_job = max(1, round(args.hours * 3600 / SECONDS_X86[args.inputs]))
    if args.inputs == "walk":
        wave = range(len(wave_bases()) * len(st.walks()))
    else:
        wave = wave_programs(args.inputs)
    for number, first in enumerate(range(0, len(wave), per_job)):
        count = min(per_job, len(wave) - first)
        print(
            f"short_programs: run --inputs {args.inputs} --first {first} --count {count} --job short_programs_{JOB_NAMES[args.inputs]}_{number:04d}"
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
