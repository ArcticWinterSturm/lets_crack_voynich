"""
Can a small sample of texts cut a core before the full scan of floors 2+3 (sieve_pool.floors23_m1: 4 scribes x 9
languages x 5 F = 180 texts a hand), without cutting a core the full scan passes?

Measure   for a core and hand, every kept condition (but the hand's MARK_ONLY) on the texts of a sample: its
          distance outside the hand's band (sieve_axes.bands) in units of the condition's spread (interquartile
          range over every sample text of the hand); a cut when some condition is beyond a margin in EVERY sample
          text (and, as a second rule, when the sum of distances is beyond a margin in every text).
Data      cores of the local checkpoints (data/checkpoints/sieve_pool_l2x*_cut_*.json) that reached floors 2+3,
          half with a hand that passed the full scan, half with none; per hand 24 texts: the core's 4 scribes
          (sieve_pool.scribes_for) x 3 languages (drawn per core and hand) x F 0.14 and 0.5, a stream of its own
          (seed/pre/hand), every kept condition measured (sieve_targets.measures).
Verdict   per subset of the 24 texts the margin over the worst passing hand (no passing hand cut) and how many
          failing hands it cuts; the full scan's verdict is the checkpoint's.
Null      none needed: the question is the safety and the yield of the cut on known verdicts.

Run from data/ (sample: 2 processes at most, ~1.5 min a core with the Python code):
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_two_phase.py sample --each 90 --part 0 --parts 2 --out sieve_two_phase_sample_0.jsonl
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_two_phase.py summary sieve_two_phase_sample.jsonl > sieve_two_phase_run.txt
"""

from __future__ import annotations

import sys
import glob
import json
import random
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_pool as sp  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_targets as st  # noqa: E402
import sieve_grammar as sg  # noqa: E402

F_SAMPLE = (0.14, 0.5)
LANGS_SAMPLE = 3
SUBSETS = {
    "1 scribe x 1 language x 1 F": lambda t, li: t["s"] == 0 and li == 0 and t["f"] == 0.14,
    "1 scribe x 3 languages x 1 F": lambda t, li: t["s"] == 0 and t["f"] == 0.14,
    "4 scribes x 1 language x 1 F": lambda t, li: li == 0 and t["f"] == 0.14,
    "4 scribes x 1 language x 2 F": lambda t, li: li == 0,
    "4 scribes x 3 languages x 1 F": lambda t, li: t["f"] == 0.14,
    "4 scribes x 3 languages x 2 F": lambda t, li: True,
}


def checkpointed() -> list[tuple[int, dict]]:
    """(index, {hand: passed}) of the cores of the local l2x cut checkpoints that reached floors 2+3."""
    out = []
    for path in sorted(glob.glob("checkpoints/sieve_pool_l2x_cut_*.json")):
        for r in json.loads(Path(path).read_text()).get("records", []):
            if "hands" in r and "i" in r:
                out.append((r["i"], {h: x["p"] for h, x in r["hands"].items()}))
    return out


def sample(args: argparse.Namespace) -> None:
    cores = checkpointed()
    passing = [c for c in cores if any(c[1].values())]
    failing = [c for c in cores if not any(c[1].values())]
    sel = passing[:: max(1, len(passing) // args.each)][: args.each] + failing[:: max(1, len(failing) // args.each)][: args.each]
    kept = sp.kept_conditions()
    want = set(kept) | {"M1"}
    space = sp.Space("l2x")
    with open(args.out, "a") as fh:
        for index, verdict in sel[args.part :: args.parts]:
            core = space.core_at(index)
            seed = sp.SEED * 1_000_003 + index
            device = sp.device_of(core.program)
            if sp.floor1_of(core):
                continue
            for hand in sx.HANDS:
                r = random.Random(f"{seed}/pre/{hand}")
                langs = r.sample(sg.LANGUAGES, LANGS_SAMPLE)
                texts = []
                for s, scribe in enumerate(sp.scribes_for(seed)):
                    for group in langs:
                        key_seed = r.randrange(2**31)
                        for f in F_SAMPLE:
                            pages, _ = sx.generate(device, core, scribe, group, f, random.Random(key_seed), hand)
                            v = st.measures(pages, random.Random(key_seed), want)
                            texts.append({"s": s, "g": group, "f": f, "v": {k: v[k] for k in want}})
                fh.write(json.dumps({"i": index, "core": str(core), "hand": hand, "p": verdict[hand], "texts": texts}) + "\n")
                fh.flush()


def summary(args: argparse.Namespace) -> None:
    recs = [json.loads(line) for f in args.files for line in open(f)]
    bands = sx.bands()
    kept = sp.kept_conditions()
    conds = {h: [c for c in kept if c not in sp.MARK_ONLY.get(h, ())] for h in sx.HANDS}
    scale = {}
    for h in sx.HANDS:
        for c in conds[h]:
            vals = sorted(t["v"][c] for r in recs if r["hand"] == h for t in r["texts"] if t["v"][c] == t["v"][c])
            scale[h, c] = max(vals[3 * len(vals) // 4] - vals[len(vals) // 4], 1e-9)

    def dist(h: str, c: str, v: float) -> float:
        lo, hi = bands[h][c]
        if v != v:
            return 0.0
        d = lo - v if lo is not None and v < lo else (v - hi if hi is not None and v > hi else 0.0)
        return d / scale[h, c]

    for r in recs:
        r["d"] = [{c: dist(r["hand"], c, t["v"][c]) for c in conds[r["hand"]]} for t in r["texts"]]
        langs = list(dict.fromkeys(t["g"] for t in r["texts"]))
        r["li"] = [langs.index(t["g"]) for t in r["texts"]]
    print(__doc__.split("\n\n")[0].strip())
    n_pass = sum(r["p"] for r in recs)
    print(f"{len({r['i'] for r in recs})} cores, {len(recs)} (core, hand): {n_pass} passed the full scan, {len(recs) - n_pass} failed; "
          f"passed by hand {', '.join(f'{h}: {sum(r['p'] for r in recs if r['hand'] == h)}' for h in sx.HANDS)}")
    for rule in ("one condition", "sum of distances"):
        print(f"\nrule: {rule} beyond the margin in every sample text (distance in interquartile ranges of the condition)")
        print(f"{'sample':32s} {'texts':>5s} {'worst pass':>10s}   margin -> failing hands cut (of {len(recs) - n_pass}), passing hands cut")
        for name, keep in SUBSETS.items():
            rows = []
            for r in recs:
                idx = [k for k, t in enumerate(r["texts"]) if keep(t, r["li"][k])]
                if rule == "one condition":
                    d = max(min(r["d"][k][c] for k in idx) for c in conds[r["hand"]])
                else:
                    d = min(sum(r["d"][k].values()) for k in idx)
                rows.append((d, r["p"]))
            worst = max(d for d, p in rows if p)
            cells = []
            for margin in (1.0, 2.0, worst * 1.2, worst * 1.5):
                cut_fail = sum(d > margin for d, p in rows if not p)
                cut_pass = sum(d > margin for d, p in rows if p)
                cells.append(f"{margin:7.2f} -> {cut_fail:3d}, {cut_pass:3d}")
            print(f"{name:32s} {len(idx):5d} {worst:10.2f}   " + " | ".join(cells))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("sample")
    s.add_argument("--each", type=int, default=90)
    s.add_argument("--part", type=int, default=0)
    s.add_argument("--parts", type=int, default=1)
    s.add_argument("--out", required=True)
    m = sub.add_parser("summary")
    m.add_argument("files", nargs="+")
    args = p.parse_args()
    sample(args) if args.command == "sample" else summary(args)


if __name__ == "__main__":
    main()
