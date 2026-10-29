"""
The summary of wheel_vm_power over its shards: the shards of a draw put together, the draw redrawn from its seed
(the same script, checked by sha256, and the same draw, checked by its fingerprint), the winner by excess and the
true program read back, box.control's measure on every draw (registered here again before the first one); per phase
the distribution of the winner's letters back (b), the share of draws that read ((b) >= READ_SHARE and >=
OVER_CHANCE x chance) = the power of floor 1, with its Wilson 95 % interval; beside it the ceiling (the true program
at the drawn settings), the true program's rank by excess, how often the winner is the true program or a twin one
axis away, and the guard against the rest of the phase: the space holds the true program, its neighbours and a
sample of the phase, the manuscript's search the whole phase; a winner whose z over the sampled far programs is
under sqrt(2 ln N) (the expected maximum of N normal draws, N = the phase's live programs) could lose to a far
program of the whole phase.

Inputs: pool checkpoints (.json) or try outputs (.txt, the printout with its RECORD line). A draw missing a shard,
an unfinished shard or a shard twice is reported and left out.

Run from data/ (local; ~20 s a draw):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_power_merge.py checkpoints/wheel_vm_power_*.json > wheel_vm_power_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import numpy as np
from box.wheel import readback
import wheel_vm_power as power
from box import control
from box import sources
from pathlib import Path
from collections import defaultdict

SAME = ("rule sha256", "script sha256", "measure sha256")
BINS = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 1.01)


def main() -> None:
    args = parse_args()
    draws, skipped, first = load(args.inputs)
    script_sha = control.run.file_sha(Path(power.__file__))
    if first["script sha256"] != script_sha:
        raise ValueError(f"the shards ran wheel_vm_power.py {first['script sha256'][:12]}, this one is {script_sha[:12]}: the draws cannot be redrawn")

    base = readback.Page.of_f66r()
    run_box = control.Control("wheel_vm_power", power.RULE, power.measure, seed=0, script=power.__file__)
    print(run_box.header(sources.banner(*base.provenance)))
    print(f"\nmerge: {len(draws)} complete draws from {len(args.inputs)} inputs; the shards' rule, script and measure sha256 equal this registration's")
    for line in skipped:
        print(f"  left out: {line}")
    if not draws:
        raise ValueError("no complete draw")

    world = readback.World.build()
    rows, readings = [], []
    for (phase, seed), shards in sorted(draws.items()):
        row, beside = measure_draw(world, base, run_box, phase, seed, shards)
        rows.append(row)
        readings += ["", f"seed {seed}", *beside]
        print(f"  measured phase {phase} seed {seed}: winner back {row['winner back']:.3f}, chance {row['chance']:.3f}", file=sys.stderr, flush=True)

    print("\n" + "\n".join(draw_table(rows)))
    print("\n" + "\n".join(summary(rows)))
    print("\nREADINGS: the winner's reading beside the plain text, the first lines of every draw")
    print("\n".join(readings))
    print(run_box.report())


def load(paths: list[str]) -> tuple[dict[tuple[str, int], list[dict]], list[str], dict]:
    """
    The complete draws (phase, seed) -> their shards, read one input at a time; what was left out; the first record.

    Raises:
        ValueError: Inputs under different rules, scripts or measures, or an edited header.
    """
    by_draw: dict[tuple[str, int], dict[int, dict]] = defaultdict(dict)
    skipped, first = [], None
    for name in sorted(paths):
        record = read_record(Path(name))
        if first is None:
            first = record
        for key in SAME:
            if record[key] != first[key]:
                raise ValueError(f"{name}: {key} {record[key][:12]} differs from {first[key][:12]} of {sorted(paths)[0]}")
        key = (record["phase"], record["seed"])
        if not record.get("finished"):
            skipped.append(f"{name}: unfinished ({len(record['ranked'])} programs ranked)")
        elif record["shard"] in by_draw[key]:
            skipped.append(f"{name}: phase {key[0]} seed {key[1]} shard {record['shard']} twice")
        else:
            by_draw[key][record["shard"]] = {k: record[k] for k in ("shards", "programs", "fingerprint", "ranked")}

    complete = {}
    for key, shards in by_draw.items():
        want = {s["shards"] for s in shards.values()}
        prints = {s["fingerprint"] for s in shards.values()}
        if len(want) != 1 or len(prints) != 1:
            skipped.append(f"phase {key[0]} seed {key[1]}: shards of different splits or draws")
        elif set(shards) != set(range(want.pop())):
            skipped.append(f"phase {key[0]} seed {key[1]}: shards {sorted(shards)} of {next(iter(shards.values()))['shards']}")
        else:
            complete[key] = list(shards.values())
    return complete, skipped, first or {}


def read_record(path: Path) -> dict:
    """
    A checkpoint (.json) or a try's printout (its RECORD line, the header above it), the header verified.

    Raises:
        ValueError: A printout without a RECORD line, or an edited header.
    """
    if path.suffix == ".json":
        record = json.loads(path.read_text())
    else:
        text = path.read_text()
        line = next((x for x in text.splitlines() if x.startswith(power.RECORD)), None)
        if line is None:
            raise ValueError(f"{path}: no {power.RECORD.strip()} line (the try did not finish)")
        record = json.loads(line[len(power.RECORD) :]) | {"header": text}
    control.verify_header(record["header"])
    return record


def measure_draw(world: readback.World, base: readback.Page, run_box: control.Control, phase: str, seed: int, shards: list[dict]) -> tuple[dict, list[str]]:
    """
    One draw redrawn, its shards' ranks put together, read back and measured.

    Raises:
        ValueError: The draw redrawn is not the one the shards searched.
    """
    n = shards[0]["programs"]
    draw = power.draw_one(phase, n, base, world, random.Random(power.draw_seed(phase, seed)))
    if draw.fingerprint() != shards[0]["fingerprint"]:
        raise ValueError(f"phase {phase} seed {seed}: the redrawn draw differs from the shards' (another wheel_vm or geo_readback?)")
    ranked = power.as_ranked({k: v for s in shards for k, v in s["ranked"].items()}, n)
    result = power.read_back(world, draw, ranked)
    row = run_box.manuscript(f"phase {phase} seed {seed:02d}", result)
    meta = {"phase": phase, "seed": seed, "text": draw.text, "changed": power.differences(draw.axes, draw.programs[result.winner]) or "-", "live": len(power.live_programs(phase))}
    return meta | row.values, result.beside


def draw_table(rows: list[dict]) -> list[str]:
    out = [
        "DRAWS: (a) true rank by excess (raw beside, ties with the true program); (b) winner's letters back and chance;",
        "  (c) winner = true program / twin one axis away / d = axes away; (d) ceiling = the true program at the drawn settings;",
        "  reads = (b) >= 0.3 and >= 2x chance; z far = the winner's excess over the sampled far programs",
        f"  {'phase':5s} {'seed':>4s}  {'text':38s} {'rank':>4s} {'raw':>4s} {'ties':>4s} {'(b)':>6s} {'chance':>6s} {'reads':>5s}  {'winner':6s} {'ceil':>6s} {'chance':>6s} {'start':>5s} {'z far':>6s}  winner changed",
    ]
    for r in sorted(rows, key=lambda r: (r["phase"], r["seed"])):
        who = "true" if r["winner is true"] else ("twin" if r["twin"] else f"d={r['distance']}")
        out.append(
            f"  {r['phase']:5s} {r['seed']:4d}  {r['text'][:38]:38s} {r['true rank']:4d} {r['raw rank']:4d} {r['ties']:4d} {r['winner back']:6.3f} {r['chance']:6.3f} {r['reads']:5d}  {who:6s} {r['ceiling']:6.3f} {r['ceiling chance']:6.3f} {'yes' if r['start right'] else 'no':>5s} {r['winner z far']:6.1f}  {r['changed']}"
        )
    return out


def summary(rows: list[dict]) -> list[str]:
    out = ["SUMMARY per phase: (b) = the winner's letters back; POWER = share of draws that read, Wilson 95 % interval"]
    for phase in [*power.PHASE_LIST, "all"]:
        mine = [r for r in rows if phase in ("all", r["phase"])]
        if not mine:
            continue
        b = np.array([r["winner back"] for r in mine])
        chance = np.array([r["chance"] for r in mine])
        n = len(mine)
        k = sum(r["reads"] for r in mine)
        ceiling_reads = [r for r in mine if power.reads(r["ceiling"], r["ceiling chance"])]
        k_ceiling = sum(r["reads"] for r in ceiling_reads)
        guarded = sum(r["winner z far"] >= math.sqrt(2 * math.log(r["live"])) for r in mine)
        lo, hi = wilson(k, n)
        hist = np.histogram(b, bins=BINS)[0]
        out += [
            f"  phase {phase}: {n} draws",
            f"    (b) min {b.min():.3f}  q25 {np.quantile(b, 0.25):.3f}  median {np.median(b):.3f}  q75 {np.quantile(b, 0.75):.3f}  max {b.max():.3f};  chance median {np.median(chance):.3f}",
            "    (b) histogram " + "  ".join(f"[{BINS[i]:.1f},{min(BINS[i + 1], 1.0):.1f}) {hist[i]}" for i in range(len(hist))),
            f"    POWER {k}/{n} = {k / n:.2f}  [{lo:.2f}, {hi:.2f}]",
            f"    ceiling reads in {len(ceiling_reads)}/{n}; power among those {k_ceiling}/{len(ceiling_reads)}" + (f" = {k_ceiling / len(ceiling_reads):.2f}" if ceiling_reads else ""),
            f"    winner: the true program {sum(r['winner is true'] for r in mine)}/{n} (tied with others in {sum(r['ties'] > 0 for r in mine)}), a twin {sum(r['twin'] for r in mine)}/{n}; true rank by excess median {np.median([r['true rank'] for r in mine]):.0f} (raw {np.median([r['raw rank'] for r in mine]):.0f}); true program's start found {sum(r['start right'] for r in mine)}/{n}",
            f"    guard: the winner's z over the far programs >= sqrt(2 ln N) of the whole phase in {guarded}/{n} draws (below it a far program of the phase may outrank it)",
        ]
    return out


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """The Wilson score interval of k successes in n."""
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("inputs", nargs="+", help="checkpoints (.json) or try outputs (.txt)")
    return p.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
