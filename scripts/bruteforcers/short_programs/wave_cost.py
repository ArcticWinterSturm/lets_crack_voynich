"""
What the first wave costs per family over f58r, one x86 core (RemoteFox 3 Nov 2026: "tolik compute že zkusíme úplně všechno";
the controller: cost is no reason to drop anything, say it per family). Nothing about the manuscript is read out of it.

Question  Seconds per program, the share the filter of nonsense stops, core-hours per family, peak memory, jobs of an hour.
Measure   a random sample per family: the cheap stage on FILTER_SAMPLE, the full record (scoring.score_program: text and three
          nulls) on SCORE_SAMPLE of those that pass. Family total = programs x (cheap + pass share x score).
Null      none; a timing. Control: the same record as the job's.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/wave_cost.py > results/2026-11-03_short_programs_walks/wave_cost_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import resource
import multiprocessing

from box import sources
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import short_programs as lamac

FILTER_SAMPLE = 20
SCORE_SAMPLE = 2
SEED = 5
READERS = (None, "thread")

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    families = families_of_the_space(args.max_period)
    with multiprocessing.Pool(args.workers, init_worker) as pool:
        total = 0.0
        for cuts in READERS:
            for name, count, names in families:
                cheap = pool.map(cheap_of, [(p, cuts) for p in names[:FILTER_SAMPLE]])
                live = [c[0] for c in cheap if c[2] is None]
                share = len(live) / max(1, len(cheap))
                seconds = sum(c[1] for c in cheap) / max(1, len(cheap))
                scored = pool.map(score_of, [(p, cuts) for p in live[:SCORE_SAMPLE]])
                mean = sum(s[0] for s in scored) / max(1, len(scored))
                memory = max((s[1] for s in scored), default=0)
                hours = count * (seconds + share * mean) / 3600
                total += hours
                print(
                    f"reader {str(cuts):7s} {name:40s} programs {count:7d} | cheap {seconds:5.2f} s, passes {share:.2f} | full {mean:6.0f} s (n={len(scored)}), peak {memory} MB | {hours:9.1f} core-hours, about {round(hours):7d} jobs of an hour",
                    flush=True,
                )
    print(f"everything above: {total:.0f} core-hours", flush=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--max-period", type=int, default=st.MAX_PERIOD)
    return p.parse_args()


def families_of_the_space(max_period: int) -> list[tuple[str, int, list[str]]]:
    """Name, how many programs, a shuffled sample of names."""
    rng = random.Random(SEED)
    bases = lamac.wave_bases()
    fixed = [p["name"] for p in lamac.wave_programs("quarter")]
    anys = [p["name"] for p in lamac.wave_programs("any")]
    rng.shuffle(fixed)
    rng.shuffle(anys)
    out = [("fixed quarter", len(fixed), fixed[:FILTER_SAMPLE]), ("any (own table)", len(anys), anys[:FILTER_SAMPLE])]
    by_family: dict[str, list[st.Walk]] = {}
    for walk in st.walks(max_period):
        by_family.setdefault(walk.family, []).append(walk)
    for name, walks in by_family.items():
        names = [lamac.walk_program(rng.choice(walks).name, rng.choice(bases)).name for _ in range(FILTER_SAMPLE)]
        out.append((name, len(bases) * len(walks), names))
    return out


def init_worker() -> None:
    lines = rd.manuscript_lines()
    _WORKER["whole"] = sc.Context.of(rd.manuscript_sections(), lines=lines, all_cuts=True)
    _WORKER["thread"] = _WORKER["whole"].with_page(_WORKER["whole"].sections, "thread")


def context_of(cuts: str | None) -> sc.Context:
    return _WORKER["thread"] if cuts else _WORKER["whole"]


def cheap_of(job: tuple) -> tuple[str, float, str | None]:
    name, cuts = job
    ctx = context_of(cuts)
    program = lamac.program_named(name)
    started = time.perf_counter()
    book = ctx.book(program)
    if not (book >= 0).any():
        return name, time.perf_counter() - started, "no setting"
    shape = sc.output_shape(sc.flat_reading(ctx, book, program, ctx.reader(program)))
    return name, time.perf_counter() - started, sc.why_dropped(shape)


def score_of(job: tuple) -> tuple[float, int]:
    name, cuts = job
    ctx = context_of(cuts)
    program = lamac.program_named(name)
    started = time.perf_counter()
    sc.score_program(ctx, program)
    return time.perf_counter() - started, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
