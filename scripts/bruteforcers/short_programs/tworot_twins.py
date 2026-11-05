"""
Wave 4 (two turned discs) against its twins of one turn: does a second turn add anything over more tables?

Question  The practical test of wave 4 (README data/results/2026-11-04_short_programs_tworot/) saw a plant of one turn
          lose its reserve (1 303 -> 198 bits) and the true program drop from 3rd to 5th under its twins of two turns:
          more settings, more false readings near the truth. On f58r: does a program of two turns read the page better
          than the same program with one turn, or only as the nulls of the same freedom do?
Twin      the program of wave 4 without `^layout` and without `%drive`: the same input, steps and output under the 273
          settings of one turn (wave 1, `checkpoints/short_programs_w1*.json`; else the cuts of wave 3, whose names are
          cuts driven by state and match no fixed cut of wave 4: the fixed cuts first1..6, last1..6, dropfirst2..3
          have no twin of one turn anywhere).
Measure   per pair the record fields as the jobs wrote them (scoring.py): V of the text and of the three nulls
          (`dealt`: the pieces it read dealt among the words it read; `atoms`: the paragraph's atoms dealt among its
          words; `words`: whole words dealt), words_read of the text and of `atoms`, gain_order = V - V(dealt),
          gain_words = V - V(words); differences two turns minus one. Rows: the programs named (--programs, the floor's
          candidates), the --top best by V with and without input `any`; then every pair by the job's kind.
Null      none of its own: the nulls are the records', the same program and code under the same freedom. If two turns
          only add tables, the text and its nulls rise together and the gains stay.
Merges    nothing; the twin is matched by name only (a name of wave 1 found in several checkpoints is an error).

Reads only the JSON of the checkpoints, one file at a time, and nothing of the reading layer: it runs on any code.

Run from data/:
  ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/tworot_twins.py --programs <names> > results/2026-11-04_short_programs_tworot/2026-11-05_short_programs_w4rot/twins_run.txt
"""

from __future__ import annotations

import sys
import glob
import json
import argparse
from pathlib import Path
from dataclasses import dataclass

import numpy as np

WAVE4 = "checkpoints/short_programs_w4rot*.json"
ONE_TURN = (
    "checkpoints/short_programs_w1*.json",
    "checkpoints/short_programs_w3cut*.json",
)
NULLS = ("dealt", "atoms", "words")


def main() -> None:
    args = parse_args()
    two = read_rows([args.wave4], keep=None, label="two turns")
    wanted = {twin_name(r.program) for r in two.values()}
    one = read_rows(list(args.one_turn), keep=wanted, label="one turn")

    named = [two[p] for p in args.programs]
    by_value = sorted(two.values(), key=lambda r: -r.value)
    print_pairs("named programs (--programs)", named, one)
    print_pairs(f"the {args.top} best by V", by_value[: args.top], one)
    print_pairs(
        f"the {args.top} best by V without input any",
        [r for r in by_value if r.kind != "any"][: args.top],
        one,
    )
    print_kinds(two, one)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--wave4", default=WAVE4)
    parser.add_argument(
        "--one-turn",
        nargs="+",
        default=ONE_TURN,
        help="first match wins, in this order",
    )
    parser.add_argument("--programs", nargs="*", default=[])
    parser.add_argument("--top", type=int, default=10)
    return parser.parse_args()


def read_rows(patterns: list[str], keep: set[str] | None, label: str) -> dict[str, Row]:
    """
    The straightened records of the checkpoints, one file at a time; with `keep` only the names in it, by the twin's
    name. Within one pattern a name twice is an error; across patterns the first pattern wins.
    """
    rows: dict[str, Row] = {}
    for pattern in patterns:
        files = sorted(glob.glob(pattern))
        seen: dict[str, Row] = {}
        identities = set()
        for f in files:
            checkpoint = json.loads(Path(f).read_text())
            if checkpoint.get("text") != "manuscript":
                continue

            identities.add(
                (checkpoint["registration"][:12], checkpoint["sources"]["sha256"][:8])
            )
            kind = (
                checkpoint["family"].split(":")[0] if checkpoint.get("family") else ""
            )
            for record in checkpoint["records"]:
                name = (
                    record["program"] if keep is None else twin_name(record["program"])
                )
                if keep is not None and record["program"] != name:
                    continue
                if keep is not None and name not in keep:
                    continue
                if record.get("dropped") or not is_straightened(record):
                    continue
                if name in seen:
                    raise ValueError(f"{name} twice in {pattern}")
                seen[name] = Row.of(record, kind)

        added = {k: v for k, v in seen.items() if k not in rows}
        rows.update(added)
        print(
            f"{label}: {pattern}: {len(files)} files, registration / reading layer {sorted(identities)}, "
            f"{len(seen)} straightened rows kept, {len(added)} new"
        )
    return rows


def is_straightened(record: dict) -> bool:
    """As the floor counts it: read and both nulls at least 50 letters (short_programs_tworot_floor.Table)."""
    return all(
        record[k] is not None for k in ("gain_order", "gain_words", "gain_c_atoms")
    )


def twin_name(program: str) -> str:
    return program.split("%")[0].split("^")[0]


def print_pairs(title: str, rows: list[Row], one: dict[str, Row]) -> None:
    print(f"\n{title}:")
    print(
        f"{'program':54s} {'kind':4s} {'tables':>6s} | {'V two':>9s} {'V one':>9s} {'dV':>7s} | "
        f"{'read two':>8s} {'one':>5s} | {'atoms two':>9s} {'one':>5s} | {'gain_w two':>10s} {'one':>7s} | "
        f"{'gain_o two':>10s} {'one':>7s} | {'dV dealt':>8s} {'dV atoms':>8s} {'dV words':>8s}"
    )
    for r in rows:
        t = one.get(twin_name(r.program))
        head = f"{r.program:54s} {r.kind:4s} {r.tables:6d} | {r.value:9.1f}"
        if t is None:
            print(f"{head} {'no twin':>9s}")
            continue
        print(
            f"{head} {t.value:9.1f} {r.value - t.value:7.1f} | {r.read:8.3f} {t.read:5.3f} | {r.read_atoms:9.3f} "
            f"{t.read_atoms:5.3f} | {r.gain_words:10.1f} {t.gain_words:7.1f} | {r.gain_order:10.1f} {t.gain_order:7.1f} | "
            + " ".join(f"{r.nulls[n] - t.nulls[n]:8.1f}" for n in NULLS)
        )


def print_kinds(two: dict[str, Row], one: dict[str, Row]) -> None:
    """Every pair by the job's kind: medians of the differences, how often the gains grew."""
    print(
        "\nevery pair by kind (two turns minus one; medians; 'up' = share of pairs where it grew):"
    )
    print(
        f"{'kind':5s} {'pairs':>6s} {'no twin':>7s} | {'dV':>7s} {'dV dealt':>8s} {'dV atoms':>8s} {'dV words':>8s} | "
        f"{'d read':>6s} {'d atoms':>7s} | {'d gain_o':>8s} {'up':>5s} {'p90':>6s} | {'d gain_w':>8s} {'up':>5s} {'p90':>6s} | "
        f"{'read-atoms two':>14s} {'one':>6s}"
    )
    kinds = sorted({r.kind for r in two.values()})
    for kind in kinds + ["all"]:
        members = [r for r in two.values() if kind in ("all", r.kind)]
        pairs = [
            (r, one[twin_name(r.program)])
            for r in members
            if twin_name(r.program) in one
        ]
        if not pairs:
            print(f"{kind:5s} {0:6d} {len(members):7d}")
            continue

        d_order = [a.gain_order - b.gain_order for a, b in pairs]
        d_words = [a.gain_words - b.gain_words for a, b in pairs]
        print(
            f"{kind:5s} {len(pairs):6d} {len(members) - len(pairs):7d} | {median([a.value - b.value for a, b in pairs]):7.1f} "
            + " ".join(
                f"{median([a.nulls[n] - b.nulls[n] for a, b in pairs]):8.1f}"
                for n in NULLS
            )
            + f" | {median([a.read - b.read for a, b in pairs]):6.3f} {median([a.read_atoms - b.read_atoms for a, b in pairs]):7.3f}"
            + f" | {median(d_order):8.1f} {np.mean(np.array(d_order) > 0):5.2f} {np.percentile(d_order, 90):6.1f}"
            + f" | {median(d_words):8.1f} {np.mean(np.array(d_words) > 0):5.2f} {np.percentile(d_words, 90):6.1f}"
            + f" | {median([a.read - a.read_atoms for a, b in pairs]):14.3f} {median([b.read - b.read_atoms for a, b in pairs]):6.3f}"
        )


def median(values: list[float]) -> float:
    return float(np.median(values))


@dataclass
class Row:
    program: str
    kind: str
    tables: int
    value: float
    read: float
    read_atoms: float
    gain_order: float
    gain_words: float
    nulls: dict[str, float]

    @classmethod
    def of(cls, record: dict, kind: str) -> Row:
        return cls(
            record["program"],
            kind,
            record.get("distinct", 0),
            record["text"]["V"],
            record["text"]["words_read"],
            record["atoms"]["words_read"],
            record["gain_order"],
            record["gain_words"],
            {n: record[n]["V"] for n in NULLS},
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
