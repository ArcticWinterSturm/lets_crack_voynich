"""
Beside S13, from f66r (`qokeeody`, `ykeeody` open lines 54 and 55, the k_o runs further in the line are mostly
one `e`): is a run of `e` after `k` or `t` longer in the first word of a line? Mean length and share of runs of 2+
in the first word against the other words, per context, with a null of the lengths dealt among the runs of the
same context (DRAWS). A description and a hypothesis for S11 (the line as a planned unit), not a verdict.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/line_start_runs.py
"""

from __future__ import annotations

import sys
import random
import collections
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import common
import run_length as rl

DRAWS = 1000
CONTEXTS = (("k", "o"), ("k", "y"), ("k", "d"), ("t", "o"), ("t", "y"), ("t", "d"))


def main() -> None:
    rng = random.Random(24_11)
    for name in ("his pages", "ZL A", "ZL B"):
        text = common.text_set(name, "canon")
        print(f"\n{name} ({text.source[:80]}...)")
        runs = [r for r in rl.runs_of_text(text, "e canon") if (r.before, r.after) in CONTEXTS]
        groups = collections.defaultdict(list)
        for r in runs:
            groups[(r.before, r.after)].append(r)
        diff_all, null_all = first_minus_rest(runs), []
        for _ in range(DRAWS):
            dealt = []
            for members in groups.values():
                lengths = [r.length for r in members]
                rng.shuffle(lengths)
                dealt += [(r.slot, length) for r, length in zip(members, lengths)]
            null_all.append(first_minus_rest_pairs(dealt))
        mean = sum(null_all) / DRAWS
        sd = (sum((x - mean) ** 2 for x in null_all) / (DRAWS - 1)) ** 0.5
        print(f"  all six contexts: share of 2+ in the first word minus the rest {diff_all:+.3f}, null {mean:+.3f} sd {sd:.3f}, z {(diff_all - mean) / sd:+.2f}")
        for context, members in groups.items():
            first = [r.length for r in members if r.slot == 0]
            rest = [r.length for r in members if r.slot > 0]
            if first and rest:
                print(f"  {context[0]}_{context[1]}: first word {sum(x >= 2 for x in first)}/{len(first)} runs of 2+ ({sum(x >= 2 for x in first) / len(first):.2f}), other words {sum(x >= 2 for x in rest)}/{len(rest)} ({sum(x >= 2 for x in rest) / len(rest):.2f})")


def first_minus_rest(runs: list[rl.Run]) -> float:
    return first_minus_rest_pairs([(r.slot, r.length) for r in runs])


def first_minus_rest_pairs(pairs: list[tuple[int, int]]) -> float:
    first = [length >= 2 for slot, length in pairs if slot == 0]
    rest = [length >= 2 for slot, length in pairs if slot > 0]
    return sum(first) / len(first) - sum(rest) / len(rest)


if __name__ == "__main__":
    main()
