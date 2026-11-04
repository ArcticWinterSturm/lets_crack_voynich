"""
Test A of the note docs/pozorovani/kolo_pouziti_2026-11-04.md: the programs of wave 1 read over f66r line by line, and
the settings they choose set against the column of signs beside the lines (f66r_column.py).

Question  When a program reads f66r with a free setting per line and one key for the page, does the place its setting
          aims at agree with the sign of the column (place = sign + k mod 17 for one k) more than with the column dealt
          among the lines? No language decides here, only the column against the settings.
Text      his reading of f66r through box.sources, unsure "defined", 32 lines as 32 sections of VM2, words as chains
          of the wheel's units (vm2.lattices, profile wheel): never bare EVA.
Measure   over the settings the straightener chose (the reading of wave 1 with the line as the section; the cheap
          stage of wave 1 before it): the shift of f66r_column.measure (the best count of lines in agreement and its k)
          and the pair statistics of the f66r agent's colops.py (f66r_column.pair_statistics: rel, o, abs, rel+o). The
          record keeps the settings per line, so a new measure needs no new reading. A measure holds at family_p <= 0.05
          over the five measures.
Null      f66r_column: the column dealt among its 29 lines, the same permutations for every program; per program its p,
          over the wave the family-wise null (the same permutation over every program: how many programs a dealt column
          puts under a p and how low the lowest p goes). Free: nothing is read again.
Control   f66rcol_practical.py: the round trip on a plant written line by line, plants whose settings follow a column
          and plants whose settings do not.
Merges    as wave 1 (short_programs.py): programs with one code book are one in the list; walks over the bases.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_f66rcol.py run --inputs quarter --part 0 --parts 6 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_f66rcol.py run --programs q2+thread4+sign
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_f66rcol.py jobs > short_programs_f66rcol_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_f66rcol.py floor 'checkpoints/short_programs_f66rcol_*.json'
"""

from __future__ import annotations

import sys
import glob
import json
import time
import argparse
from pathlib import Path

import numpy as np

from box import report
from box import control
from box import sources
from box.score import search_result
from box.control import streams
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import f66r_column as fc
from bruteforcers.short_programs import short_programs as lamac

SEED = 6618
WAVE_NAME = "f66rcol"
HOLDS = "family_p <= 0.01"
PREDICTION = """\
Plants (f66rcol_practical.py, before the pool): a plant whose settings follow a column shows the true program's agreement far
  above the dealt columns; a plant whose settings do not shows no program above them more than the family-wise null allows.
f66r: no program agrees with the column beyond the family-wise null (the column is read as instructions as well, the `o` beside
  empty rows, H3 of the note); a program that does is a candidate for the column as a setting, whatever its Latin."""
RULE = control.Rule(
    holds=HOLDS,
    checks=(),
    power=None,
    show=("best", "k", "p", "read"),
    prediction=PREDICTION,
)
FAMILIES = (
    ("quarter", "all", None),
    ("any", "all", None),
    ("walk", "para", None),
    ("walk", "step", None),
    ("walk", "driven", None),
    *(("quarter", "all", rule) for rule in lamac.WAVE1_RULES),
    *(("any", "all", rule) for rule in lamac.WAVE1_RULES),
    *(("walk", "para", rule) for rule in lamac.WAVE1_RULES),
)
# Seconds a program on one x86 core, one thread, read line by line: wave 1's per family (short_programs.SECONDS_X86,
# SECONDS_CUT) times RATIO, measured on interleaved slices of two jobs (results/2026-11-04_f66r_column_agreement/
# cost_probe: w1step 57 s a program on the clock, 40 s of CPU, against 49; w1cut_unit 119 s against 106).
RATIO = 1.15
TOP = 15
P_SHOWN = (0.05, 0.01, 0.001)
MEASURES = ("shift", *fc.PAIR_STATISTICS)
# The f66r agent (colops.py, 4 Nov 2026): a line read by 1 to 4 words leaves its settings tied; her one candidate on
# f66r fell apart under other draws. A line reading fewer words counts as not determined.
MIN_LINE_WORDS = 3
FAMILY_P = 0.05


def main() -> None:
    args = parse_args()
    {"run": run, "jobs": jobs, "floor": floor}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "jobs", "floor"))
    p.add_argument("checkpoints", nargs="?", default=None, help="floor: a glob of checkpoints")
    p.add_argument(
        "--inputs",
        default="quarter",
        help="run: quarter, any or walk (short_programs.py)",
    )
    p.add_argument(
        "--walks",
        choices=lamac.WALK_SETS,
        default="all",
        help="--inputs walk: para, step, driven",
    )
    p.add_argument("--rule", default=None, help="run: a fixed cut of wave 1 as the output")
    p.add_argument("--first", type=int, default=0)
    p.add_argument("--count", type=int, default=0)
    p.add_argument(
        "--part",
        type=int,
        default=None,
        help="run: every --parts-th program from this one, as wave 1",
    )
    p.add_argument("--parts", type=int, default=None)
    p.add_argument(
        "--programs",
        default="",
        help="run: programs by name, comma separated (a probe)",
    )
    p.add_argument("--unsure", choices=("defined",), default="defined")
    p.add_argument("--ties", default="language", help="straighten.TIES")
    p.add_argument("--gap", choices=st.GAPS, default="letter")
    p.add_argument("--hours", type=float, default=1.0, help="jobs: core-hours on x86 a job")
    p.add_argument("--top", type=int, default=TOP, help="floor: programs shown")
    p.add_argument(
        "--min-words", type=int, default=MIN_LINE_WORDS, help="floor: a line reading fewer words has no setting"
    )
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs_f66rcol", RULE, score_program, seed=SEED, script=__file__)


def context(fixed_cuts: bool) -> sc.Context:
    """Wave 1's context over f66r, a section per line."""
    return sc.Context.of(
        fc.sections(),
        wheel=st.Wheel("middle", fixed_cuts=fixed_cuts),
        lines=fc.section_lines(),
    )


def run(args: argparse.Namespace) -> None:
    box = control_box()
    text = sources.page(fc.PAGE, unsure=args.unsure)
    print(box.header(sources.banner(text)), flush=True)
    programs = lamac.chosen_programs(args)
    fixed_cuts = lamac.has_fixed_cuts(programs)
    ctx = context(fixed_cuts)
    lines = fc.lines(args.unsure)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = lamac.load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "page": fc.PAGE,
        "sections": "lines",
        "unsure": args.unsure,
        "gap": args.gap,
        "ties": args.ties,
        "fixed_cuts": fixed_cuts,
        "family": (lamac.job_prefix(args.inputs, args.walks, args.rule) if not args.programs else "probe"),
        "programs": [p.name for p in programs],
        "records": [],
    }

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    done = len(record["records"])
    progress = report.Progress(
        report.job_name(path),
        total=len(programs),
        part=WAVE_NAME,
        unit="prog",
        done=done,
        checkpoint=checkpoint,
    )
    for program in programs[done:]:
        got = score_program(ctx, program, ctx.composer.codebook(program, args.gap), lines)
        record["records"].append(got)
        print(summary_line(got), flush=True)
        progress.advance(1, program.name)
    record["finished"] = True
    record["dropped"] = lamac.dropped_counts(record["records"])
    print(
        f"cheap stage: {record['dropped']} of {len(record['records'])} programs",
        flush=True,
    )
    progress.finish()
    checkpoint()


def score_program(ctx: sc.Context, program: st.Program, book: np.ndarray, lines: list[fc.Line]) -> dict:
    """
    The cheap stage of wave 1, then the straightener over the lines (no language nulls: the null is the column's); the
    record keeps per line the places of the setting chosen (f66r_column.places_of_choice) and the agreement.
    """
    reader = ctx.reader(program)
    seconds: dict = {}
    started = time.perf_counter()
    shape = sc.output_shape(sc.flat_reading(ctx, book, program, reader))
    seconds["shape"] = round(time.perf_counter() - started, 2)
    record = {
        "program": program.name,
        "cost": program.cost,
        "steps": len(program.steps),
        "dropped": sc.why_dropped(shape),
        "shape": shape,
        "text": {"letters": shape["letters"], "V": None, "C": None},
        "mapping": None,
        "places": None,
        "agreement": None,
        "seconds": seconds,
    }
    if record["dropped"] is not None:
        return record

    started = time.perf_counter()
    seed = streams.seed_of(SEED, "straighten", program.name)
    got = sg.straighten(
        ctx.universe,
        book,
        ctx.page,
        seed,
        restarts=ctx.restarts,
        ties=ctx.ties,
        reader=reader,
    )
    seconds["straighten"] = round(time.perf_counter() - started, 2)
    if got is None or got.reading.letters() < sc.MIN_LETTERS_READ:
        record["dropped"] = "reads_too_little"
        record["text"]["letters"] = 0 if got is None else got.reading.letters()
        return record

    places = fc.places_of_choice(book, got.settings)
    agreement = fc.measure(places, lines)
    record["text"] = {
        "letters": got.reading.letters(),
        "words_read": round(got.read.words_read, sc.ROUND),
        "settings": got.settings,
        "V": round(got.value, 2),
        "C": round(got.solution.per_letter, sc.ROUND),
    }
    record["words_per_line"] = [sum(w is not None for w in section) for section in got.reading.sections]
    record["mapping"] = got.solution.mapping.tolist()
    record["places"] = places
    record["agreement"] = {
        "best": agreement.best,
        "k": agreement.k,
        "read": agreement.read,
        "p": round(agreement.p, 5),
    }
    return record


def summary_line(got: dict) -> str:
    seconds = sum(got["seconds"].values())
    if got["dropped"]:
        return f"{got['program']:40s} letters {got['text']['letters']:5d} DROPPED {got['dropped']} {seconds:.1f}s"
    a = got["agreement"]
    return (
        f"{got['program']:40s} letters {got['text']['letters']:5d} V {got['text']['V']} lines read {a['read']} "
        f"agree {a['best']} k {a['k']} p {a['p']} {seconds:.0f}s"
    )


def jobs(args: argparse.Namespace) -> None:
    """
    The job lines of every family of wave 1 (FAMILIES), about --hours core-hours on x86 each, interleaved as wave 1
    (short_programs.jobs): names short_programs_f66rcol_<wave 1's prefix>_NNNN.
    """
    for kind, walks, rule in FAMILIES:
        if kind == "walk":
            size = lamac.walk_space(walks, rule)
            options = f"--inputs walk --walks {walks}"
        else:
            size = len(lamac.wave_programs(kind, rule))
            options = f"--inputs {kind}"
        if rule is not None:
            options += f" --rule {rule}"
        seconds = lamac.seconds_x86(kind, walks, rule) * RATIO
        parts = max(1, round(size * seconds / (args.hours * 3600)))
        prefix = lamac.job_prefix(kind, walks, rule)
        for part in range(parts):
            print(
                f"short_programs_f66rcol: run {options} --part {part} --parts {parts} "
                f"--job short_programs_f66rcol_{prefix}_{part:04d}"
            )


def floor(args: argparse.Namespace) -> None:
    """
    The verdict over checkpoints, per measure (MEASURES: the shift of f66r_column and the colops.py pairs): per program
    its value and p, the programs under each p, and the family-wise null (the same dealt column over every program at
    once). A measure holds when its family_p <= 0.05 / len(MEASURES). A checkpoint of another registration is refused.
    """
    box = control_box()
    print(box.header(sources.banner(sources.page(fc.PAGE, unsure=args.unsure))), flush=True)
    lines = fc.lines(args.unsure)
    rows, dropped, refused, families = [], {}, [], {}
    for name in sorted(glob.glob(args.checkpoints)):
        record = json.loads(Path(name).read_text())
        if record.get("registration") != box.sha:
            refused.append(name)
            continue
        family = record.get("family", "?")
        for got in record["records"]:
            families[family] = families.get(family, 0) + 1
            if got["dropped"]:
                dropped[got["dropped"]] = dropped.get(got["dropped"], 0) + 1
                continue
            kept = determined(got, args.min_words)
            rows.append((family, kept, measures_of(kept, lines)))
    print(f"checkpoints refused (another registration): {len(refused)} {refused[:5]}")
    print(f"programs per family: {families}")
    print(f"programs read: {len(rows)}; dropped {dropped}")
    if not rows:
        raise ValueError("no program read in these checkpoints")

    words = np.array([got["text"]["words_read"] for _, got, _ in rows])
    print(
        f"words of f66r read: median {np.median(words):.2f}, max {words.max():.2f}, at least half {(words >= 0.5).sum()}"
    )
    print(
        f"distinct patterns of settings over the lines: {len({json.dumps(got['text']['settings']) for _, got, _ in rows})}"
    )
    cut = FAMILY_P / len(MEASURES)
    held = []
    for measure in MEASURES:
        family_p = family_null(measure, rows)
        if family_p <= cut:
            held.append(measure)
    verdict = f"holds for {held}" if held else "no program above the null in any measure"
    print(f"VERDICT (family_p <= {FAMILY_P} / {len(MEASURES)} measures = {cut:.4f}): {verdict}")

    for measure in MEASURES:
        print()
        print(f"{measure}: first {args.top} by p | family program | value | p | null mean | words read | V")
        ranked = sorted(rows, key=lambda row: (row[2][measure].p, -row[2][measure].value))
        for family, got, found in ranked[: args.top]:
            m = found[measure]
            print(
                f"  {family:18s} {got['program']:40s} | {m.value:3d} | {m.p:.4f} | {m.null.mean():.2f}"
                f" | {got['text']['words_read']:.2f} | {got['text']['V']}"
            )
    _, got, found = min(rows, key=lambda row: row[2]["shift"].p)
    k = found["k"]
    print()
    print(f"shift: the lines of {got['program']} (k {k}): locus sign place | places of the chosen table | agrees")
    for line, places in zip(lines, got["places"]):
        agrees = line.place is not None and bool(places) and (line.place + k) % fc.PLACES in places
        print(f"  {line.locus} {line.sign!s:6s} {line.place!s:4s} | {places} | {'yes' if agrees else ''}")


def determined(got: dict, min_words: int) -> dict:
    """The record with the lines that read fewer than min_words words as not read (setting -1, no places)."""
    keep = [n >= min_words for n in got["words_per_line"]]
    text = got["text"] | {"settings": [s if k else -1 for s, k in zip(got["text"]["settings"], keep)]}
    return got | {"text": text, "places": [p if k else None for p, k in zip(got["places"], keep)]}


def measures_of(got: dict, lines: list[fc.Line]) -> dict:
    """Every measure of one record: the shift (with its k) and the colops.py pairs, each a Statistic."""
    shift = fc.measure(got["places"], lines)
    return {
        "shift": fc.Statistic(shift.best, shift.p, shift.null_best),
        "k": shift.k,
        **fc.pair_statistics(got["text"]["settings"], lines),
    }


def family_null(measure: str, rows: list) -> float:
    """Print the programs under each p against the dealt columns over every program at once; return family_p."""
    null_p = np.stack([fc.null_p_values(found[measure].null) for _, _, found in rows])
    observed = np.array([found[measure].p for _, _, found in rows])
    print()
    print(f"{measure}: programs under a p: the column | dealt columns, median [95 %], share >= the column")
    for cut in P_SHOWN:
        found = int((observed <= cut).sum())
        null = (null_p <= cut).sum(0)
        print(
            f"  p <= {cut}: {found} | {np.median(null):.0f} [{np.quantile(null, 0.95):.0f}],"
            f" share {float((null >= found).mean()):.3f} (expected {cut * len(rows):.0f})"
        )
    lowest = float(observed.min())
    null_lowest = null_p.min(0)
    family_p = float((null_lowest <= lowest).mean())
    print(f"  lowest p {lowest:.5f} | {np.median(null_lowest):.5f} [5 % {np.quantile(null_lowest, 0.05):.5f}]")
    print(f"  family_p {family_p:.4f}")
    return family_p


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
