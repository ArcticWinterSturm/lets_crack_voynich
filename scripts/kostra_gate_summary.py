"""
The parts of a kostra_gate.py run (the outputs of `--all --part i/n`, one file each, as `lamac_api.py try` returns
them into try/) joined into one summary: how many device runs are IN and OUT, the coverage bands, the IN devices
with their coverage, threshold and shape, which copied piece the IN devices share, and the best shape counts of
the whole run against the manuscript's ceiling. No measurement of its own: a reading of the parts.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_gate_summary.py try/try_kostra-gate_20261019T1159*.txt > kostra_gate_summary_run.txt
"""

from __future__ import annotations

import re
import sys
import argparse
from pathlib import Path
from collections import Counter
from collections import defaultdict

LINE = re.compile(
    r"^\s*\d+\. (?P<device>\S+) g(?P<group>\S+) (?P<form>[AB]) pf (?P<pf>\S+) rs (?P<rs>\S+) q \S+: coverage one (?P<one>[\d.]+) any (?P<any>[\d.]+) \| (?P<rest>.*)\| (?P<verdict>IN|OUT): (?P<reason>.*)$"
)
SHAPE = re.compile(r"shape (?P<shape>\d+)/(?P<of>\d+) \(.*?; null (?P<nulls>[\d ]*); e(?P<empty>[01])\)")
THRESHOLD = re.compile(r"threshold (?P<threshold>[\d.]+)")
EMIT = re.compile(r"^k\dc\d\d(copy\d|signs\d)")
BANDS = ((0.05, "<0.05"), (0.15, "<0.15"), (0.30, "<0.30"), (0.50, "<0.50"), (0.70, "<0.70"), (0.90, "<0.90"), (1.01, ">=0.90"))


def main() -> None:
    args = parse_args()
    rows, parts = read_parts(args.parts)
    print(f"kostra gate summary: {parts} parts, {len(rows)} device runs")
    verdicts = Counter(r["verdict"] for r in rows)
    without_plant = sum(1 for r in rows if r["threshold"] is None)
    print(f"IN {verdicts['IN']}, OUT {verdicts['OUT']} (of them {without_plant} without a plant: the device cannot hold the alphabet)")
    print()
    print("coverage one, all runs:", band_table(r["one"] for r in rows))
    print("coverage any, all runs:", band_table(r["any"] for r in rows))

    kept = sorted((r for r in rows if r["verdict"] == "IN"), key=lambda r: -r["one"])
    print()
    print(f"IN ({len(kept)}), by coverage one:")
    print(f"{'device':40} {'g':4} {'form':4} {'pf':5} {'rs':5} {'one':>6} {'any':>6} {'thr':>6} {'shape':>6} {'nulls':>7} e")
    for r in kept:
        print(f"{r['device']:40} {r['group']:4} {r['form']:4} {r['pf']:5} {r['rs']:5} {r['one']:6.3f} {r['any']:6.3f} {r['threshold']:6.3f} {shape_of(r):>6} {' '.join(map(str, r['nulls'])):>7} {r['empty']}")

    by_emit: dict[str, int] = defaultdict(int)
    for r in kept:
        by_emit[EMIT.sub("", r["device"])] += 1
    print()
    print("IN by what is copied:", dict(sorted(by_emit.items(), key=lambda kv: -kv[1])))
    print("IN by device (distinct):", len({r["device"] for r in kept}), "of", len({r["device"] for r in rows}))

    shapes = [r for r in rows if r["shape"] is not None]
    print()
    print(f"best shape of all runs (the manuscript against its own thirds is the ceiling), top {args.top}:")
    for r in sorted(shapes, key=lambda r: -r["shape"])[: args.top]:
        print(f"  {shape_of(r):>5} null {' '.join(map(str, r['nulls'])):5} {r['device']} {r['form']} pf {r['pf']} coverage {r['one']:.3f} {r['verdict']}")
    above = sum(1 for r in shapes if r["nulls"] and r["shape"] > max(r["nulls"]))
    print(f"shape above both nulls: {above} of {len(shapes)} runs with a plant; shape at or above half the measures: {sum(1 for r in shapes if r['shape'] * 2 >= r['of'])}")
    if kept:
        print(f"shape of the IN runs: {min(r['shape'] for r in kept)} to {max(r['shape'] for r in kept)} of {kept[0]['of']}, their nulls {min(min(r['nulls']) for r in kept if r['nulls'])} to {max(max(r['nulls']) for r in kept if r['nulls'])}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("parts", nargs="+", type=Path, help="the part outputs (try/try_kostra-gate_*.txt)")
    p.add_argument("--top", type=int, default=12)
    return p.parse_args()


def read_parts(paths: list[Path]) -> tuple[list[dict], int]:
    rows, parts = [], 0
    for path in sorted(paths):
        text = path.read_text()
        if "best coverage one" not in text:
            print(f"skipped (no summary line, unfinished or failed): {path}", file=sys.stderr)
            continue

        parts += 1
        for line in text.splitlines():
            m = LINE.match(line)
            if m:
                rows.append(parsed(m.groupdict()))
    return rows, parts


def parsed(row: dict) -> dict:
    row["one"], row["any"] = float(row["one"]), float(row["any"])
    s = SHAPE.search(row["rest"])
    row["shape"] = int(s["shape"]) if s else None
    row["of"] = int(s["of"]) if s else None
    row["nulls"] = [int(x) for x in s["nulls"].split()] if s else []
    row["empty"] = s["empty"] if s else "-"
    t = THRESHOLD.search(row["rest"])
    row["threshold"] = float(t["threshold"]) if t else None
    return row


def shape_of(r: dict) -> str:
    return "-" if r["shape"] is None else f"{r['shape']}/{r['of']}"


def band_table(values) -> str:
    bands: Counter = Counter()
    for v in values:
        bands[next(label for top, label in BANDS if v < top)] += 1
    return " ".join(f"{label} {bands[label]}" for _, label in BANDS)


if __name__ == "__main__":
    main()
