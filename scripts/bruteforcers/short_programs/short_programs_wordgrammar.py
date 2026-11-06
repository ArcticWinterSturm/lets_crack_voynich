"""
The wave of the word composed step by step: every grammar A:B:Z of the list over f58r and f66r (word_grammar.py; RemoteFox
6 Nov 2026: "první znak ... opisuješ jen jedno písmeno ze začátku. druhej třeba opisuješ písmeno pod nití. třetí půlku
slova"; README data/results/2026-11-06_word_grammar/).

Question  does any grammar (first letter of a word by A, middle letters by B, the last by Z, each a cut of the item the
          thread hits on its own ring) read a page better than the best grammar of the whole list reads texts whose
          units were dealt among the words within their place in the word?
Text      his reading through box.sources (--page f58r / f66r), unsure "defined", words as chains of the wheel's units.
Program   word_grammar.GrammarProgram over wg.grammar_list(): inputs q1 .. q4, shared steps PREFIXES, A among A_ROLES and Z
          among Z_ROLES (word_grammar) (the inventory: what can write the starts / ends of the page's words at all), B any rule on any
          output ring, a one-letter word by A or by Z; grammars whose four role books are the same are one.
Measure   word_grammar_family.flat_row: flat dW, the words the flat reading reads on the text minus on the text's own
          units dealt within their place (positional; the free deal of I281 rewards any grammar that writes the ends of
          words, README); the same on word_grammar_family.NULLS texts dealt that way.
Null      the family null: per null text the best dW over every grammar of the list (all parts, the floor).
Control   word_grammar_control.py (plants, false grammars, plants without a grammar), word_grammar_family.py --text plant
          --atoms positional (the true grammar first of 96, +0.649 against the null's best +0.043).
Register  its own: the bands of the floor are written into the rule before any job runs.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py run --page f58r --part 0 --parts 20 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py jobs --seconds 12 > short_programs_w5abz_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/short_programs_wordgrammar.py floor --checkpoints 'pool/short_programs_w5abz_*.json' > results/<dir>/floor_run.txt
"""

from __future__ import annotations

import sys
import json
import glob
import argparse
import statistics
from pathlib import Path

from box import report
from box import control
from box import sources
from box.score import search_result
from bruteforcers.short_programs import word_grammar as wg
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import word_grammar_family as wf

SEED = lamac.SEED
WAVE_NAME = "w5abz"
PAGES = ("f58r", "f66r")
ATOMS = "positional"
TOP = 3
PREDICTION = """\
Bands (the wheel's analyst 6 Nov 2026, from the control: a true grammar +0.6 to +0.9 over its atoms, a grammar sharing
one role with the writing program +0.2 to +0.45), on a page's best grammar against the family null:
- dW >= +0.6 and above the best of every null text: a candidate for a whole grammar;
- +0.2 to below +0.6: one role may fit, a trace; its roles alone are scored;
- below +0.2: nothing.
A grammar above the family null on f58r and on f66r weighs more than the best of one page.
Expected (the sample of 96, README): nothing above +0.2 on either page."""
RULE = control.Rule(holds="dW >= 0.6", checks=(), power=None, show=("dW",), prediction=PREDICTION)


def main() -> None:
    args = parse_args()
    {"run": run, "list": print_list, "jobs": jobs, "floor": floor}[args.command](args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("run", "list", "jobs", "floor"))
    p.add_argument("--page", default="f58r")
    p.add_argument("--part", type=int, default=None, help="run: every --parts-th grammar of the list from this one")
    p.add_argument("--parts", type=int, default=None, help="run: how many interleaved parts the list is cut into")
    p.add_argument("--programs", default="", help="run: grammars by name, comma separated (a probe)")
    p.add_argument("--seconds", type=float, default=12.0, help="jobs: measured seconds a grammar on x86")
    p.add_argument("--hours", type=float, default=0.75, help="jobs: core-hours on x86 a job")
    p.add_argument("--checkpoints", default="", help="floor: glob of the jobs' checkpoints (both pages)")
    p.add_argument("--top", type=int, default=TOP, help="floor: the best grammars a page scored in full and in Latin")
    p.add_argument(
        "--partial", action="store_true", help="floor: over the rows there are (a probe), not the whole list"
    )
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", default=None)
    return p.parse_args()


def control_box() -> control.Control:
    return control.Control("short_programs_wordgrammar", RULE, wf.flat_row, seed=SEED, script=__file__)


def print_list(args: argparse.Namespace) -> None:
    names, dropped = wg.grammar_list()
    print(f"{len(names)} grammars ({dropped} with the same books or writing nothing dropped)")
    for steps in wg.PREFIXES:
        head = "+".join(steps) or "(no steps)"
        print(f"  {head}: {sum(1 for n in names if n.split('+')[1:-1] == list(steps))}")


def chosen_names(args: argparse.Namespace) -> list[str]:
    if args.programs:
        return args.programs.split(",")
    names, _ = wg.grammar_list()
    if args.parts is None:
        return names
    if not 0 <= (args.part or 0) < args.parts:
        raise ValueError(f"--part is one of 0 .. {args.parts - 1}, not {args.part}")
    return names[args.part or 0 :: args.parts]


def run(args: argparse.Namespace) -> None:
    """One part of the list on one page: per grammar flat dW on the text and on the null texts (word_grammar_family)."""
    box = control_box()
    print(box.header(sources.banner(sources.page(args.page))), flush=True)
    names = chosen_names(args)
    wf.init_worker(args.page, "manuscript", ATOMS)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = lamac.load(path, box.sha, args.job) or {
        "registration": box.sha,
        "sources": box.registration["sources"],
        "wave": WAVE_NAME,
        "page": args.page,
        "atoms": ATOMS,
        "nulls": wf.NULLS,
        "part": args.part,
        "parts": args.parts,
        "programs": names,
        "rows": [],
    }

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    done = len(record["rows"])
    progress = report.Progress(
        report.job_name(path), total=len(names), part=WAVE_NAME, unit="prog", done=done, checkpoint=checkpoint
    )
    for name in names[done:]:
        row = wf.flat_row(name)
        record["rows"].append(row)
        print(f"{name}  text {row['dW'][0]:+.3f}  nulls {' '.join(f'{x:+.3f}' for x in row['dW'][1:])}", flush=True)
        progress.advance(1, name)
    record["finished"] = True
    progress.finish()
    checkpoint()


def jobs(args: argparse.Namespace) -> None:
    """The job lines of both pages, about `--hours` core-hours on x86 each (every N-th grammar of the list)."""
    names, _ = wg.grammar_list()
    parts = max(1, round(len(names) * args.seconds / (args.hours * 3600)))
    for page in PAGES:
        for part in range(parts):
            print(
                f"short_programs_wordgrammar: run --page {page} --part {part} --parts {parts} "
                f"--job short_programs_{WAVE_NAME}_{page}_{part:04d}"
            )


def floor(args: argparse.Namespace) -> None:
    """
    The verdict over the jobs' checkpoints: per page the best grammar against the family null (the best of every null
    text over the whole list), the grammars above it on both pages, the best TOP in Latin with their roles in words.

    Raises:
        ValueError: No checkpoint, a checkpoint of another registration, or a page whose parts are not all finished.
    """
    box = control_box()
    print(box.header(), flush=True)
    paths = sorted(glob.glob(args.checkpoints))
    if not paths:
        raise ValueError(f"no checkpoint matches {args.checkpoints!r}")
    rows: dict[str, dict[str, dict]] = {}
    for path in paths:
        record = json.loads(Path(path).read_text())
        if record.get("registration") != box.sha:
            raise ValueError(f"{path}: registration {str(record.get('registration'))[:12]}, not {box.sha[:12]}")
        if not record.get("finished"):
            raise ValueError(f"{path}: not finished")
        for row in record["rows"]:
            rows.setdefault(record["page"], {})[row["program"]] = row
    names, _ = wg.grammar_list()
    above: dict[str, set[str]] = {}
    for page, by_name in sorted(rows.items()):
        missing = len(set(names) - set(by_name))
        if missing and not args.partial:
            raise ValueError(f"{page}: {missing} grammars of the list have no row")
        if missing:
            print(f"{page}: PARTIAL, {missing} of {len(names)} grammars have no row", flush=True)
        above[page] = print_page(page, list(by_name.values()))
    both = set.intersection(*above.values()) if len(above) == len(PAGES) else set()
    print(f"\nabove the family null on both pages: {len(both)} {sorted(both)[:20]}", flush=True)
    for page, by_name in sorted(rows.items()):
        ranked = sorted(by_name.values(), key=lambda r: (r["program"] not in both, -r["dW"][0]))[: args.top]
        wf.init_worker(page, "manuscript", ATOMS)
        print(
            f"\n## {page}: the best {args.top} (both pages first) through scoring.score_program and in Latin"
            " (its dW / dV against the free atoms of I281, not the positional null)",
            flush=True,
        )
        for r in ranked:
            wf.print_full(wf.full_row(r["program"]))


def print_page(page: str, rows: list[dict]) -> set[str]:
    """The page's family against its null; returns the grammars above the best of every null text."""
    text = [r["dW"][0] for r in rows]
    nulls = [max(r["dW"][k] for r in rows) for k in range(1, len(rows[0]["dW"]))]
    best = max(rows, key=lambda r: r["dW"][0])
    spread = statistics.pstdev(nulls) or 1e-9
    top = max(text)
    band = "candidate" if top >= 0.6 and top > max(nulls) else "trace (one role?)" if top >= 0.2 else "nothing"
    print(
        f"\n{page}: {len(rows)} grammars, best {top:+.3f} {best['program']}, median {statistics.median(text):+.3f};"
        f" null texts' best {' '.join(f'{x:+.3f}' for x in nulls)}; best - max null {top - max(nulls):+.3f},"
        f" z {(top - statistics.mean(nulls)) / spread:+.1f}; band: {band}",
        flush=True,
    )
    for r in sorted(rows, key=lambda r: -r["dW"][0])[:10]:
        print(f"  {r['program']:56s} {r['dW'][0]:+.3f} (words {r['words'][0]:.3f})", flush=True)
    return {r["program"] for r in rows if r["dW"][0] > max(nulls)}


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
