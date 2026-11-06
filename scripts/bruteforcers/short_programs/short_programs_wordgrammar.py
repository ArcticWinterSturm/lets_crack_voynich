"""
The word composed step by step over a page: grammars A:B:Z (word_grammar.py; RemoteFox 6 Nov 2026: "první znak ...
opisuješ jen jedno písmeno ze začátku. druhej třeba opisuješ písmeno pod nití. třetí půlku slova").

Question  does a grammar (first letter of a word by A, middle letters by B, the last by Z, each a cut of the item the
          thread hits on its own ring) read the page better than its atoms dealt among the words (I281's measure)?
Text      his reading through box.sources (f58r, f66r: --page), unsure "defined", words as chains of the wheel's units.
Program   word_grammar.GrammarProgram over the list of this file (grammar_list): inputs q1 .. q4, shared steps PREFIXES,
          A among A_ROLES and Z among Z_ROLES (the inventory of the brief: what can write the starts / ends of the page's
          words at all), B any rule on any output ring, a one-letter word by A or by Z. Grammars whose four role books
          are the same are one (the first name).
Measure   scoring.score_program, the code of the waves; the floor reads dW = words read text - atoms and dV = V(text) -
          V(atoms) (I281), beside them against the words null.
Null      scoring.py's atoms, dealt and words, same program, same code.
Control   word_grammar_control.py (plants written by a grammar, false grammars, plants without one).
Register  its own (this file and scoring.score_program).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py run --page f58r --part 0 --parts 40 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py run --page f66r --programs 'q1+abz:first1.r3:sign.r1:item.r4'
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py cost --workers 2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py jobs --page f58r --seconds 150 > short_programs_w5abz_jobs.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import resource
import multiprocessing
from pathlib import Path

import numpy as np

from box import report
from box import control
from box import sources
from box.score import search_result
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import word_grammar as wg
from bruteforcers.short_programs import short_programs as lamac

SEED = lamac.SEED
WAVE_NAME = "w5abz"
PREFIXES = ((), ("opposite",), ("find1",), ("find3",), ("find4",))
A_ROLES = ("first1.r3", "before.r3", "first1.r1", "sign.r1")
Z_ROLES = ("item.r4", "after.r4", "sign.r4", "first1.r1")
PREDICTION = """\
Plants (word_grammar_control.py, before this job goes to the pool): the true grammar dW >= +0.15 over its atoms, above
  false grammars; no grammar reaches it on a text written without one.
Manuscript: as waves 1 to 4 (I281), dW of the programs around zero, nothing in the truth's band (+0.25 to +0.60) is the
  expected answer; a grammar there must read the second page and Latin."""
RULE = control.Rule(
    holds="dW_atoms >= 0.25", checks=(), power=None, show=("dW_atoms", "dV_atoms"), prediction=PREDICTION
)
COST_SAMPLE = 6
COST_SEED = 5


def main() -> None:
    args = parse_args()
    {"run": run, "list": print_list, "jobs": jobs, "cost": cost}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs", "cost"))
    p.add_argument("--page", default="f58r")
    p.add_argument("--part", type=int, default=None, help="run: every --parts-th program of the list from this one")
    p.add_argument("--parts", type=int, default=None, help="run: how many interleaved parts the list is cut into")
    p.add_argument("--programs", default="", help="run: programs by name, comma separated (a probe)")
    p.add_argument("--unsure", choices=("defined",), default="defined", help="his _ in braces (box.sources)")
    p.add_argument("--seconds", type=float, default=150.0, help="jobs: measured seconds a program on x86")
    p.add_argument("--hours", type=float, default=0.75, help="jobs: core-hours on x86 a job")
    p.add_argument("--workers", type=int, default=2, help="cost: processes")
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs_wordgrammar", RULE, sc.score_program, seed=SEED, script=__file__)


def grammar_list(composer: st.Composer | None = None) -> tuple[list[str], int]:
    """The names of the wave, the grammars with the same four role books dropped; and how many were dropped."""
    composer = composer or st.Composer(st.Wheel(fixed_cuts=True))
    role_prints: dict[tuple, str] = {}
    seen: set[tuple] = set()
    names: list[str] = []
    dropped = 0
    for steps in PREFIXES:
        for program in wg.grammars(steps, a_roles=A_ROLES, z_roles=Z_ROLES):
            prints = tuple(role_print(composer, program, role, role_prints) for role in program.roles)
            key = prints + (prints[0] if program.kind == "abz" else prints[2],)
            if key in seen or None in prints:
                dropped += 1
                continue
            seen.add(key)
            names.append(program.name)
    return names, dropped


def role_print(composer: st.Composer, program: wg.GrammarProgram, role: wg.Role, cache: dict) -> str | None:
    """The fingerprint of a role's book (None: it writes nothing under any setting)."""
    part = program.part(role)
    if part.name not in cache:
        book = wg.single_book(composer, part)
        cache[part.name] = st.fingerprint(np.ascontiguousarray(book)) if (book >= 0).any() else None
    return cache[part.name]


def print_list(args: argparse.Namespace) -> None:
    names, dropped = grammar_list()
    print(f"{len(names)} grammars ({dropped} with the same books or writing nothing dropped)")
    for steps in PREFIXES:
        head = "+".join(steps) or "(no steps)"
        print(f"  {head}: {sum(1 for n in names if n.split('+')[1:-1] == list(steps))}")


def chosen_programs(args: argparse.Namespace) -> list[wg.GrammarProgram]:
    if args.programs:
        return [wg.program_named(name) for name in args.programs.split(",")]
    names, _ = grammar_list()
    if args.parts is None:
        return [wg.program_named(n) for n in names]
    if not 0 <= (args.part or 0) < args.parts:
        raise ValueError(f"--part is one of 0 .. {args.parts - 1}, not {args.part}")
    return [wg.program_named(n) for n in names[args.part or 0 :: args.parts]]


def run(args: argparse.Namespace) -> None:
    box = control_box()
    print(box.header(sources.banner(sources.page(args.page, unsure=args.unsure))), flush=True)
    programs = chosen_programs(args)
    ctx = wg.context(args.page, args.unsure)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = lamac.load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "wave": WAVE_NAME,
        "page": args.page,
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
        print(summary_line(got), flush=True)
        progress.advance(1, program.name)
    record["finished"] = True
    record["dropped"] = lamac.dropped_counts(record["records"])
    print(f"cheap stage: {record['dropped']} of {len(record['records'])} programs", flush=True)
    progress.finish()
    checkpoint()


def summary_line(got: dict) -> str:
    """The waves' line and the measure of I281 beside it."""
    text, atoms = got["text"], got["atoms"]
    if text.get("V") is None or atoms.get("V") is None:
        return lamac.summary_line(got)
    dw = (text.get("words_read") or 0) - (atoms.get("words_read") or 0)
    return f"{lamac.summary_line(got)}  dW {dw:+.3f}  dV {text['V'] - atoms['V']:+.0f}"


def jobs(args: argparse.Namespace) -> None:
    """The job lines of the page, about `--hours` core-hours on x86 each (every N-th program: costs differ by program)."""
    names, _ = grammar_list()
    parts = max(1, round(len(names) * args.seconds / (args.hours * 3600)))
    for part in range(parts):
        print(
            f"short_programs_wordgrammar: run --page {args.page} --part {part} --parts {parts} "
            f"--job short_programs_{WAVE_NAME}_{args.page}_{part:04d}"
        )


_COST: dict = {}


def cost_worker(page: str) -> None:
    _COST["ctx"] = wg.context(page)


def score_of(name: str) -> tuple[str, float, int, str | None]:
    started = time.perf_counter()
    got, _ = sc.score_program(_COST["ctx"], wg.program_named(name))
    return (
        name,
        time.perf_counter() - started,
        resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024,
        got["dropped"],
    )


def cost(args: argparse.Namespace) -> None:
    """Seconds of a full record on COST_SAMPLE programs drawn from the list, and the wave's core-hours from their mean."""
    print(sources.banner(sources.page(args.page)), flush=True)
    names, _ = grammar_list()
    sample = random.Random(COST_SEED).sample(names, min(COST_SAMPLE, len(names)))
    with multiprocessing.Pool(args.workers, cost_worker, (args.page,)) as pool:
        rows = pool.map(score_of, sample)
    for name, seconds, peak, dropped in rows:
        print(f"  {name:56s} {seconds:6.0f} s  peak {peak} MB  {dropped or ''}", flush=True)
    mean = sum(r[1] for r in rows) / len(rows)
    print(f"{len(names)} programs x {mean:.0f} s = {len(names) * mean / 3600:.0f} core-hours a page", flush=True)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
