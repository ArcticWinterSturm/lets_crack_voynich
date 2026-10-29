"""
What the two fixes of 24 Oct 2026 (RemoteFox: "oprav obojí") do to the results of the sieve l2x / l2xd measured
before them (measure 1: readback on cells, nulls = words of hands 2+3), per hand.

Question  how many of today's survivors each fix cuts, and how many new survivors the neutral nulls could bring.
Readback  every survivor (some hand, kept conditions; every one of them read back under measure 1, the cut family)
          and a sample of the cores that read back under measure 1: sieve_axes.judge_readback on LETTERS with the
          record's seed (the record's own key draws), pass or not.
Nulls     a sample of the records that reached floors 2+3 (survivors of some hand, and cores cut for every hand):
          sieve_pool.evaluate again (readback mark, so floors 2+3 run whatever the readback says) with the record's
          seed and stream (class records: their split streams), the neutral nulls of measure 2; the verdict per
          hand against the record's. A new survivor = cut for the hand before, passes now.
Null      none needed: both sides are the same cores, scribes and seeds; only the measure differs. The kept
          conditions are today's (scripts/sieve_pool_check.json, the ones the records were made under).
Control   a record re-run under measure 1 reproduces its verdicts (checked apart, the code of HEAD before the fix).
Merged    nothing: survivors counted by core; a core that survives several hands counts in each.
Cost      (--cost) the jobs of l2xd cut finished in the last --since hours (the C sieve in the pool): a job's
          seconds under measure 2 = its readback seconds + floors 2+3 seconds of the cores (class blocks) that still
          read back on letters; the complement's = floors 2+3 of the floor-1 survivors that do not (their seconds
          where measured, else the mean of the measured); per l2x shard and per class block, scaled to the whole
          space; the nulls' change of the floors 2+3 time is not in it (re-run: 9.8 s locally either way).

Run from data/ (local checkpoints under checkpoints/, two processes at most):
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_fix_impact.py --survivors 60 --others 60 --workers 1 > sieve_fix_impact_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_fix_impact.py --cost --since 1.5 > sieve_fix_impact_cost_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import time
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_pool as sp  # noqa: E402
import sieve_axes as sx  # noqa: E402

SPACE = "l2xd"


def seed_of(r: dict) -> int:
    return sp.SEED * 1_000_003 + r.get("si", r["i"])


def readback_new(r: dict) -> tuple[int, bool, float]:
    core = sx.parse_core(r["core"])
    rb = sx.judge_readback(sp.device_of(core.program), core, seed_of(r))
    return r["i"], rb["passed"], round(rb["amb2"], 3)


def rerun(r: dict) -> tuple[int, dict, float]:
    t0 = time.time()
    core = sx.parse_core(r["core"])
    new = sp.evaluate(r["i"], core, sp.kept_conditions(), readback="mark", seed_index=r.get("si"), memo={} if r.get("rs") == "split" else None)
    return r["i"], new, time.time() - t0


def survives(r: dict, hand: str) -> bool:
    return sp.alive(r, hand, "plain")


def new_rb(core_text: str, seed: int) -> bool:
    core = sx.parse_core(core_text)
    return sx.judge_readback(sp.device_of(core.program), core, seed)["passed"]


def cost(since_h: float) -> None:
    """Measure-2 seconds of the l2xd cut jobs of the last since_h hours, per l2x shard / class block, and the complement."""
    now = time.time()
    singles, blocks = [], []
    f23_seen: list[float] = []
    for path in sorted(Path("checkpoints").glob("sieve_pool_l2xd_cut_*.json")):
        if now - path.stat().st_mtime > since_h * 3600:
            continue
        state = json.loads(path.read_text())
        if not state.get("finished"):
            continue
        kind = re.match(r"sieve_pool_l2xd_cut_([scf])", path.stem)[1]
        if kind == "s":
            n_shards = len(state["l2x_shards"].split(","))
            old = new = compl = 0.0
            unknown = 0
            for r in state["records"]:
                if "sec" not in r:
                    continue
                old += r["sec"]
                new += r.get("rb_sec", r["sec"])
                if r["f1"]:
                    continue
                f23 = r["sec"] - r["rb_sec"] if "hands" in r else None
                if f23 is not None:
                    f23_seen.append(f23)
                ok = new_rb(r["core"], seed_of(r)) if r.get("rbp") else False
                if ok:
                    new += f23
                elif f23 is not None:
                    compl += f23
                else:
                    unknown += 1
            singles.append((n_shards, old, new, compl, unknown))
        elif kind == "c":
            for r in state["records"]:
                if "v" not in r or not r["m"]:
                    continue
                members = len(r["m"])
                reached = any("hands" in v for v in r["v"])
                f1 = all(v["f1"] for v in r["v"])
                index = sp.space_of(SPACE).index_of(r["cls"][0], r["a"], r["cls"][1])
                ok = reached and new_rb(str(sp.space_of(SPACE).core_at(index)), sp.SEED * 1_000_003 + r["si"])
                f23 = r["sec"] - r["rb_sec"] if reached else None
                blocks.append((members, r["sec"], r["rb_sec"] + (f23 if ok else 0.0), f23 if reached and not ok else None, not f1 and not reached and not ok))
    mean_f23 = statistics.fmean(f23_seen) if f23_seen else float("nan")
    print(f"COST of measure 2 from the l2xd cut jobs of the last {since_h} h: {len(singles)} seeing jobs, {len(blocks)} class blocks; floors 2+3 of a core that reached them {mean_f23:.1f} s (mean of {len(f23_seen)})")
    shards = sum(x[0] for x in singles)
    old_s, new_s = sum(x[1] for x in singles) / shards, sum(x[2] for x in singles) / shards
    compl_s = (sum(x[3] for x in singles) + mean_f23 * sum(x[4] for x in singles)) / shards
    print(f"  per l2x shard (seeing cores): cut measure 1 {old_s:.1f} s, measure 2 {new_s:.1f} s; complement measure 2 {compl_s:.1f} s")
    per_job = [(x[2] / x[0]) for x in singles]
    print(f"  per l2x shard, measure 2 cut: median {statistics.median(per_job):.1f} s, p90 {sorted(per_job)[int(0.9 * len(per_job))]:.1f} s")
    old_b = statistics.fmean(b[1] for b in blocks)
    new_b = statistics.fmean(b[2] for b in blocks)
    cb_f23 = [b[3] for b in blocks if b[3] is not None]
    compl_b = statistics.fmean((b[3] if b[3] is not None else (statistics.fmean(cb_f23) if b[4] and cb_f23 else 0.0)) for b in blocks)
    print(f"  per class block: cut measure 1 {old_b:.1f} s (median {statistics.median(b[1] for b in blocks):.1f}), measure 2 {new_b:.1f} s (median {statistics.median(b[2] for b in blocks):.1f}, max {max(b[2] for b in blocks):.0f}); complement measure 2 {compl_b:.1f} s")
    n_shards, n_blocks = sp.L2XD_SHARDS["cut"], None
    classes = sp.blind_classes()
    space = sp.space_of(SPACE)
    passing = [(p_, a_) for p_, a_, f1 in classes if f1 and sp.twin_index(space, space.index_of(p_, 0, a_)) is None]
    n_blocks = len(passing) * len(sp.rule_blocks())
    for mode, s_sec, b_sec in (("cut", new_s, new_b), ("complement", compl_s, compl_b)):
        total = n_shards * s_sec + n_blocks * b_sec
        print(f"  {mode}: {n_shards} l2x shards x {s_sec:.1f} s + {n_blocks} class blocks x {b_sec:.1f} s = {total / 3600:,.0f} core-h = {total / 86400 / 60:.1f} days of 60 slots")
        for target in (900,):
            per_s = max(1, round(target / max(s_sec, 1e-9)))
            per_b = max(1, round(target / max(b_sec, 1e-9)))
            print(f"    jobs of ~{target // 60} min: {per_s} l2x shards a seeing job ({-(-n_shards // per_s)} jobs), {per_b} class blocks a class job ({-(-n_blocks // per_b)} jobs)")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--survivors", type=int, default=40)
    p.add_argument("--others", type=int, default=40)
    p.add_argument("--readback-sample", type=int, default=1000)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--seed", type=int, default=24)
    p.add_argument("--cost", action="store_true")
    p.add_argument("--since", type=float, default=1.5)
    a = p.parse_args()
    if a.cost:
        cost(a.since)
        return
    t0 = time.time()
    records = [r for r in sp.load_records([], measure=1) if "hands" in r]
    survivors = [r for r in records if any(survives(r, h) for h in sx.HANDS)]
    others = [r for r in records if not any(survives(r, h) for h in sx.HANDS)]
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nrecords of measure 1 that reached floors 2+3 (local checkpoints): {len(records)}; survivors of some hand {len(survivors)}; cut for every hand {len(others)}")
    print("survivors per hand: " + ", ".join(f"hand {h} {sum(survives(r, h) for r in survivors)}" for h in sx.HANDS))
    print(f"kept conditions: {', '.join(sp.kept_conditions())}; mark only {sp.MARK_ONLY}")
    pick = random.Random(a.seed)
    rb_sample = pick.sample(others, min(a.readback_sample, len(others)))

    print("\n1. READBACK ON LETTERS (measure 2), the records' own seeds")
    with ProcessPoolExecutor(a.workers) as ex:
        rb_surv = dict((i, (ok, amb)) for i, ok, amb in ex.map(readback_new, survivors, chunksize=20))
        rb_other = dict((i, (ok, amb)) for i, ok, amb in ex.map(readback_new, rb_sample, chunksize=20))
    print(f"  survivors: reads back on letters {sum(ok for ok, _ in rb_surv.values())} of {len(rb_surv)}")
    for h in sx.HANDS:
        alive_h = [r for r in survivors if survives(r, h)]
        kept = [r for r in alive_h if rb_surv[r["i"]][0]]
        print(f"   hand {h}: {len(alive_h)} survivors -> {len(kept)} read back on letters, the fix cuts {len(alive_h) - len(kept)}")
    cells = Counter()
    for r in survivors:
        core = sx.parse_core(r["core"])
        cells[(len(sp.device_of(core.program).cells) >= 19, rb_surv[r["i"]][0])] += 1
    print(f"  by cells >= 19 (the 19 letters of every language fit) x reads back: {dict(cells)}")
    print(f"  cut for every hand, sample {len(rb_other)} of {len(others)}: reads back on letters {sum(ok for ok, _ in rb_other.values())} ({sum(ok for ok, _ in rb_other.values()) / max(1, len(rb_other)):.1%}); all of them read back on cells")

    s_pick = pick.sample(survivors, min(a.survivors, len(survivors)))
    o_pick = pick.sample(others, min(a.others, len(others)))
    print(f"\n2. NEUTRAL NULLS (measure 2): floors 2+3 again for {len(s_pick)} survivors and {len(o_pick)} cores cut for every hand (readback mark)")
    with ProcessPoolExecutor(a.workers) as ex:
        got = {i: (new, dt) for i, new, dt in ex.map(rerun, s_pick + o_pick)}
    secs = [dt for _, dt in got.values()]
    for label, rows in (("survivors", s_pick), ("cut for every hand", o_pick)):
        print(f"  {label}:")
        for h in sx.HANDS:
            old = [r for r in rows if survives(r, h)]
            stay = [r for r in old if got[r["i"]][0]["hands"][h]["p"]]
            new = [r for r in rows if not survives(r, h) and got[r["i"]][0]["hands"][h]["p"] and not sp.stale(r, h)]
            both = [r for r in stay if got[r["i"]][0]["rbp"]]
            new_rb = [r for r in new if got[r["i"]][0]["rbp"]]
            print(f"   hand {h}: survived {len(old)}, still pass floors 2+3 {len(stay)}, and read back on letters {len(both)}; new passes {len(new)} of {sum(not survives(r, h) for r in rows)} cut before, {len(new_rb)} of them read back on letters")
    for r in s_pick:
        new = got[r["i"]][0]
        print(f"   {r['core']}: hands before {'+'.join(h for h in sx.HANDS if survives(r, h))}, now {'+'.join(h for h in sx.HANDS if new['hands'][h]['p']) or 'none'}; readback letters {new['rb']} {'pass' if new['rbp'] else 'FAIL'}; fails now " + "; ".join(f"{h}: {','.join(new['hands'][h].get('fails', [])[:4])}" for h in sx.HANDS if not new["hands"][h]["p"]))
    print(f"\n  time of a re-run (3 hands, readback mark): mean {sum(secs) / len(secs):.1f} s, max {max(secs):.0f} s; total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
