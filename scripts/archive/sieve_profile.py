"""
Where the time of the sieve (sieve_pool.py, l2x / l2xd) goes, on real cores.

Question  which parts of a core's run cost what: floor 1, the readback, and in floors 2+3 the walk (the text of
          the machine with the scribe, sieve_axes.generate), every measure step of sieve_targets.Lazy (its own time
          without the burns), the burns (draws of steps not measured, sieve_targets.burn), the free groups.
Cores     records of the local checkpoints (data/checkpoints/sieve_pool_l2x*_cut_*.json) whose core reached
          floors 2+3, spread evenly; for each one scan of floors 2+3 (one hand by turns, the core's first scribe,
          its stream as in class mode) = up to 45 texts, plus floor 1 and the readback.
Backend   whatever native_sieve.BACKEND says (python before native_sieve existed); VOYNICH_NATIVE=0 for the Python code. The texts and measures are the
          same either way (native_sieve.py), only the time differs.
Merges    nothing; times are wall seconds of one process.

Run from data/ (2 processes at most on the staging machine; --part k --parts n splits the cores, summary adds):
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_profile.py run --cores 12 --part 0 --parts 2 --out sieve_profile_0.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_profile.py summary sieve_profile_python.json > sieve_profile_run.txt   (VOYNICH_NATIVE=0 run --out sieve_profile_python.json)
"""

from __future__ import annotations

import sys
import glob
import json
import time
import random
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_pool as sp  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_targets as st  # noqa: E402


def reached_floors23() -> list[int]:
    """Indices (l2x) of the checkpointed cores that reached floors 2+3, one file at a time."""
    out = []
    for path in sorted(glob.glob("checkpoints/sieve_pool_l2x_cut_*.json")):
        for r in json.loads(Path(path).read_text()).get("records", []):
            if "hands" in r and "i" in r:
                out.append(r["i"])
    return out


def run(args: argparse.Namespace) -> None:
    cores = reached_floors23()
    step = max(1, len(cores) // (args.cores * args.parts))
    sel = cores[::step][args.part :: args.parts][: args.cores]
    kept = sp.kept_conditions()
    times: Counter = Counter()
    burn, measure, free, generate = st.burn, st.Lazy.measure, st.Lazy.free, sx.generate

    def timed_burn(rng, lengths):
        t = time.perf_counter()
        burn(rng, lengths)
        times["burn"] += time.perf_counter() - t

    def timed_measure(self, step_name, rng):
        if step_name in self.measured:
            return
        t = time.perf_counter()
        measure(self, step_name, rng)
        times[f"measure {step_name}"] += time.perf_counter() - t

    def timed_free(self, group):
        t = time.perf_counter()
        free(self, group)
        times[f"measure {group[0]}"] += time.perf_counter() - t

    def timed_generate(*a, **k):
        t = time.perf_counter()
        out = generate(*a, **k)
        times["walk (generate)"] += time.perf_counter() - t
        times["#texts"] += 1
        return out

    st.burn, st.Lazy.measure, st.Lazy.free, sx.generate = timed_burn, timed_measure, timed_free, timed_generate
    space = sp.Space("l2x")
    start = time.perf_counter()
    for j, index in enumerate(sel):
        core = space.core_at(index)
        seed = sp.SEED * 1_000_003 + index
        t = time.perf_counter()
        device = sp.device_of(core.program)
        sp._FLOOR1.clear()
        sp.floor1_of(core)
        times["floor 1"] += time.perf_counter() - t
        t = time.perf_counter()
        sx.judge_readback(device, core, seed)
        times["readback"] += time.perf_counter() - t
        hand = sx.HANDS[j % 3]
        scribe = sp.scribes_for(seed)[0]
        t = time.perf_counter()
        r = sp.floors23_m1(device, core, scribe, hand, kept, random.Random(f"{seed}/{hand}/{scribe}"))
        times["floors 2+3"] += time.perf_counter() - t
        print(f"{j + 1}/{len(sel)} {core} hand {hand}: {r['texts']} texts", flush=True)
    times["all"] = time.perf_counter() - start
    backend = getattr(sys.modules.get("native_sieve"), "BACKEND", "python")
    Path(args.out).write_text(json.dumps({"backend": backend, "cores": len(sel), "times": times}))


def summary(args: argparse.Namespace) -> None:
    parts = [json.loads(Path(f).read_text()) for f in args.files]
    times: Counter = Counter()
    for p in parts:
        times.update(p["times"])
    texts = times.pop("#texts")
    total = times["all"]
    print(__doc__.split("\n\n")[0].strip())
    print(f"backend {', '.join(sorted({p['backend'] for p in parts}))}; {sum(p['cores'] for p in parts)} cores, {texts} texts of floors 2+3, {total:.0f} s")
    print(f"{'part':24s} {'share':>7s} {'ms/text':>8s}")
    inside = {"floors 2+3", "all"}
    for name, v in sorted(times.items(), key=lambda x: -x[1]):
        if name not in inside:
            print(f"{name:24s} {100 * v / total:6.1f} % {1000 * v / texts:8.1f}")
    rest = times["floors 2+3"] - sum(v for k, v in times.items() if k.startswith(("measure", "burn", "walk")))
    print(f"{'rest of floors 2+3':24s} {100 * rest / total:6.1f} % {1000 * rest / texts:8.1f}")
    print(f"{'floors 2+3 together':24s} {100 * times['floors 2+3'] / total:6.1f} % {1000 * times['floors 2+3'] / texts:8.1f}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("--cores", type=int, default=12)
    r.add_argument("--part", type=int, default=0)
    r.add_argument("--parts", type=int, default=1)
    r.add_argument("--out", required=True)
    s = sub.add_parser("summary")
    s.add_argument("files", nargs="+")
    args = p.parse_args()
    run(args) if args.command == "run" else summary(args)


if __name__ == "__main__":
    main()
