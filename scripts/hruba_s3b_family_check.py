"""
One s3b family of the brute force on the manuscript (lamac_hruba.py --score s3 --null-text shuffled --sample 18,
tag shbench_open_s3b_cap1[_<rule>]_nsh_s18), read from the finished checkpoints one file at a time: its controls
and the manuscript's distribution of the ranking statistic.

Question  does any program of the family read the manuscript above the threshold of the second stage (rank >= +0.15
          at 18 pages), and does the family's tail look like the null's (no heavy tail, which would point at the
          null again)?
Measure   per annealed program rank = min(gain, gain_diff): the gain per written piece over the regrouped null, and
          that gain less the same program's gain on the text with its words shuffled across the lines. Per language
          and over all: median, MAD, p90, p99, max, how many at +0.15, how many exactly 0 (a single piece type per
          cell, a plain substitution); the same once more for the programs whose output depends on the turn
          (turn_matters; a fixed table reads the same at every turn, so it says nothing about the turns); the top 25
          with z = (rank - median) / (1.4826 MAD).
Null      the s3b null of every program (its written pieces regrouped into cells of the same counts) and the
          shuffled-words text (nsh).
Control   the family's hruba_plant_* checkpoints: the planted program's place among the annealed programs by rank
          (k3 prev whole + next next proj_above for msh, k2 opposite prev proj_above + prev prev proj_below for
          msh_ins80), the best other program, the key letters back.
Merging   none; the reading is the one the jobs ran with (sh bench, bench order open, p and f apart).

Run from data/:
python3 ../scripts/hruba_s3b_family_check.py [page|prevword_k0|ind_k0|...] > hruba_s3b_page_check_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import heapq
import statistics
from pathlib import Path

CHECKPOINTS = Path("checkpoints")
PLANT_A = "k2 opposite prev proj_above + prev prev proj_below"
PLANT_K3 = "k3 prev whole + next next proj_above"
THRESHOLD = 0.15
TOP = 25


def main() -> None:
    family = sys.argv[1] if len(sys.argv) > 1 else "page"
    rule = "" if family == "page" else f"_{family}"
    manuscript = re.compile(rf"^hruba_(\d+)of\d+_([a-z]+)_shbench_open_s3b_cap1{rule}_nsh_s18\.json$")
    control = re.compile(rf"^hruba_plant_\d+of\d+_([a-z]+)_shbench_open_s3b_cap1{rule}_nsh_s18_(msh\w*)\.json$")
    controls, ranks, moving, shards, top, unfinished = [], {}, {}, {}, [], 0
    for path in sorted(CHECKPOINTS.iterdir()):
        m, c = manuscript.match(path.name), control.match(path.name)
        if not (m or c):
            continue
        finished, rows = annealed(path)
        if not finished:
            unfinished += 1
            continue
        if c:
            controls.append(control_line(c[2], c[1], rows))
            continue
        shard, lang = int(m[1]), m[2]
        shards[lang] = shards.get(lang, 0) + 1
        ranks.setdefault(lang, []).extend(rank(r) for r in rows)
        moving.setdefault(lang, []).extend(rank(r) for r in rows if r.get("turn_matters"))
        for r in rows:
            name = r["program"] if r.get("turn_matters") else f"[table] {r['program']}"
            item = (rank(r), lang, shard, name, r["cover"], r["written"], r["gain"], r.get("gain_diff", r["gain"]), r.get("letters"), r.get("letters_null"), r.get("lexicon"))
            (heapq.heappush if len(top) < TOP else heapq.heappushpop)(top, item)
    print(f"family {family}; unfinished checkpoints skipped {unfinished}")
    print("controls: plant shape, language | plant's place of annealed | its rank | best other program | key letters back | written pieces")
    for line in sorted(controls):
        print(line)
    every, every_moving = [], []
    for lang in sorted(ranks):
        every += ranks[lang]
        every_moving += moving[lang]
        describe(f"{lang} ({shards[lang]} shards)", ranks[lang])
        describe("  turn matters only", moving[lang])
    if not every:
        return
    describe("all", every)
    describe("all, turn matters only", every_moving)
    med = statistics.median(every)
    mad = statistics.median(abs(x - med) for x in every) or 1.0
    print(f"top {TOP} by rank ([table] = turn_matters false): rank language shard program | cover written gain diff letters null lexicon | z over all")
    for rk, lang, shard, name, cover, written, gain, diff, letters, null, lexicon in sorted(top, reverse=True):
        print(f"  {rk:+.3f} {lang:11} {shard:3} {name:66} | {cover:.2f} {written:6} {gain:+.3f} {diff:+.3f} {letters} {null} {lexicon} | z {(rk - med) / (1.4826 * mad):.1f}")


def rank(r: dict) -> float:
    return min(r["gain"], r.get("gain_diff", r["gain"]))


def annealed(path: Path) -> tuple[bool, list[dict]]:
    saved = json.loads(path.read_text())
    return bool(saved.get("finished")), [r for r in saved["records"] if "gain" in r and "skipped" not in r]


def control_line(kind: str, lang: str, rows: list[dict]) -> str:
    plant = PLANT_A if "ins" in kind else PLANT_K3
    rows = sorted(rows, key=rank, reverse=True)
    place = next((i + 1 for i, r in enumerate(rows) if r["program"] == plant), None)
    other = max((rank(r) for r in rows if r["program"] != plant), default=float("nan"))
    if place is None:
        return f"  {kind:10} {lang:11} plant NOT annealed of {len(rows)} | best other {other:+.3f}"
    mine = rows[place - 1]
    return f"  {kind:10} {lang:11} {place}/{len(rows)} | {rank(mine):+.3f} | best other {other:+.3f} | {mine.get('letters_right')}/{mine.get('letters_of')} | {mine.get('written')}"


def describe(label: str, xs: list[float]) -> None:
    if not xs:
        print(f"  {label:26} n      0")
        return
    xs = sorted(xs)
    med = statistics.median(xs)
    mad = statistics.median(abs(x - med) for x in xs)
    at = lambda share: xs[min(len(xs) - 1, int(share * len(xs)))]
    print(f"  {label:26} n {len(xs):6}  median {med:+.4f}  MAD {mad:.4f}  p90 {at(0.9):+.3f}  p99 {at(0.99):+.3f}  max {xs[-1]:+.3f}  at +{THRESHOLD:.2f}: {sum(x >= THRESHOLD for x in xs)}  exactly 0: {sum(x == 0 for x in xs)}")


if __name__ == "__main__":
    main()
