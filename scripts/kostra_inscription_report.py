"""
Sum of floor 0 (the seam table against whole families, seam_constraints.py), of floor 4 of the stateful breaker with the skeleton of the wheel (kostra_inscription.py, family kostra_p4) and
the state of the Rosetta run (f66r_stateful_wheel.py, family f66r_k*), read from the finished checkpoints.

Question  does any configuration of the skeleton encipher one of the 300 readings of the Latin words of f66r to
          the Voynich inscription above them (either reading of the last word)?
Measure   configurations in total, with impossible readings (some readings have more distinct letters than usable items), composing on the
          manuscript (a key exists for at least one reading x start), searches left open (NODES ran out);
          controls found / missed / without a plant; the space (input ring, cut, family + output ring, emit,
          reach, read, turn, step, seam variant, empty, pf, rs).
Null      none here: kostra_inscription.py computes the nulls only for configurations that compose on the
          manuscript.
Control   the planted configurations of every job (kostra_inscription.control).
Merged    nothing beyond kostra_inscription.py (ch -> e e, pf and rs folded per configuration).

With --variants: only floor 4 with the dictated readings (kostra_inscription_variants.py, family kostra_p4v), per
set (main: 1 920 readings in 41 patterns; abbr: struck zero as 1..3 unknown letters, 2 880 readings in 123 patterns)
x mode (words, merged): configurations, with impossible patterns, open searches, composing, controls.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription_report.py > kostra_inscription_report_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription_report.py --variants > kostra_inscription_variants_report_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import pool_outputs
from pathlib import Path
from collections import Counter

CHECKPOINTS = Path("checkpoints")
P4_JOBS = 385
P4V_JOBS = 1537
P4V_PATTERNS = {"main": (1920, 41), "abbr": (2880, 123)}
ROSETTA_JOBS = {2: 625, 4: 90}
DEVICE = re.compile(r"kostra_p4_k(\d)c(\d\d)(copy|signs)(\d)([a-z_0-9]+?)(?:r(nearest|next))?(o4)?\.json$")
CONFIG = re.compile(r"_(vword|char|line)(\d+)_seam(none|(?:fwd|rev)(?:ov|pr)\d+)_e(\d)_.*_pf(\w+?)_rs(\w+?)_")


def main() -> None:
    if "--variants" in sys.argv[1:]:
        p4v()
        return
    seam_floor()
    print()
    p4()
    print()
    rosetta()


def seam_floor() -> None:
    """Floor 0 (seam_constraints.py, outputs lamac_seamc_*_run.txt): per unit, in how many of the 5 cuts a family is CUT."""
    cut = {"letter": Counter(), "word": Counter()}
    control = {"letter": Counter(), "word": Counter()}
    files = pool_outputs.glob("lamac_seamc_*_run.txt")
    for path in files:
        for line in path.read_text().splitlines():
            m = re.match(r"\s+(text|page|line|page_place)\s+(letter|word)\s+\S+\s+(\d)/5$", line)
            if m:
                cut[m[2]][int(m[3])] += 1
            m = re.match(r"\s+(?:text|page|line|page_place)\s+\S+\s+(letter|word)\s+sound .* -> (\w+)$", line)
            if m:
                control[m[1]][m[2]] += 1
    print(f"== floor 0: seam table against families (seam_constraints, {len(files)} outputs: form x q x rs x 10 languages, 4 groupings each)")
    for unit in ("letter", "word"):
        print(f"   unit {unit:6} families cut in k of 5 cuts: " + ", ".join(f"{k}/5 {n}" for k, n in sorted(cut[unit].items())) + "; controls " + ", ".join(f"{v} {n}" for v, n in sorted(control[unit].items())))


def p4() -> None:
    files = sorted(CHECKPOINTS.glob("kostra_p4_*.json"))
    space: dict[str, Counter] = {k: Counter() for k in ("ring", "cut", "family+out", "emit", "reach", "read", "turn", "seam", "empty", "pf", "rs")}
    configs = impossible = composing = open_searches = finished = devices = 0
    controls = Counter()
    for path in files:
        state = json.loads(path.read_text())
        finished += bool(state.get("finished"))
        for c in state.get("control", []):
            controls["no plant" if c["found"] is None else "found" if c["found"] else "missed"] += 1
        m = DEVICE.match(path.name)
        if not m:
            continue
        devices += 1
        ring, cut, family, out, emit, reach, read = m.groups()
        for name, record in state["configs"].items():
            configs += 1
            impossible += "impossible" in record
            hits = record["manuscript"]
            composing += any(v for h in hits for r, v in h.items() if r not in ("open", "impossible"))
            open_searches += sum(h.get("open", 0) for h in hits)
            c = CONFIG.search(name)
            turn, _, seam, empty, pf, rs = c.groups()
            for key, value in (
                ("ring", ring), ("cut", cut), ("family+out", f"{family}{out}"), ("emit", emit), ("reach", reach or "at"),
                ("read", "over4" if read else "angle"), ("turn", turn), ("seam", seam), ("empty", empty), ("pf", pf), ("rs", rs),
            ):
                space[key][value] += 1
    print("== floor 4: Latin inscription of f66r through the skeleton of the wheel (kostra_p4)")
    print(f"   jobs finished {finished} of {P4_JOBS} (the control job + {devices} devices)")
    print("   readings 300 (word 1: 15, word 2: 4, word 3: 5) x targets 2 (ykeeschem, ykeischem); unit: Latin word -> Voynich word")
    print(f"   configurations {configs}; with impossible readings {impossible} (some readings have more distinct letters than usable items, the rest searched)")
    print(f"   composing on the manuscript {composing}; searches left open {open_searches}")
    print(f"   controls found {controls['found']}, missed {controls['missed']}, no plant {controls['no plant']}")
    print("== space (configurations per value)")
    for key, counter in space.items():
        print(f"   {key:10} " + ", ".join(f"{v} {n}" for v, n in sorted(counter.items())))


def p4v() -> None:
    files = sorted(CHECKPOINTS.glob("kostra_p4v_*.json"))
    rows: dict[tuple[str, str], Counter] = {}
    finished = 0
    check = Counter()
    for path in files:
        state = json.loads(path.read_text())
        finished += bool(state.get("finished"))
        m = re.search(r"_(main|abbr)_(words|merged)\.json$", path.name)
        if not m:
            for c in state.get("control", []):
                check["no plant" if c["found"] is None else "found" if c["found"] else "missed"] += 1
            continue
        row = rows.setdefault((m[1], m[2]), Counter())
        row["devices"] += 1
        for c in state.get("control", []):
            row["no plant" if c["found"] is None else "found" if c["found"] else "missed"] += 1
        for record in state["configs"].values():
            row["configs"] += 1
            row["impossible"] += "impossible" in record
            hits = record["manuscript"]
            row["composing"] += any(v for h in hits for r, v in h.items() if r not in ("open", "impossible"))
            row["open"] += sum(h.get("open", 0) for h in hits)
    print("== floor 4 with dictated readings: inscription of f66r through the skeleton of the wheel (kostra_p4v)")
    print(f"   jobs finished {finished} of {P4V_JOBS} (the control job + devices x set x mode); targets ykeeschem, ykeischem")
    print(f"   control job: found {check['found']}, missed {check['missed']}, no plant {check['no plant']}")
    print(f"   {'set':5} {'mode':7} {'readings':>8} {'patterns':>8} {'devices':>7} {'configs':>9} {'impossible':>10} {'open':>5} {'composing':>9} {'ctl found':>9} {'missed':>6} {'no plant':>8}")
    total = Counter()
    for (which, mode), row in sorted(rows.items(), key=lambda kv: (kv[0][0] != "main", kv[0][1] != "words")):
        total.update(row)
        n, k = P4V_PATTERNS[which]
        print(f"   {which:5} {mode:7} {n:>8} {k:>8} {row['devices']:>7} {row['configs']:>9} {row['impossible']:>10} {row['open']:>5} {row['composing']:>9} {row['found']:>9} {row['missed']:>6} {row['no plant']:>8}")
    print(f"   {'all':5} {'':7} {'':>8} {'':>8} {total['devices']:>7} {total['configs']:>9} {total['impossible']:>10} {total['open']:>5} {total['composing']:>9} {total['found']:>9} {total['missed']:>6} {total['no plant']:>8}")


def rosetta() -> None:
    done = Counter()
    tried = Counter()
    hits = Counter()
    for path in CHECKPOINTS.glob("f66r_k*_c23_*of*.json"):
        state = json.loads(path.read_text())
        if not state.get("finished"):
            continue
        ring = int(path.name[6])
        done[ring] += 1
        for r in state["records"]:
            kind = "manuscript" if r["label"].startswith("manuscript") else "null"
            tried[kind, r["mode"]] += r["configs_tried"]
            hits[kind, r["mode"]] += r["configs"]
    print("== Rosetta (Stateful Wheel f66r, invented rules)")
    print(f"   shards finished {sum(done.values())} of {sum(ROSETTA_JOBS.values())}: " + ", ".join(f"ring {k} {done[k]}/{n}" for k, n in ROSETTA_JOBS.items()))
    for kind, mode in sorted(tried):
        print(f"   {kind:10} {mode:7} configurations tried {tried[kind, mode]}, composing {hits[kind, mode]}")


if __name__ == "__main__":
    main()
