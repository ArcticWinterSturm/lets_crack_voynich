"""
The best programs of every s2 family of the brute force on the manuscript (lamac_hruba.py, tag
shbench_open_s2_cap1 / cap2 and their _ind_ / _prevword_ variants), read from the finished checkpoints
checkpoints/hruba_<i>of20_<language>_shbench_open_s2_<variant>.json one file at a time.

Question  how far does the best program of each s2 family get above reading without the wheel, and does any
          reach the reading threshold +0.40?
Measure   per annealed program: vs single (bits per piece without the wheel less with it) and the ranking score of
          s2, min(gain over the null, vs single); programs whose output does not depend on the turn
          (turn_matters false, a fixed table) are dropped first, as lamac_hruba_rank does.
Null      the s2 null of each program (the same program on the wheel with each ring's texts shuffled).
Control   none here; the plants of these families are the hruba_plant_* checkpoints, which are skipped. Score s2 does
          not see a plant the program writes only in part (data/hruba_score_summary_run.txt), so these numbers rule
          nothing out.
Merging   none; the reading is the one the jobs ran with (sh bench, bench order open, p and f apart).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/hruba_s2_family_best.py > hruba_s2_family_best_run.txt
"""

from __future__ import annotations

import re
import json
from pathlib import Path
from collections import defaultdict
from dataclasses import field
from dataclasses import dataclass

CHECKPOINTS = Path("checkpoints")
NAME = re.compile(r"^hruba_(\d+)of20_([a-z]+)_shbench_open_s2_(cap\d(?:_[a-z0-9_]+)?)$")
THRESHOLD = 0.40
TOP = 3


@dataclass
class Family:
    shards: int = 0
    unfinished: int = 0
    annealed: int = 0
    fixed_tables: int = 0
    over_threshold: int = 0
    best_min: float = float("-inf")
    top: list[tuple] = field(default_factory=list)


def main() -> None:
    families: dict[str, Family] = defaultdict(Family)
    for path in sorted(CHECKPOINTS.glob("hruba_*of20_*_shbench_open_s2_*.json")):
        match = NAME.match(path.stem)
        if match is None:
            continue

        shard, language, variant = match.groups()
        family = families[variant]
        state = json.loads(path.read_text())
        family.shards += 1
        family.unfinished += not state.get("finished")
        for record in state["records"]:
            add_record(family, record, language, int(shard))

    print(f"s2 families on the manuscript, reading threshold vs single >= {THRESHOLD:+.2f}")
    print(f"{'family':22} {'shards':>6} {'unfin':>5} {'annealed':>8} {'fixed':>6} {'>=thr':>5} {'best vs':>8} {'best min':>8}")
    for variant in sorted(families):
        family = families[variant]
        best_vs = max(r[0] for r in family.top) if family.top else float("nan")
        print(f"{variant:22} {family.shards:6d} {family.unfinished:5d} {family.annealed:8d} {family.fixed_tables:6d} {family.over_threshold:5d} {best_vs:+8.3f} {family.best_min:+8.3f}")

    print()
    print(f"top {TOP} by vs single per family (vs single, gain, language, shard, cover, turn_cover, program)")
    for variant in sorted(families):
        print(f"== {variant}")
        for vs_single, gain, language, shard, cover, turn_cover, program in sorted(families[variant].top, reverse=True):
            print(f"   {vs_single:+.3f} {gain:+.3f} {language:10} s{shard:<2d} cover {cover:.2f} turn_cover {turn_cover} | {program}")


def add_record(family: Family, record: dict, language: str, shard: int) -> None:
    if "skipped" in record:
        return

    if not record.get("turn_matters"):
        family.fixed_tables += 1
        return

    family.annealed += 1
    family.over_threshold += record["vs_single"] >= THRESHOLD
    family.best_min = max(family.best_min, min(record["gain"], record["vs_single"]))
    item = (record["vs_single"], record["gain"], language, shard, record["cover"], record.get("turn_cover"), record["program"])
    family.top = sorted(family.top + [item], reverse=True)[:TOP]


if __name__ == "__main__":
    main()
