"""
Does the sieve's F axis reach the manuscript's regime, and does a planted machine there pass the sieve's conditions?
FAKTA I140: the best programs write 0.11 to 0.18 of the manuscript's pieces, so 0.82 to 0.89 are foreign. F in the
sieve is the share of FOREIGN pieces (sieve_axes.walk: after every letter's piece a null with probability F); its
grid stopped at 0.5 until 25 Oct 2026 (the written share 0.14 taken for the foreign one), now sieve_grammar.F_GRID
runs to 0.89.

Question  (1) What share of a text's units is foreign at F, per null mode x unit C of the scribe? (2) A planted
          machine whose own 'manuscript' is written at F 0.85 (and at 0.3, the old regime): does it pass the kept
          conditions of the sieve (measure 3, scripts/sieve_pool_check_m3.json) when the sieve scans the old grid of F
          and when it scans the new one, and which conditions kill it?
Measure   (1) foreign units / all units in the wheel's units (before coarse), errors 0, q and marker none, the first
          SHARE_PAGES pages of hand 2, the core of plant 0; units per word beside it. The letters' units are counted
          at Device.write called from the walk itself (every other write is a null's); with coarse switched off the
          seamword nulls compare raw units with the seam's coarse symbols (a few more draws, the share unchanged).
          (2) as the sieve pool's check (sieve_pool.check_part): the plant's own text at the centre F is the
          'manuscript', the band of a condition the hull of its value +- tol read with the bench as e e and as e;
          DRAWS draws of a fresh key x the 9 languages (its own first, sieve_pool.draw_languages) x every F of the
          grid, the same seeds as the check; a draw passes a condition when SOME text of it has the value inside the
          band (the sieve scans languages and F); P(pass) per kept condition and jointly (every kept condition in
          ONE text); the F the joint passes come from; for a draw that fails jointly, what its best text misses.
          Beside it the plant's own text against the manuscript's band of its hand (information only: a random
          plant is not the manuscript) and its word length M22 (not a kept condition).
Null      none: (2) checks the sieve (would the true machine survive it), it measures nothing on the manuscript.
Check     (1) inside nulls give a share equal to F (the definition); (2) the centre F 0.3 passes on both grids (0.32 is
          on both).
Merged    the texts in the coarse alphabet (sieve_targets.coarse, the function the targets went through); local scribe
          errors (sieve_axes.ERRORS 4 %: a wrong piece or a copy error inside a piece, never a slipped state), the
          plants' own scribe axes (unit C, nulls, null state, q, marker).
Readback  not run: the reader's text is clean (walk clean=True, no nulls), F does not enter it.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_f_regime_check.py > sieve_f_regime_check_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import statistics
import dataclasses
import multiprocessing
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_data  # noqa: E402
import sieve_pool as sp  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402

OLD_GRID = (0.14, 0.23, 0.32, 0.41, 0.5)
NEW_GRID = sg.F_GRID
ALL_F = tuple(sorted(set(OLD_GRID) | set(NEW_GRID)))
CENTRES = (0.85, 0.3)
PLANTS = (0, 1, 2, 3)
SHARE_F = tuple(sorted(set(NEW_GRID) | {0.3, 0.85}))
SHARE_PAGES = 8
DRAWS = 4

PREDICTION = """PREDICTION (written before the numbers): (1) inside nulls: share = F, words grow as 1/(1-F); null words: share
  above F and capped by the line (a null word is as long as the word before it, the line keeps its words), the word
  length flat in F. (2) centre 0.85: on the old grid the plants with inside nulls fail the conditions that move with
  the share of nulls (their texts at F <= 0.5 have shorter words and fewer nulls), on the new grid they pass (0.82
  and 0.89 lie on both sides); the plants with null words fail less on the old grid (their share saturates).
  Centre 0.3 passes on both grids. The plants at 0.85 lie outside the manuscript's band in word length (inside)."""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    t0 = time.time()
    print(f"F axis of the sieve: old grid {OLD_GRID}, new grid {NEW_GRID} (sieve_grammar.F_GRID = sieve_axes.AXIS_F), plants' centre range {sg.F_RANGE}.")
    print(f"Kept conditions (measure 3): {' '.join(sp.kept_conditions(measure=3))}")
    print(PREDICTION)
    print_foreign_shares()
    run_checks(args.draws, args.workers)
    print(f"\n{time.time() - t0:.0f} s")


def print_foreign_shares() -> None:
    core = sp.plants()[0][0]
    print(f"\n== (1) foreign share of the units / units per word, by null mode x unit C ({SHARE_PAGES} pages of hand 2, core {core}, errors 0)")
    print(f"  {'unit':9} {'nulls':9} " + " ".join(f"{f:>10}" for f in SHARE_F))
    for unit in sx.UNITS_OF_C:
        for null in sx.NULLS:
            scribe = sx.Scribe(unit, null, "update", "none", "none", "state")
            cells = [foreign_share(core, scribe, f) for f in SHARE_F]
            print(f"  {unit:9} {null:9} " + " ".join(f"{share:5.2f}/{length:<4.1f}" for share, length in cells), flush=True)


def foreign_share(core: sx.Core, scribe: sx.Scribe, f: float) -> tuple[float, float]:
    """The share of foreign units and the units per word of one text (Python walk, wheel units, no errors)."""
    device = sp.device_of(core.program)
    write = device.write
    letter_units = 0

    def counting_write(*args, **kwargs):
        nonlocal letter_units
        piece = write(*args, **kwargs)
        if piece and sys._getframe(1).f_code.co_name == "walk":
            letter_units += len(piece)
        return piece

    device.write = counting_write
    coarse = st.coarse
    st.coarse = lambda units, *a, **k: tuple(units)
    units = words = 0
    try:
        plain = dataclasses.replace(scribe, q="none", marker="none", marker_mode="state")
        for kind, value in sx.walk(device, core, plain, sg.LANGUAGES[0], random.Random(5), sx.shape("2")[:SHARE_PAGES], f, 0.0, clean=False):
            if kind == "word":
                units += len(value)
                words += 1
    finally:
        st.coarse = coarse
        del device.write

    return 1 - letter_units / units, units / words


def run_checks(draws: int, workers: int) -> None:
    jobs = [(i, c, draws) for c in CENTRES for i in PLANTS]
    texts = len(jobs) * draws * len(sg.LANGUAGES) * len(ALL_F)
    print(f"\n== (2) planted machines {PLANTS} at the centre F {CENTRES}: {draws} draws x {len(sg.LANGUAGES)} languages x F {ALL_F} ({texts} texts, {workers} processes)")
    with multiprocessing.Pool(workers) as pool:
        results = pool.map(check_plant, jobs)
    for r in results:
        print_check(r)
    print_verdicts(results)


def check_plant(job: tuple[int, float, int]) -> dict:
    """One plant at one centre F: the texts of every draw x language x F of ALL_F, each the set of kept conditions inside."""
    i, centre_f, draws = job
    t0 = time.time()
    core, scribe, label = sp.plant_at(i)
    hand = sx.HANDS[i % 3]
    kept = sp.kept_conditions(measure=3)
    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    targets_e = sieve_data.load("sieve_targets")["variants"][st.BENCH_VARIANTS["plain"]]["targets"]
    own = sp.centre_of(i)[0]
    device = sp.device_of(core.program)
    centre = own_text_values(device, core, scribe, own, centre_f, hand, i, set(kept) | {"M22"})
    with sg.bench_reading("e"):
        centre_e = own_text_values(sx.Device(sg.wheel(), core.program), core, scribe, own, centre_f, hand, i, set(kept))
    nan = [c for c in kept if centre[c] != centre[c] or centre_e[c] != centre_e[c]]
    bands = {c: sp.hull(sg.band_around(centre, targets, conditions, c), sg.band_around(centre_e, targets_e, conditions, c)) for c in kept if c not in nan}

    inside: dict[tuple[int, int, float], frozenset[str]] = {}
    for d in range(1, draws + 1):
        for l, group in enumerate(sp.draw_languages(i, d)):
            for f in ALL_F:
                rng = random.Random(sp.SEED * 1_000_003 + i * 10007 + d * 101 + l)
                pages, _ = sx.generate(device, core, scribe, group, f, rng, hand)
                values = st.measures(pages, rng, set(bands))
                inside[d, l, f] = frozenset(c for c in bands if sg.inside(values[c], *bands[c]))

    manuscript = sx.bands()[hand]
    return {
        "i": i, "centre_f": centre_f, "core": str(core), "scribe": str(scribe), "label": label, "hand": hand, "own": own,
        "draws": draws, "bands": bands, "nan": nan, "inside": inside, "centre": centre,
        "share": foreign_share(core, scribe, centre_f),
        "outside_manuscript": [c for c in kept if c in manuscript and not sg.inside(centre[c], *manuscript[c])],
        "m22": (centre["M22"], manuscript.get("M22")), "seconds": time.time() - t0,
    }


def own_text_values(device: sx.Device, core: sx.Core, scribe: sx.Scribe, group: str, f: float, hand: str, i: int, want: set[str]) -> dict[str, float]:
    """The plant's own 'manuscript' at F f, seeded as sieve_pool.check_text draw 0."""
    rng = random.Random(sp.SEED * 7919 + i)
    pages, _ = sx.generate(device, core, scribe, group, f, rng, hand)
    return st.measures(pages, rng, want)


def print_check(r: dict) -> None:
    share, length = r["share"]
    print(f"\n  plant {r['i']} hand {r['hand']} centre F {r['centre_f']} ({r['own']}): {r['core']} || {r['scribe']}   ({r['label']})")
    print(f"    own text: foreign share of the units {share:.2f}, {length:.1f} units a word; M22 {r['m22'][0]:.2f}, manuscript's band {r['m22'][1]}; outside the manuscript's band in the kept: {' '.join(r['outside_manuscript']) or '-'}")
    if r["nan"]:
        print(f"    not computable on the own text (cut nothing): {' '.join(r['nan'])}")
    for name, grid in (("old", OLD_GRID), ("new", NEW_GRID)):
        s = summarize(r, grid)
        print(f"    {name} grid: joint {s['joint']:.0%} of {r['draws']} draws; joint passes at F {dict(sorted(s['passing_f'].items())) or '-'}")
        print("      P(pass) per condition: " + " ".join(f"{c} {p:.0%}" for c, p in s["per_condition"].items()))
        if s["missing"]:
            print("      the best text of a draw failing jointly misses: " + ", ".join(f"{c} {n}" for c, n in s["missing"].most_common()))
    print(f"    ({r['seconds']:.0f} s)")


def summarize(r: dict, grid: tuple[float, ...]) -> dict:
    """P(pass) per condition and jointly on the grid; the F of the jointly passing texts; what the failing draws miss."""
    inside, codes = r["inside"], set(r["bands"])
    langs = range(len(sg.LANGUAGES))
    draws = range(1, r["draws"] + 1)
    per_condition = {c: statistics.fmean(any(c in inside[d, l, f] for l in langs for f in grid) for d in draws) for c in r["bands"]}
    passing_f: Counter = Counter()
    missing: Counter = Counter()
    joint = 0
    for d in draws:
        texts = [inside[d, l, f] for l in langs for f in grid]
        passing_f.update(f for l in langs for f in grid if inside[d, l, f] >= codes)
        if any(t >= codes for t in texts):
            joint += 1
            continue

        best = max(texts, key=len)
        missing.update(codes - best)

    return {"per_condition": per_condition, "joint": joint / len(draws), "passing_f": passing_f, "missing": missing}


def print_verdicts(results: list[dict]) -> None:
    print("\n== summary: joint P(pass) per plant, old grid / new grid")
    for c in CENTRES:
        row = [r for r in results if r["centre_f"] == c]
        print(f"  centre F {c}: " + "  ".join(f"plant {r['i']} {summarize(r, OLD_GRID)['joint']:.0%} / {summarize(r, NEW_GRID)['joint']:.0%}" for r in row))


if __name__ == "__main__":
    main()
