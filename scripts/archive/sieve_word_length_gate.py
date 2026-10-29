"""
Word length of the sieve's texts against the manuscript's (blocker 3 of the review of 25 Oct 2026): the cells
null inside x F >= 0.7 write words of 11 to 177 units (sieve_f_regime_check_run.txt, one core). Is M22 (mean word
length in coarse symbols) a fixed gate, or are those cells to be dropped?

Question  over real cores of the space (l2xd, floor-1 survivors, a uniform sample by the space's permutation), for
          every unit C x null mode x F of sieve_grammar.F_GRID: the text's M22, and whether it lies inside the
          manuscript's band of its hand (sieve_axes.bands, the run's band: canon reading, hull over both bench
          readings). And the analytic floor: with inside nulls every letter's piece draws F/(1-F) null pieces on
          average, so a word of n pieces of mean length L has about n L / (1-F) coarse symbols.
Measure   share of texts inside the band per cell (C x null x F); min M22 over the cores per cell; the core's static
          mean piece length (sieve_axes.static "length").
Null      none: a descriptive scan of what the generator writes.
Control   the manuscript's band itself (printed per hand).
Merges    as the run: coarse symbols (benches one symbol), the machine's words as sieve_axes.generate writes them.
What the agent chose: the sample size, one language per text drawn per core, hand by core number, scribe axes other
than unit C and null at their defaults (no q, no marker; they add at most one symbol a word).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_word_length_gate.py --cores 120 > sieve_word_length_gate_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import statistics
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_pool as sp  # noqa: E402

PREDICTION = """PREDICTION (written before the numbers): inside x F 0.82 and 0.89: no text in the band (n L / (1-F) >= 5.6 for
  pieces of >= 1 symbol, every hand's band ends under 4.0); inside x F 0.7: only unit letter with one-symbol pieces
  reaches the band, a few % of the texts; word and seamword nulls flat in F. Unit word: no text in the band at any F
  (a plain word of ~5 letters is >= 5 pieces); syllable almost none; group a minority; letter most. So the cells of
  blocker 3 are a corner of a wider fact: M22 cuts by unit C and piece length at every F, not only inside x high F."""


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--cores", type=int, default=120)
    p.add_argument("--seed", type=int, default=26)
    args = p.parse_args()
    t0 = time.time()
    bands = sx.bands()
    print(f"Word length M22 of the sieve's texts by unit C x null mode x F of {sg.F_GRID}, against the manuscript's band of the hand.")
    print("  band per hand (lo, hi): " + "; ".join(f"hand {h} {bands[h]['M22'][0]:.2f} to {bands[h]['M22'][1]:.2f}" for h in sx.HANDS))
    print(PREDICTION)
    space = sp.Space("l2xd")
    rng = random.Random(args.seed)
    inside_n: dict[tuple, list[int]] = defaultdict(lambda: [0, 0])
    values: dict[tuple, list[float]] = defaultdict(list)
    lengths = []
    position = 0
    cores = 0
    while cores < args.cores:
        index, core = space.core(position)
        position += 1
        if sp.floor1_of(core):
            continue
        device = sp.device_of(core.program)
        hand = sx.HANDS[cores % 3]
        lo, hi = bands[hand]["M22"]
        group = rng.choice(sg.LANGUAGES)
        lengths.append(sx.static(device, core)["length"])
        for unit in sg.UNITS_OF_C:
            for null in sx.NULLS:
                scribe = sx.Scribe(unit, null)
                key_seed = rng.randrange(2**31)
                for f in sg.F_GRID:
                    pages, _ = sx.generate(device, core, scribe, group, f, random.Random(key_seed), hand)
                    m22 = st.measures(pages, random.Random(0), {"M22"})["M22"]
                    cell = (unit, null, f)
                    inside_n[cell][0] += sg.inside(m22, lo, hi)
                    inside_n[cell][1] += 1
                    values[cell].append(m22)
        cores += 1
        if cores % 20 == 0:
            print(f"  ... {cores} cores ({position} visited), {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    print(f"\n  {cores} floor-1 survivors of l2xd ({position} cores visited); static mean piece length median {statistics.median(lengths):.2f}, min {min(lengths):.2f}, share <= 1.2: {sum(x <= 1.2 for x in lengths) / len(lengths):.0%}")
    print("\n  share of texts inside the band / min M22 over the cores / median M22, per cell:")
    print("  unit      nulls    " + "".join(f"{f:>22}" for f in sg.F_GRID))
    for unit in sg.UNITS_OF_C:
        for null in sx.NULLS:
            row = []
            for f in sg.F_GRID:
                k, n = inside_n[unit, null, f]
                v = values[unit, null, f]
                row.append(f"{100 * k / n:5.1f}% {min(v):6.2f} {statistics.median(v):6.2f}")
            print(f"  {unit:9} {null:9}" + "".join(f"{x:>22}" for x in row))
    print("\n  share inside the band by F, all units and nulls / inside nulls only / word and seamword nulls:")
    for f in sg.F_GRID:
        cells = [(u, n) for u in sg.UNITS_OF_C for n in sx.NULLS]
        tot = [inside_n[u, n, f] for u, n in cells]
        ins = [inside_n[u, n, f] for u, n in cells if n == "inside"]
        word = [inside_n[u, n, f] for u, n in cells if n != "inside"]
        share = lambda xs: sum(a for a, _ in xs) / sum(b for _, b in xs)  # noqa: E731
        print(f"    F {f:4}: {share(tot):6.1%} / {share(ins):6.1%} / {share(word):6.1%}")
    gate = sum(a for a, _ in inside_n.values()) / sum(b for _, b in inside_n.values())
    print(f"\n  texts inside the band overall: {gate:.1%}; the cells inside x F >= 0.7: "
          + ", ".join(f"F {f} {sum(inside_n[u, 'inside', f][0] for u in sg.UNITS_OF_C)} of {sum(inside_n[u, 'inside', f][1] for u in sg.UNITS_OF_C)}" for f in sg.F_GRID if f >= 0.7))
    print(f"\n{time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
