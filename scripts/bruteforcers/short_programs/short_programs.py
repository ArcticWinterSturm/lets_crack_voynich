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

Wave 1 (RemoteFox 3 Nov 2026: "jo, pusť. zkusíme"): whole items in one quarter, `any`, the walks `para`, +1 / -1 / +2
by letter, word or line (`step`) and the driven ones; the fixed cuts by the thread and the windows (WAVE1_RULES, the
list short_programs_w1cut.json of cut_families.py) in one quarter and `any`; `para` over the bases with those cuts.
Rule P-A holds in both lists. Not in it: cuts by a length from the item's edge, cycles and sequences of quarters, cuts
driven by a state, the e/i step, free cuts, a scribe's tolerance.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py run --inputs quarter --first 0 --count 3 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py run --inputs walk --walks para --rule unit --first 0 --count 3 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py run --programs q2+thread4+item
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py jobs --inputs quarter > short_programs_w1_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py jobs --inputs walk --walks step > short_programs_w1step_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py jobs --inputs quarter,any --rule wave1 > short_programs_w1cut_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs.py jobs --inputs walk --walks para --rule wave1 > short_programs_w1cutpara_jobs.txt
"""

from __future__ import annotations

import sys
import json
import argparse
import functools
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
CUT_FILE = "short_programs_w1cut.json"
KINDS = ("quarter", "any", "walk")
WALK_SETS = ("all", "para", "step", "driven")
WAVE1_RULES = st.BY_THREAD + tuple(f"w{w}" for w in st.WINDOWS)
# Seconds a program on one x86 core, one thread: the cheap stage plus the share passing it (wave_cost_run.txt,
# cost_run.txt) times a full record as the wave's own jobs measured it (results/2026-11-03_short_programs_walks/
# wave1_probe: a walk ~150 s, a fixed cut ~105 s, a whole item in one quarter ~1.4x the cost run's).
SECONDS_X86 = {"quarter": 22.0, "any": 13.0, "all": 150.0, "para": 46.0, "step": 49.0, "driven": 60.0}
SECONDS_CUT = {
    "before": 74.0,
    "after": 64.0,
    "beforex": 21.0,
    "afterx": 42.0,
    "unit": 106.0,
    "unitbefore": 43.0,
    "unitafter": 95.0,
    "wnext2": 95.0,
    "wprev2": 95.0,
    "waround3": 106.0,
    "para": 61.0,
}
JOB_NAMES = {"quarter": "w1", "any": "w1any", "all": "w1walk", "para": "w1para", "step": "w1step", "driven": "w1drive"}
PLANT_SEED = 1


def main() -> None:
    args = parse_args()
    {"run": run, "list": write_list, "jobs": jobs, "aims": count_aims}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs", "aims"))
    p.add_argument(
        "--inputs",
        default="all",
        help="which programs of the list: quarter (one quarter), walk (the quarter walking), any (its own table, numbers "
        "inflated) or all; jobs takes a comma separated list",
    )
    p.add_argument(
        "--walks", choices=WALK_SETS, default="all", help="--inputs walk: para, step (+1, -1, +2), driven or all"
    )
    p.add_argument(
        "--rule",
        default=None,
        help="a fixed cut as the output (the list short_programs_w1cut.json, the wheel with its tables); jobs takes a "
        "comma separated list or wave1",
    )
    p.add_argument("--first", type=int, default=0, help="run: the first program of those")
    p.add_argument("--count", type=int, default=0, help="run: how many programs of those")
    p.add_argument(
        "--part",
        type=int,
        default=None,
        help="run: every --parts-th program from this one (a job of the wave: each job a mix of the whole list)",
    )
    p.add_argument("--parts", type=int, default=None, help="run: how many interleaved parts the list is cut into")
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
    p.add_argument("--hours", type=float, default=1.0, help="jobs: core-hours on x86 a job")
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs", RULE, sc.score_program, seed=SEED, script=__file__)


def program_named(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


@functools.cache
def bundled(name: str) -> dict:
    return json.loads(job.bundle_file(name).read_text())


def wave_programs(inputs: str = "all", rule: str | None = None) -> list[dict]:
    """
    The bundled list of the wave (`list`), all or the programs of one kind of input; walks are never listed one by one.
    rule: the programs whose output is that fixed cut (cut_families.py list).
    """
    if rule is None:
        programs = bundled(WAVE_FILE)["programs"]
    else:
        programs = [p for p in bundled(CUT_FILE)["programs"] if p["rule"] == rule]
    return [p for p in programs if inputs == "all" or input_kind(p) == inputs]


def wave_bases(rule: str | None = None) -> list[str]:
    """
    The steps and output every walk runs over: programs of `any`'s book, different even up to which quarter is first.
    rule: the bases whose output is that fixed cut.
    """
    if rule is None:
        return bundled(WAVE_FILE)["bases"]
    return [b for b in bundled(CUT_FILE)["bases"] if b.endswith(f"+{rule}")]


def wave_walks(which: str = "all", max_period: int = st.MAX_PERIOD) -> list[st.Walk]:
    """The walks of one set: every walk, `para`, the +1 / -1 / +2 walks by letter, word or line, the driven ones."""
    walks = st.walks(max_period)
    if which == "all":
        return walks
    keep = {
        "para": lambda w: w.name == "para",
        "step": lambda w: w.drive is None and w.name.split(".")[0] in st.DELTAS,
        "driven": lambda w: w.drive is not None,
    }[which]
    return [w for w in walks if keep(w)]


def walk_program(walk: str, base: str) -> st.Program:
    return program_named(f"{walk}+{base}")


def walk_programs(
    first: int, count: int, which: str = "all", rule: str | None = None, max_period: int = st.MAX_PERIOD
) -> list[st.Program]:
    """A slice of bases x walks, by index: a space of this size is generated, not stored."""
    size = walk_space(which, rule, max_period)
    return walk_programs_at(range(first, min(size, first + count) if count else size), which, rule, max_period)


def walk_space(which: str = "all", rule: str | None = None, max_period: int = st.MAX_PERIOD) -> int:
    return len(wave_bases(rule)) * len(wave_walks(which, max_period))


def walk_programs_at(
    indices: range, which: str = "all", rule: str | None = None, max_period: int = st.MAX_PERIOD
) -> list[st.Program]:
    bases = wave_bases(rule)
    walks = wave_walks(which, max_period)
    return [walk_program(walks[k % len(walks)].name, bases[k // len(walks)]) for k in indices]


def rules_of(value: str | None) -> list[str | None]:
    """--rule: none (whole items), one fixed cut, a comma separated list, or wave1 (WAVE1_RULES)."""
    if value is None:
        return [None]
    rules = list(WAVE1_RULES) if value == "wave1" else value.split(",")
    unknown = [r for r in rules if r not in st.FIXED_CUTS]
    if unknown:
        raise ValueError(f"--rule takes fixed cuts {st.FIXED_CUTS}, not {unknown}")
    return rules


def kinds_of(value: str) -> list[str]:
    kinds = list(KINDS) if value == "all" else value.split(",")
    unknown = [k for k in kinds if k not in KINDS]
    if unknown:
        raise ValueError(f"--inputs takes {KINDS} or all, not {unknown}")
    return kinds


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
    rules = rules_of(args.rule)
    if len(rules) != 1:
        raise ValueError(f"run takes one fixed cut, not {args.rule!r}")
    (rule,) = rules
    interleaved = args.parts is not None
    if interleaved and not 0 <= (args.part or 0) < args.parts:
        raise ValueError(f"--part is one of 0 .. {args.parts - 1}, not {args.part}")
    if args.inputs == "walk":
        if interleaved:
            return walk_programs_at(range(args.part, walk_space(args.walks, rule), args.parts), args.walks, rule)
        return walk_programs(args.first, args.count, args.walks, rule)
    if args.inputs != "all":
        kinds_of(args.inputs)
    wave = wave_programs(args.inputs, rule)
    if interleaved:
        return [program_named(p["name"]) for p in wave[args.part :: args.parts]]
    end = args.first + args.count if args.count else len(wave)
    return [program_named(p["name"]) for p in wave[args.first : end]]


def has_fixed_cuts(programs: list[st.Program]) -> bool:
    """A fixed cut as an output needs the wheel with the cuts' tables (a larger universe); the floor builds the same."""
    return any(p.output in st.FIXED_CUTS for p in programs)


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
    programs = chosen_programs(args)
    fixed_cuts = has_fixed_cuts(programs)
    if fixed_cuts and args.cuts:
        raise ValueError("a fixed cut as the output and --cuts (reading through cuts) are two different wheels")
    ctx = sc.Context.of(
        rd.manuscript_sections(rd.PAGE, args.unsure),
        wheel=st.Wheel(args.aim, fixed_cuts=fixed_cuts),
        ties=args.ties,
        cuts=args.cuts,
        lines=rd.manuscript_lines(rd.PAGE, args.unsure),
    )
    if args.text == "plant":
        ctx = ctx.with_page(plant_sections(ctx, args))
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "text": args.text,
        "unsure": args.unsure,
        "gap": args.gap,
        "ties": args.ties,
        "cuts": args.cuts,
        "fixed_cuts": fixed_cuts,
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


def job_prefix(kind: str, walks: str, rule: str | None) -> str:
    """
    The family part of a job's name (docs/distributed/rodiny/rodiny.toml): w1, w1any, w1para, w1step, w1drive for whole
    items; w1cut_<rule>, w1cutany_<rule>, w1cutpara_<rule> for a fixed cut.
    """
    key = walks if kind == "walk" else kind
    if rule is None:
        return JOB_NAMES[key]
    return {"quarter": "w1cut", "any": "w1cutany"}.get(key, f"w1cut{key}") + f"_{rule}"


def seconds_x86(kind: str, walks: str, rule: str | None) -> float:
    key = walks if kind == "walk" else kind
    if rule is None:
        return SECONDS_X86[key]
    if kind == "walk":
        if key not in SECONDS_CUT:
            raise ValueError(f"no measured cost of the walks {key!r} over the bases with a fixed cut")
        return SECONDS_CUT[key]
    return SECONDS_CUT[rule]


def jobs(args: argparse.Namespace) -> None:
    """
    The job lines of kinds of input and rules, about `--hours` core-hours on x86 each. A job takes every N-th program of
    its list (--part k --parts N): programs differ by tens of times in cost (a `sign` passes the cheap stage and is read
    for minutes, most `item` programs are dropped in a second) and the list is ordered, so a slice would not be a mix.
    """
    if args.inputs == "all":
        raise ValueError("jobs are written per kind of input: --inputs quarter, any, walk or a list of them")
    for rule in rules_of(args.rule):
        for kind in kinds_of(args.inputs):
            if kind == "walk":
                size = walk_space(args.walks, rule)
                options = f"--inputs walk --walks {args.walks}"
            else:
                size = len(wave_programs(kind, rule))
                options = f"--inputs {kind}"
            if rule is not None:
                options += f" --rule {rule}"
            parts = max(1, round(size * seconds_x86(kind, args.walks, rule) / (args.hours * 3600)))
            prefix = job_prefix(kind, args.walks, rule)
            for part in range(parts):
                print(
                    f"short_programs: run {options} --part {part} --parts {parts} --job short_programs_{prefix}_{part:04d}"
                )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
