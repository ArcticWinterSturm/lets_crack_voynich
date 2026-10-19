"""
The outputs of wheel_assembly.py runs (one file per seed) joined into
one summary per reference (manuscript, plant, shuffled): the best program of every seed with its measures inside
(OPT / VAL / all), coverage and the control's verdict; the spread over the seeds; which parameter values the best
programs share; and which measures stay outside most often (what structure the machine still lacks). No
measurement of its own: a reading of the runs.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_assembly_summary.py wheel_assembly_seed_*.txt > wheel_assembly_summary_run.txt
"""

from __future__ import annotations

import re
import sys
import argparse
import statistics
from pathlib import Path
from collections import Counter
from collections import defaultdict

HEAD = re.compile(r"^wheel assembly: reference (?P<reference>\w+), seed (?P<seed>\d+), moves (?P<moves>\d+), words \d+(?:, language (?P<language>\w+))?(?:, reading (?P<reading>[^;]+))?;.*ceiling .*?(?P<ceiling>\d+)/(?P<of>\d+)")
BEST_PROGRAM = re.compile(r"^best: (?P<params>(?:\w+=\S+\s*)+)$")
BEST_SCORE = re.compile(r"^best: OPT (?P<opt>\d+)/(?P<opt_of>\d+), VAL (?P<val>\d+)/(?P<val_of>\d+), all (?P<all>\d+)/(?P<of>\d+) \(ceiling (?P<ceiling>\d+)\), coverage (?P<coverage>[\d.]+)")
BITS = re.compile(r"^best: content (?P<bits>[\d.]+) bits per written word")
CONTROL = re.compile(r"^control: (?P<verdict>PASSED|FAILED) \((?P<all>\d+) of (?P<of>\d+), needs (?P<needs>\d+)\); parameters equal to the plant's: (?P<same>\d+) of (?P<params>\d+)")
MEASURE = re.compile(r"^\s+(?P<mark>in |OUT) (?P<held>[* ]) (?P<name>.+?)\s{2,}(?P<value>-?[\d.]+|nan)\s+range\s+(?P<lo>-?[\d.]+) \.\.\s+(?P<hi>-?[\d.]+)\s*(?P<where>below|above)?$")


def main() -> None:
    args = parse_args()
    runs = [r for r in (read_run(path) for path in sorted(args.runs)) if r]
    print(f"wheel assembly summary: {len(runs)} finished runs of {len(args.runs)} files")
    groups = sorted({(r["reference"], r["language"], r["reading"]) for r in runs}, key=lambda g: (("manuscript", "plant", "shuffled").index(g[0]), g[1], g[2]))
    for reference, language, reading in groups:
        rows = [r for r in runs if (r["reference"], r["language"], r["reading"]) == (reference, language, reading)]
        print()
        print(f"== reference {reference}, language {language}, reading {reading}: {len(rows)} seeds, {rows[0]['moves']} moves, ceiling {rows[0]['ceiling']}/{rows[0]['of']}")
        print(f"{'seed':>4} {'OPT':>5} {'VAL':>5} {'all':>5} {'cover':>6} {'bits':>5}  {'program'}")
        for r in sorted(rows, key=lambda r: (-r["all"], -r["coverage"])):
            print(f"{r['seed']:>4} {r['opt']:>2}/{r['opt_of']:<2} {r['val']:>2}/{r['val_of']:<2} {r['all']:>2}/{r['of']:<2} {r['coverage']:6.3f} {r['bits']:5.2f}  {r['params']}")
        print(f"all measures inside: {spread([r['all'] for r in rows])}; OPT {spread([r['opt'] for r in rows])}; VAL {spread([r['val'] for r in rows])}; coverage {spread([r['coverage'] for r in rows], '.3f')}")
        if reference == "plant":
            print(f"control passed: {sum(1 for r in rows if r['control'] == 'PASSED')} of {len(rows)}; parameters equal to the plant's: {spread([r['same'] for r in rows])} of {rows[0]['params_n']}")

        top = sorted(rows, key=lambda r: (-r["all"], -r["coverage"]))[: max(3, len(rows) // 3)]
        shared: dict[str, Counter] = defaultdict(Counter)
        for r in top:
            for name, value in r["program"].items():
                shared[name][value] += 1
        print(f"parameter values among the best {len(top)} programs: " + "; ".join(f"{name} {dict(c.most_common(2))}" for name, c in shared.items()))

        out_often: Counter = Counter()
        for r in rows:
            for name, (mark, where) in r["measures"].items():
                if mark == "OUT":
                    out_often[f"{name} ({where})"] += 1
        print("measures outside most often (runs): " + "; ".join(f"{name} {n}" for name, n in out_often.most_common(12)))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("runs", nargs="+", type=Path)
    return p.parse_args()


def read_run(path: Path) -> dict | None:
    text = path.read_text()
    head = next((HEAD.match(line) for line in text.splitlines() if HEAD.match(line)), None)
    score = next((BEST_SCORE.match(line) for line in text.splitlines() if BEST_SCORE.match(line)), None)
    if head is None or score is None:
        print(f"skipped (unfinished or failed): {path}", file=sys.stderr)
        return None

    program_line = [BEST_PROGRAM.match(line) for line in text.splitlines() if BEST_PROGRAM.match(line)][-1]
    program = dict(pair.split("=") for pair in program_line["params"].split())
    control = next((CONTROL.match(line) for line in text.splitlines() if CONTROL.match(line)), None)
    bits = next((BITS.match(line) for line in text.splitlines() if BITS.match(line)), None)
    measures = {}
    for line in text.splitlines():
        m = MEASURE.match(line)
        if m:
            measures[m["name"].strip()] = (m["mark"].strip(), m["where"] or "")
    return {
        "reference": head["reference"],
        "language": head["language"] or "ofr",
        "reading": (head["reading"] or "merged").strip(),
        "seed": int(head["seed"]),
        "moves": int(head["moves"]),
        "ceiling": int(score["ceiling"]),
        "of": int(score["of"]),
        "opt": int(score["opt"]),
        "opt_of": int(score["opt_of"]),
        "val": int(score["val"]),
        "val_of": int(score["val_of"]),
        "all": int(score["all"]),
        "coverage": float(score["coverage"]),
        "params": program_line["params"].strip(),
        "program": program,
        "control": control["verdict"] if control else "",
        "bits": float(bits["bits"]) if bits else float("nan"),
        "same": int(control["same"]) if control else 0,
        "params_n": int(control["params"]) if control else 0,
        "measures": measures,
    }


def spread(values: list, form: str = "d") -> str:
    if not values:
        return "-"
    return f"{format(min(values), form)} to {format(max(values), form)}, median {format(statistics.median(values), '.1f' if form == 'd' else form)}"


if __name__ == "__main__":
    main()
