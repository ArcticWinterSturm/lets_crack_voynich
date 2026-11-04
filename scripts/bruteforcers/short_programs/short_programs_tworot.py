"""
Wave 4 of the short programs over f58r: two turned discs against a static ring 1 (two_turns.py; RemoteFox 4 Nov 2026:
"jeden je staticky na špalku, dva pod ním rotují. zatím jsme zkoušeli jen rotaci dvou"; README
data/results/2026-11-04_short_programs_tworot/).

Question  as short_programs.py: does a program of 1 to 3 scribe's steps read f58r into Latin better than the same pieces
          out of order, when the wheel stands per paragraph with two turned discs (1|2|34, 1|23|4, 12|3|4), or with
          one turn per paragraph and the row-aimed disc stepping by quarters on a mark of the text?
Text      his reading of f58r through box.sources, unsure "defined", three paragraphs, words as chains of the wheel's units:
          never bare EVA. The wheel with the tables of the fixed cuts.
Program   two_turns.TwoTurnProgram: a program of wave 1's list (or of the fixed cuts' list) under a layout's two turns,
          only where its tables follow two angles (two_turns.angles_of; a table that follows one pair is a program with
          one turn, one that follows the two turns added is one angle with more choices: family sum, counted by `list`).
          Twin settings (the same table) are one setting of the reading (two_turns.Distinct).
          Driven: one turn per paragraph, the other a phase of four quarters a walk moves (two_turns.VISIBLE, HIDDEN).
Measure   scoring.score_program, as waves 1 to 3, over the Distinct book; the record adds `positions` (the first twin of
          each paragraph's setting) and their description. Null: scoring.py (dealt, words, atoms), same program, code.
Control   tworot_practical.py (plants written with two turns on favourable and valid draws, the cracker over programs of
          one and of two turns; plants of one turn over the same screen).
Families  w4rotpara (two angles: whole items, sign, run on a fixed quarter), w4rotsum (one angle, the turns added),
          w4rotany (`any`), w4rotcut_<rule> (fixed cuts), w4rotvis (driven turn, visible walks), w4rothid (driven turn,
          hidden walks), each per layout.
Register  its own (this file and scoring.score_program): the registrations of waves 1 to 3 stay. Verdict: the floor of
          wave 1 over these checkpoints is not built (a setting's description needs two_turns).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_tworot.py list --workers 3
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_tworot.py run --family para:1-2-34 --part 0 --parts 4 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_tworot.py run --programs 'q1+thread1+thread4+item^1.2.34'
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_tworot.py cost --workers 2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_tworot.py jobs --kind para > short_programs_w4rotpara_jobs.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
import resource
import statistics
import multiprocessing
from pathlib import Path

import numpy as np

from box import job
from box import report
from box import control
from box import sources
from box.wheel import geometry_vm as geo
from box.score import search_result
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import two_turns as tt
from bruteforcers.short_programs import short_programs as lamac

SEED = lamac.SEED
WAVE_NAME = "w4rot"
LIST_FILE = "short_programs_w4rot.json"
SECONDS_FILE = "short_programs_w4rot_seconds.json"
KINDS = ("para", "sum", "any", "cut", "vis", "hid")
JOB_TAGS = {"1|2|34": "1-2-34", "1|23|4": "1-23-4", "12|3|4": "12-3-4", "1|2|34q": "1-2-34q", "1|23|4q": "1-23-4q"}
PLANT_PROGRAM = "q1+thread1+thread4+item^1.2.34"
PREDICTION = """\
Plants (tworot_practical.py, before this job goes to the pool): a text written with two turns readable on the screen of
  programs of one and two turns, on favourable draws at least; plants of one turn not worse than without the two-turn
  programs beside them.
f58r: as waves 1 to 3, gain_order grows with the letters read whatever the program, and two turns read more words than
  one (more tables), so V is higher for that reason alone. No program with z >= 3 on both gains over its family is the
  expected answer; a candidate must then read a second page."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(),
    power=None,
    show=("gain_order", "gain_words", "gain_c_dealt", "gain_c_atoms", "z"),
    prediction=PREDICTION,
)
COST_FILTER = 6
COST_SCORE = 2
COST_SEED = 7


def main() -> None:
    args = parse_args()
    {"run": run, "list": write_list, "jobs": jobs, "cost": cost}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs", "cost"))
    p.add_argument("--family", default=None, help="run: kind:layout-tag[:rule], e.g. para:1-2-34, cut:12-3-4:unit")
    p.add_argument("--kind", choices=KINDS, default=None, help="jobs: the kind whose families get job lines")
    p.add_argument("--part", type=int, default=None, help="run: every --parts-th program of the family from this one")
    p.add_argument("--parts", type=int, default=None, help="run: how many interleaved parts the family is cut into")
    p.add_argument("--programs", default="", help="run: programs by name, comma separated (a probe)")
    p.add_argument("--text", choices=("manuscript", "plant"), default="manuscript")
    p.add_argument("--plant-program", default=PLANT_PROGRAM)
    p.add_argument("--plant-seed", type=int, default=lamac.PLANT_SEED)
    p.add_argument("--unsure", choices=("defined",), default="defined", help="his _ in braces (box.sources)")
    p.add_argument("--hours", type=float, default=1.0, help="jobs: core-hours on x86 a job")
    p.add_argument("--workers", type=int, default=3, help="list, cost: processes")
    p.add_argument(
        "--tags", default="", help="cost: only these layout tags, comma separated (added to the seconds file)"
    )
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs_tworot", RULE, sc.score_program, seed=SEED, script=__file__)


def context(unsure: str = "defined", layouts: tuple[str, ...] = tt.SPACES) -> tt.Context:
    return tt.Context.of_turned(
        rd.manuscript_sections(unsure=unsure), lines=rd.manuscript_lines(unsure=unsure), layouts=layouts
    )


_LIST: dict = {}


def list_worker() -> None:
    _LIST["ctx"] = context()


def classify(task: tuple[str, str]) -> dict:
    """A program of wave 1 under a layout: which turns its tables follow, its distinct tables, plain and driven."""
    layout, name = task
    ctx = _LIST["ctx"]
    program = tt.TwoTurnProgram(lamac.program_named(name), layout)
    full = ctx.full_book(program)
    row = {"layout": layout, "name": name, "angles": tt.angles_of(full, layout), "print": st.fingerprint(full)}
    if row["angles"] in ("two", "sum"):
        row["distinct"] = len(tt.Distinct.of(full).first)
    if row["angles"] == "two" and program.input != "any":
        row["driven"] = len(tt.Distinct.of(tt.driven_book(full, layout)).first)
    return row


def write_list(args: argparse.Namespace) -> None:
    """
    The programs of two turns per layout (scripts/short_programs_w4rot.json) and the counts of the geometry: aims per
    pair, positions, distinct turns; per program what its tables follow; distinct tables per program.
    """
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    print("layout | aims pair 1 (beaks -> target ring) | aims pair 2 | positions | distinct turn vectors (0.1 degree)")
    for layout in tt.SPACES:
        shifts = st.shifts_of(tt.positions(layout))
        vectors = len(np.unique(shifts.reshape(len(shifts), -1), axis=0))
        aims = [describe_pair(layout, pair) for pair in (1, 2)]
        print(f"{layout:8s} | {aims[0]} | {aims[1]} | {len(tt.positions(layout))} | {vectors}", flush=True)
    single = len([a for a in geo.ANCHORS if a.ring in (2, 3, 4)]) * len(geo.wheel_items()[1])
    print(f"1|234 (one turn, not in steps.settings): {single} aims (every beak of 2, 3, 4 at the items of ring 1)")

    programs = [p["name"] for p in lamac.wave_programs()]
    heads = sorted({head_of(name) for name in programs})
    items = [f"{head}+item" for head in heads]
    tasks = [(layout, name) for layout in tt.SPACES for name in dict.fromkeys(programs + items)]
    with multiprocessing.Pool(args.workers, list_worker, maxtasksperchild=200) as pool:
        rows = list(pool.imap(classify, tasks, chunksize=8))

    data: dict = {"angle_rings": st.angle_rings.fingerprint(), "layouts": {}}
    by = {(r["layout"], r["name"]): r for r in rows}
    print("\nlayout | programs of wave 1 by what their tables follow | aliases merged (two angles, sum)")
    for layout in tt.SPACES:
        mine = [by[(layout, name)] for name in programs]
        counts = {kind: sum(r["angles"] == kind for r in mine) for kind in ("two", "sum", "pair 1", "pair 2", "none")}
        kept, aliases = {}, {}
        for kind in ("two", "sum"):
            seen: dict[str, dict] = {}
            aliases[kind] = 0
            for row in (r for r in mine if r["angles"] == kind):
                if row["print"] in seen:
                    aliases[kind] += 1
                    continue
                seen[row["print"]] = row
            kept[kind] = list(seen.values())
        two_heads = sorted(head for head in heads if by[(layout, f"{head}+item")]["angles"] == "two")
        data["layouts"][layout] = {
            "counts": counts,
            "aliases": aliases,
            "programs": [
                {"name": r["name"], "distinct": r["distinct"], "driven": r.get("driven")} for r in kept["two"]
            ],
            "sum": [{"name": r["name"], "distinct": r["distinct"]} for r in kept["sum"]],
            "cut_heads": two_heads,
        }
        print(f"{layout:7s} | {counts} | {aliases}", flush=True)
        print("  two angles:", flush=True)
        print_distribution(layout, kept["two"])
        print("  one angle, the sum of the two turns:", flush=True)
        print_distribution(layout, kept["sum"])
    cut_counts = cut_programs_per_layout(data)
    print("\nfixed cuts of two angles (programs of the cut list whose input and steps have two angles with `item`):")
    for layout, count in cut_counts.items():
        print(f"  {layout:7s} {count}")
    path = Path(__file__).resolve().parents[2] / LIST_FILE
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"{path.name}: written", flush=True)


def describe_pair(layout: str, pair: int) -> str:
    choices = tt.pair_choices(layout, pair)
    if choices[0][1] is None:
        return f"{len(choices)} (ring 1 against the row: {', '.join(f'{label} {turn:+.2f}' for turn, _, label in choices)})"
    aims = [aim for _, aim, _ in choices]
    beaks = sorted({f"r{a.anchor.ring}:{a.anchor.place}" for a in aims})
    return f"{len(aims)} ({len(beaks)} beaks {' '.join(beaks)} -> ring {tt.target_ring(layout, pair)})"


def print_distribution(layout: str, kept: list[dict]) -> None:
    """Distinct tables per program, fixed quarter and `any` apart, and of the driven book."""
    for label, rows in (
        ("fixed quarter", [r for r in kept if not r["name"].startswith("any")]),
        ("any", [r for r in kept if r["name"].startswith("any")]),
    ):
        values = sorted(r["distinct"] for r in rows)
        if not values:
            continue
        print(
            f"    {label}: {len(values)} programs, distinct tables median {statistics.median(values):.0f}, "
            f"90 % {values[int(0.9 * (len(values) - 1))]}, max {values[-1]}, sum {sum(values)}",
            flush=True,
        )
    driven = sorted(r["driven"] for r in kept if r.get("driven") is not None)
    if driven:
        print(
            f"    driven turn (base settings x 4 quarters): median {statistics.median(driven):.0f}, max {driven[-1]}",
            flush=True,
        )


def head_of(name: str) -> str:
    return "+".join(name.split("+")[:-1])


def cut_programs_per_layout(data: dict) -> dict[str, int]:
    return {layout: len(cut_programs(layout, data)) for layout in tt.SPACES}


def cut_programs(layout: str, data: dict | None = None, rule: str | None = None, inputs: str = "quarter") -> list[str]:
    """The fixed cuts' programs (one input) whose input and steps follow both turns of the layout with `item`."""
    data = data or bundled()
    heads = set(data["layouts"][layout]["cut_heads"])
    rules = st.FIXED_CUTS if rule is None else (rule,)
    return [p["name"] for r in rules for p in lamac.wave_programs(inputs, r) if head_of(p["name"]) in heads]


def bundled() -> dict:
    return json.loads(job.bundle_file(LIST_FILE).read_text())


def family_programs(family: str, data: dict | None = None) -> list[tt.TwoTurnProgram]:
    """
    The programs of a family, kind:tag[:rule]: para (two angles, fixed quarter, item / sign / run), sum (one angle, the
    two turns added, fixed quarter), any (two angles), cut (a fixed cut, two angles), vis and hid (two angles, fixed
    quarter, each driven walk of two_turns.VISIBLE or HIDDEN).
    """
    data = data or bundled()
    kind, tag, *rule = family.split(":")
    layout = layout_of_job_tag(tag)
    listed = data["layouts"][layout]["programs"]
    fixed = [p["name"] for p in listed if not p["name"].startswith("any")]
    if kind == "para":
        names = [(n, None) for n in fixed]
    elif kind == "sum":
        names = [(p["name"], None) for p in data["layouts"][layout]["sum"] if not p["name"].startswith("any")]
    elif kind == "any":
        names = [(p["name"], None) for p in listed if p["name"].startswith("any")]
    elif kind == "cut":
        names = [(n, None) for n in cut_programs(layout, data, rule[0])]
    elif kind in ("vis", "hid"):
        walks = tt.VISIBLE if kind == "vis" else tt.HIDDEN
        names = [(n, w) for n in fixed for w in walks]
    else:
        raise ValueError(f"family kind is one of {KINDS}, not {kind!r}")
    return [tt.TwoTurnProgram(lamac.program_named(n), layout, w) for n, w in names]


def layout_of_job_tag(tag: str) -> str:
    found = [layout for layout, t in JOB_TAGS.items() if t == tag]
    if not found:
        raise ValueError(f"no layout tag {tag!r}: one of {', '.join(JOB_TAGS.values())}")
    return found[0]


def families(kind: str) -> list[str]:
    if kind == "cut":
        return [f"cut:{tag}:{rule}" for tag in JOB_TAGS.values() for rule in st.FIXED_CUTS]
    return [f"{kind}:{tag}" for tag in JOB_TAGS.values()]


def chosen_programs(args: argparse.Namespace) -> list[tt.TwoTurnProgram]:
    if args.programs:
        return [tt.program_named(name) for name in args.programs.split(",")]
    if args.family is None:
        raise ValueError("run takes --programs or --family kind:tag[:rule]")
    programs = family_programs(args.family)
    if args.parts is None:
        return programs
    if not 0 <= (args.part or 0) < args.parts:
        raise ValueError(f"--part is one of 0 .. {args.parts - 1}, not {args.part}")
    return programs[args.part or 0 :: args.parts]


def plant_sections(ctx: tt.Context, args: argparse.Namespace) -> list:
    """The words of the job's plant: a favourable draw of the plant's program."""
    program = tt.program_named(args.plant_program)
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
    ctx = context(args.unsure, tuple(dict.fromkeys(p.layout for p in programs)))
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
        got |= positions_of(ctx, program, got)
        record["records"].append(got)
        print(lamac.summary_line(got), flush=True)
        progress.advance(1, program.name)
    record["finished"] = True
    record["dropped"] = lamac.dropped_counts(record["records"])
    print(f"cheap stage: {record['dropped']} of {len(record['records'])} programs", flush=True)
    progress.finish()
    checkpoint()


def positions_of(ctx: tt.Context, program: tt.TwoTurnProgram, got: dict) -> dict:
    """The distinct tables of the program and, per paragraph, the first twin of its setting and its description."""
    distinct = ctx.distinct(program)
    chosen = got["text"].get("settings") or []
    out = {"distinct": len(distinct.first), "visible": program.visible, "positions": [], "described": []}
    for t in chosen:
        if t < 0:
            out["positions"].append(-1)
            out["described"].append("nothing read")
            continue
        first = int(distinct.first[t])
        out["positions"].append(first)
        if program.drive is None:
            out["described"].append(tt.positions(program.layout)[first].describe())
        else:
            out["described"].append(tt.describe_driven(program.layout, first))
    return out


def job_prefix(family: str) -> str:
    """The family part of a job's name (rodiny.toml): w4rotpara_1-2-34, w4rotcut_12-3-4_unit, w4rotvis_1-23-4."""
    kind, tag, *rule = family.split(":")
    return f"{WAVE_NAME}{kind}_{tag}" + (f"_{rule[0]}" if rule else "")


def seconds_of() -> dict[str, float]:
    return json.loads(job.bundle_file(SECONDS_FILE).read_text())


def jobs(args: argparse.Namespace) -> None:
    """The job lines of every family of a kind, about --hours core-hours on x86 each, interleaved (--part k --parts N)."""
    if args.kind is None:
        raise ValueError(f"jobs are written per kind: --kind one of {KINDS}")
    seconds = seconds_of()
    data = bundled()
    for family in families(args.kind):
        count = len(family_programs(family, data))
        if not count:
            continue
        parts = max(1, round(count * seconds[seconds_key(family)] / (args.hours * 3600)))
        for part in range(parts):
            print(
                f"short_programs_tworot: run --family {family} --part {part} --parts {parts} "
                f"--job short_programs_{job_prefix(family)}_{part:04d}"
            )


def seconds_key(family: str) -> str:
    """Seconds are measured per kind and layout; a fixed cut takes its layout's cut seconds."""
    kind, tag, *_ = family.split(":")
    return f"{kind}:{tag}"


_COST: dict = {}


def cost_worker() -> None:
    _COST["ctx"] = context()


def cheap_of(name: str) -> tuple[str, float, str | None, int]:
    ctx = _COST["ctx"]
    program = tt.program_named(name)
    started = time.perf_counter()
    book = ctx.book(program)
    if not (book >= 0).any():
        return name, time.perf_counter() - started, "no setting", 0
    shape = sc.output_shape(sc.flat_reading(ctx, book, program, ctx.reader(program)))
    return name, time.perf_counter() - started, sc.why_dropped(shape), len(book)


def score_of(name: str) -> tuple[float, int]:
    started = time.perf_counter()
    sc.score_program(_COST["ctx"], tt.program_named(name))
    return time.perf_counter() - started, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


def cost(args: argparse.Namespace) -> None:
    """
    Core-hours per kind and layout on one x86 core: the cheap stage on COST_FILTER programs of each, the full record on
    COST_SCORE live programs of each. Fixed cuts sampled over their rules. Writes scripts/short_programs_w4rot_seconds.json.
    """
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    rng = random.Random(COST_SEED)
    data = bundled()
    samples: dict[str, tuple[int, list[str]]] = {}
    tags = args.tags.split(",") if args.tags else list(JOB_TAGS.values())
    for kind in KINDS:
        for tag in tags:
            key = f"{kind}:{tag}"
            members = [p.name for f in families(kind) if f.startswith(f"{key}") for p in family_programs(f, data)]
            rng.shuffle(members)
            samples[key] = (len(members), members[:COST_FILTER])
    with multiprocessing.Pool(args.workers, cost_worker, maxtasksperchild=20) as pool:
        cheap = dict(zip(samples, pool.map(cheap_many, [names for _, names in samples.values()])))
        live = {key: [c[0] for c in rows if c[2] is None] for key, rows in cheap.items()}
        to_score = [(key, name) for key, names in live.items() for name in names[:COST_SCORE]]
        scored: dict[str, list[tuple[float, int]]] = {}
        for (key, _), got in zip(to_score, pool.map(score_of, [n for _, n in to_score])):
            scored.setdefault(key, []).append(got)
    path = Path(__file__).resolve().parents[2] / SECONDS_FILE
    out: dict[str, float] = json.loads(path.read_text()) if args.tags and path.exists() else {}
    total = 0.0
    print("family | programs | cheap s, distinct tables, passes | full s (programs), peak MB | core-hours")
    for key, (count, names) in samples.items():
        rows = cheap[key]
        if not rows:
            continue
        share = len(live[key]) / len(rows)
        cheap_s = sum(c[1] for c in rows) / len(rows)
        tables = statistics.median([c[3] for c in rows])
        full_rows = scored.get(key, [])
        full = statistics.mean([s for s, _ in full_rows]) if full_rows else 0.0
        peak = max((m for _, m in full_rows), default=0)
        per = cheap_s + share * full
        out[key] = round(per, 1)
        hours = count * per / 3600
        total += hours
        print(
            f"{key:14s} {count:6d} | {cheap_s:6.2f} s, {tables:5.0f}, {share:.2f} | {full:6.0f} s ({len(full_rows)}), {peak} MB | {hours:8.1f}",
            flush=True,
        )
    print(f"everything: {total:.0f} core-hours", flush=True)
    path.write_text(json.dumps(out, indent=0, sort_keys=True) + "\n")


def cheap_many(names: list[str]) -> list[tuple[str, float, str | None, int]]:
    return [cheap_of(name) for name in names]


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
