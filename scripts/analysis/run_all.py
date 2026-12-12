"""
The battery of analyses: run every analysis of scripts/analysis/ that has run(sources) -> box.result.Result under
one transcription and one alphabet profile, and collect the results into one folder of data/results/
(box.result.collector: analysis_results.toml for the agents, analysis.md for RemoteFox with what moved against the
previous run, README.md, and the printout of every analysis as <name>_run.txt).

RemoteFox, 29 Oct 2026: "when we form a new hypothesis about the alphabet, or make a clean transcription of the pages
with errors, we just run it again, read the results and go on working with them".

An analysis joins the battery by two names at its module level: run(sources) and COST ("light" or "heavy"; --fast
leaves the heavy out). An analysis that reads the written EVA or the atlas in a fixed reading, so that the alphabet
profile does not reach it, says ALPHABET_AWARE = False; under any profile but the canon the battery leaves it out
and names it in the run (its canon numbers under another profile's name would be a silent lie). An analysis that raises is recorded as "crashed" with its traceback in its printout, the others
run on, and the battery exits 1 at the end.

Borderline controls (box.result.borderline; RemoteFox 30 Oct 2026): a control whose deciding number stands less than
box.result.MARGIN sigma from its threshold is run again, the whole analysis, in the draws of salts 1 to 5
(box.control.streams.salted; printout <name>_draws_run.txt); passed in the majority -> verdict "borderline", else
"check failed"; the numbers stay those of the registered draw (salt 0). A heavy analysis is not repeated (five
times its hours) and is marked "borderline (not repeated)". --only into a folder that already has results replaces those analyses
and keeps the rest (run.only says which were run again).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/run_all.py --transcription remotefox --alphabet canon
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/run_all.py --transcription zl --alphabet rs_hook --fast --only seam_table_canon,q_origin
"""

from __future__ import annotations

import sys
import time
import argparse
import datetime
import importlib
import traceback
import contextlib
from pathlib import Path

import sh

from box import report
from box import result
from box import sources
from box.control import streams

ANALYSIS = Path(__file__).resolve().parent
CANON = "canon"
RUN = "\ndef run("
DRAWS_LOG = "_draws_run.txt"


def main() -> int:
    args = parse_args()
    setting = sources.using(args.transcription, args.alphabet)
    found = analyses(args.only.split(",") if args.only else None, args.fast)
    skipped = left_out(found, setting.profile["name"])
    chosen = [m for m in found if m not in skipped]
    started = datetime.datetime.now(datetime.UTC)
    head = commit()
    results_dir = Path(args.results)
    folder = results_dir / result.folder_name(started.date(), setting.transcription, setting.profile["name"])
    previous = Path(args.against) / result.collector.TOML if args.against else result.previous_run(results_dir, folder)
    folder.mkdir(parents=True, exist_ok=True)
    print(
        f"battery: {len(chosen)} analyses, {setting.describe()}; into {folder}; against {previous or 'nothing (first run)'}"
    )
    if skipped:
        print(f"  left out under alphabet {setting.profile['name']} (ALPHABET_AWARE = False): {', '.join(name_of(m) for m in skipped)}")

    progress = report.Progress(report.job_name(), total=len(chosen), part="analysis", unit="analysis")
    results = []
    for module in chosen:
        results.append(run_one(module, setting, folder))
        print(f"  {results[-1].name}: {results[-1].verdict} in {results[-1].seconds:.0f} s", flush=True)
        progress.advance(1, results[-1].name)
    progress.finish()

    run = {
        "date": started.date(),
        "started": started.strftime("%Y-%m-%d %H:%M UTC"),
        "transcription": setting.transcription,
        "alphabet": setting.profile["name"],
        "alphabet_sha": setting.profile["sha"],
        "commit": head,
        "fast": args.fast,
        "only": args.only or "",
        "skipped": [name_of(m) for m in skipped],
        "seconds": sum(r.seconds for r in results),
    }
    if args.only and (folder / result.collector.TOML).exists():
        results = merged(result.load(folder / result.collector.TOML)[1], results)
    result.write(folder, run, results, previous)
    print(f"written {folder / result.collector.MARKDOWN}")
    return 1 if any(r.verdict == result.CRASHED for r in results) else 0


def analyses(only: list[str] | None, fast: bool) -> list:
    """The modules of scripts/analysis/<topic>/ with run(sources), in the order of topic and name."""
    found = []
    for path in sorted(ANALYSIS.glob("*/*.py")):
        if RUN not in path.read_text(encoding="utf-8"):
            continue
        if only is not None and path.stem not in only:
            continue

        module = importlib.import_module(f"analysis.{path.parent.name}.{path.stem}")
        if module.COST not in result.COSTS:
            raise ValueError(f"{path.stem}: COST {module.COST!r} is not one of {result.COSTS}")
        result.alphabet_aware(module)
        if fast and module.COST == "heavy":
            continue
        found.append(module)
    missing = set(only or ()) - {name_of(module) for module in found}
    if missing and not fast:
        raise ValueError(f"no analysis with run(sources) named {', '.join(sorted(missing))}")
    return found


def left_out(found: list, alphabet: str) -> list:
    """The analyses the alphabet profile does not reach (ALPHABET_AWARE = False), when the profile is not the canon."""
    return [] if alphabet == CANON else [module for module in found if not result.alphabet_aware(module)]


def name_of(module) -> str:
    return module.__name__.rsplit(".", 1)[1]


def run_one(module, setting: sources.Sources, folder: Path) -> result.Result:
    """One analysis with its printout into <name>_run.txt; a raise becomes the verdict "crashed"."""
    name = name_of(module)
    script = f"scripts/analysis/{module.__name__.split('.', 1)[1].replace('.', '/')}.py"
    log = f"{name}_run.txt"
    started = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d %H:%M:%S UTC")
    began = time.time()
    with (
        (folder / log).open("w", encoding="utf-8") as out,
        contextlib.redirect_stdout(out),
        contextlib.redirect_stderr(out),
    ):
        print(f"battery: {name}, {setting.describe()}, started {started}")
        try:
            found = module.run(setting)
            repeats = repeated(module, setting, folder / f"{name}{DRAWS_LOG}") if found.check.near() and module.COST == "light" else None
            found = result.borderline(found, repeats)
        except Exception:
            traceback.print_exc()
            found = result.Result(name, name, "", "", (), "", result.Check(None, ""), result.CRASHED)
    return result.stamped(found, script, setting.transcription, setting.profile, started, time.time() - began, log)


def repeated(module, setting: sources.Sources, log: Path) -> list[result.Result]:
    """The analysis again in the draws of salts 1 to REPEATS (its control was near the threshold), printed into log."""
    out = []
    with log.open("w", encoding="utf-8") as printout, contextlib.redirect_stdout(printout), contextlib.redirect_stderr(printout):
        for salt in range(1, result.REPEATS + 1):
            print(f"\n{'=' * 110}\nbattery: {name_of(module)} again, salt {salt} of {result.REPEATS} (the control was near its threshold)\n{'=' * 110}", flush=True)
            with streams.salted(salt):
                out.append(module.run(setting))
            print(f"salt {salt}: control {'passed' if out[-1].check.passed else 'failed'}, margin {out[-1].check.margin():+.2f} sigma", flush=True)
    return out


def merged(earlier: list[result.Result], fresh: list[result.Result]) -> list[result.Result]:
    """A run of --only into a folder that has results: the fresh ones in place of theirs, the rest kept."""
    by_name = {found.name: found for found in fresh}
    kept = [by_name.pop(found.name, found) for found in earlier]
    return kept + list(by_name.values())


def commit() -> str:
    git = sh.git.bake("--no-pager", "-C", str(ANALYSIS), _tty_out=False)
    return str(git("rev-parse", "--short=8", "HEAD")).strip()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument(
        "--alphabet", default="canon", help="a profile name: canon, rs_hook, bench=mark, rs_hook+merge_pf ..."
    )
    parser.add_argument("--fast", action="store_true", help="leave out the analyses of COST heavy")
    parser.add_argument("--only", default="", help="names of analyses, comma separated")
    parser.add_argument("--against", default="", help="a result folder to diff against instead of the previous run")
    parser.add_argument("--results", default="results", help="the folder the run folder goes into (data/results)")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
