"""
What the first wave costs per family over f58r, one x86 core (RemoteFox 3 Nov 2026: "tolik compute že zkusíme úplně všechno";
the controller: cost is no reason to drop anything, say it per family). Nothing about the manuscript is read out of it.

Question  Seconds per program, the share the filter of nonsense stops, core-hours per family, peak memory, jobs of an hour.
Measure   a random sample per family: the cheap stage on FILTER_SAMPLE, the full record (scoring.score_program: text and three
          nulls) on SCORE_SAMPLE of those that pass. Family total = programs x (cheap + pass share x score).
Null      none; a timing. Control: the same record as the job's.
Wave 2    (--wave 2) the e / i step by paragraph (ei_wave.py): a family = a variation x a kind (fixed quarter, walks +1 / -1 /
          +2, driven walks, fixed cuts by the thread); the cheap stage on WAVE2_FILTER_SAMPLE per family, the full record on
          WAVE2_SCORE_SAMPLE per family, its time pooled over the variations of a kind (the variation does not change what
          reading costs, the doubled settings do).
Wave 3    (--wave 3) the e / i step by a clock of the reading (ei_clocks.py): the cheap stage on WAVE3_FILTER_SAMPLE per kind x
          clock x variation (the periods drawn together), the full record on WAVE3_SCORE_SAMPLE per kind x clock; seconds a
          program per kind x clock, what short_programs_eiclock.SECONDS_X86 holds.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/wave_cost.py > results/2026-11-03_short_programs_walks/wave_cost_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/wave_cost.py --wave 2 --workers 3 > results/2026-11-03_ei_wave2/wave_cost_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/wave_cost.py --wave 3 --workers 3 > results/2026-11-04_short_programs_eiclocks/wave_cost_run.txt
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
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_wave
from bruteforcers.short_programs import ei_clocks
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import short_programs as lamac

FILTER_SAMPLE = 20
SCORE_SAMPLE = 2
SEED = 5
READERS = (None, "thread")
WAVE2_FILTER_SAMPLE = 10
WAVE2_SCORE_SAMPLE = 1
WAVE3_FILTER_SAMPLE = 8
WAVE3_SCORE_SAMPLE = 3

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    if args.wave == 2:
        wave2(args.workers)
        return
    if args.wave == 3:
        wave3(args.workers)
        return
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
    p.add_argument("--wave", type=int, choices=(1, 2, 3), default=1)
    return p.parse_args()


def wave2(workers: int) -> None:
    """The families of wave 2 (module), their counts, the cheap stage per family, the full record pooled per kind."""
    families = families_of_wave2()
    measured = []
    with multiprocessing.Pool(workers, init_worker, (True,)) as pool:
        for kind, name, count, names in families:
            cheap = pool.map(cheap_of, [(p, None) for p in names[:WAVE2_FILTER_SAMPLE]])
            live = [c[0] for c in cheap if c[2] is None]
            scored = pool.map(score_of, [(p, None) for p in live[:WAVE2_SCORE_SAMPLE]])
            measured.append((kind, name, count, cheap, live, scored))
            print(f"# {name}: cheap {len(cheap)}, live {len(live)}, full {[round(s[0]) for s in scored]}", flush=True)
    pooled = {}
    for kind in {m[0] for m in measured}:
        times = [s[0] for m in measured if m[0] == kind for s in m[5]]
        pooled[kind] = sum(times) / max(1, len(times))
    print("full record pooled per kind: " + ", ".join(f"{k} {v:.0f} s" for k, v in sorted(pooled.items())), flush=True)
    total = 0.0
    by_variation: dict[str, float] = {}
    for kind, name, count, cheap, live, scored in measured:
        share = len(live) / max(1, len(cheap))
        seconds = sum(c[1] for c in cheap) / max(1, len(cheap))
        memory = max((s[1] for s in scored), default=0)
        hours = count * (seconds + share * pooled[kind]) / 3600
        total += hours
        variation = name.split()[0]
        by_variation[variation] = by_variation.get(variation, 0.0) + hours
        print(
            f"{name:34s} programs {count:7d} | cheap {seconds:5.2f} s, passes {share:.2f} | full {pooled[kind]:6.0f} s pooled, peak {memory} MB | {hours:8.1f} core-hours",
            flush=True,
        )
    print("per variation: " + ", ".join(f"{k} {v:.0f}" for k, v in by_variation.items()) + " core-hours", flush=True)
    print(f"everything above: {total:.0f} core-hours", flush=True)


def wave3(workers: int) -> None:
    """The families of wave 3 (module): the cheap stage per kind x clock x variation, the full record per kind x clock."""
    rng = random.Random(SEED)
    groups: dict[tuple[str, str, str], list[str]] = {}
    for family in ei_clocks.families():
        groups.setdefault((family.kind, family.clock, family.variation), []).append(family.tag)
    with multiprocessing.Pool(workers, init_worker, (True,)) as pool:
        cheap: dict[tuple[str, str, str], list] = {}
        for key, tags in groups.items():
            names = [sample_of(rng.choice(tags), rng) for _ in range(WAVE3_FILTER_SAMPLE)]
            cheap[key] = pool.map(cheap_of, [(name, None) for name in names])
            live = sum(c[2] is None for c in cheap[key])
            seconds = sum(c[1] for c in cheap[key]) / len(cheap[key])
            print(f"# cheap {' '.join(key):26s} {seconds:6.2f} s, passes {live}/{len(cheap[key])}", flush=True)
        full: dict[tuple[str, str], list] = {}
        for kind, clock in sorted({(k, c) for k, c, _ in groups}):
            live = [c[0] for (k, cl, _), rows in cheap.items() if (k, cl) == (kind, clock) for c in rows if c[2] is None]
            rng.shuffle(live)
            full[(kind, clock)] = pool.map(score_of, [(name, None) for name in live[:WAVE3_SCORE_SAMPLE]])
            print(f"# full {kind} {clock}: {[round(s[0]) for s in full[(kind, clock)]]} s", flush=True)
    print("seconds a program per kind x clock (cheap + passing share x full):")
    for (kind, clock), scored in full.items():
        rows = [c for (k, cl, _), got in cheap.items() if (k, cl) == (kind, clock) for c in got]
        share = sum(c[2] is None for c in rows) / len(rows)
        seconds = sum(c[1] for c in rows) / len(rows)
        mean = sum(s[0] for s in scored) / max(1, len(scored))
        memory = max((s[1] for s in scored), default=0)
        print(
            f"  ({kind!r}, {clock!r}): {seconds + share * mean:.1f},  # cheap {seconds:.2f} s, passes {share:.2f}, "
            f"full {mean:.0f} s (n={len(scored)}), peak {memory} MB",
            flush=True,
        )


def sample_of(tag: str, rng: random.Random) -> str:
    family = ei_clocks.family_named(tag)
    k = rng.randrange(ei_clocks.size(family))
    return ei_clocks.programs(family, range(k, k + 1))[0].name


def families_of_wave2() -> list[tuple[str, str, int, list[str]]]:
    """Kind, name, how many programs, a shuffled sample of names; per variation and kind."""
    rng = random.Random(SEED)
    ctx = sc.Context.of(rd.manuscript_sections(), lines=rd.manuscript_lines(), all_cuts=True, ei=True)
    lists = ei_wave.lists(ctx, ei_wave.VARIATIONS)
    walks = ei_wave.walks()
    kinds = {"walks": [w for w in walks if not w.drive], "driven": [w for w in walks if w.drive]}
    out = []
    for v in ei_wave.VARIATIONS:
        for kind in ("fixed", "cuts"):
            names = [p.name for p in lists[kind] if ei_wave.variation_of(p.name) == v]
            rng.shuffle(names)
            out.append((kind, f"{v} {kind}", len(names), names))
        bases = [b for b in lists["bases"] if ei_wave.variation_of(b) == v]
        for kind, chosen in kinds.items():
            names = [
                ei_wave.walk_of_base(rng.choice(chosen).name, rng.choice(bases)).name
                for _ in range(WAVE2_FILTER_SAMPLE)
            ]
            out.append((kind, f"{v} {kind}", len(bases) * len(chosen), names))
    return out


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


def init_worker(ei_variants: bool = False) -> None:
    lines = rd.manuscript_lines()
    _WORKER["whole"] = sc.Context.of(rd.manuscript_sections(), lines=lines, all_cuts=True, ei=ei_variants)
    _WORKER["thread"] = _WORKER["whole"].with_page(_WORKER["whole"].sections, "thread")


def context_of(cuts: str | None) -> sc.Context:
    return _WORKER["thread"] if cuts else _WORKER["whole"]


def cheap_of(job: tuple) -> tuple[str, float, str | None]:
    name, cuts = job
    ctx = context_of(cuts)
    program = ei.program_named(name)
    started = time.perf_counter()
    book = ctx.book(program)
    if not (book >= 0).any():
        return name, time.perf_counter() - started, "no setting"
    shape = sc.output_shape(sc.flat_reading(ctx, book, program, ctx.reader(program)))
    return name, time.perf_counter() - started, sc.why_dropped(shape)


def score_of(job: tuple) -> tuple[float, int]:
    name, cuts = job
    ctx = context_of(cuts)
    program = ei.program_named(name)
    started = time.perf_counter()
    sc.score_program(ctx, program)
    return time.perf_counter() - started, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
