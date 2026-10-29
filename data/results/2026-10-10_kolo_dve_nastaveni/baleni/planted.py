"""
Planted control of the cracker 'baleni': does the search find a packing cipher when one is there?

A synthetic leaf is written on the real wheel by one variant of the family: the blocks, signs and
line lengths of f66r (design blocks rary and qor, held-out blocks as in heldout.py), every block gets
a plain string with unequal frequencies of its values, every line with a setting carries it, the
packing is real groups of the leaf rewritten at the carrying place; 15 percent of the groups are written at
random, and so are lines whose sign gives no setting. Then the same pipeline as on the real leaf runs:
search on the design blocks, eleven variants frozen, judged on the held-out blocks against the nulls,
the smallest share times eleven must be at most 0.01.

Variants are drawn at random from the family: WITH_SIGN that use the sign of the line and
WITHOUT_SIGN that do not (ISO is not planted). A plant is workable when the planted variant itself
agrees in at least WORKABLE of the columns of two lines that both have a setting, in the design blocks
and in the held-out blocks. A plant that is not workable is a variant that cannot carry one string
through the settings of this leaf (too few signs to carry, no value common to two settings).

First run with the earlier pipeline (ten frozen, five + five): planted_run_first.txt.

A stress batch outside the asked band: error share and skew of the plain string as arguments
(planted_run_4_stress.txt: 20 percent of errors, skew 2, the commonest plain value about 60 percent).

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> <seed> [error] [skew] > planted_run_<seed>.txt
"""

from __future__ import annotations

import sys
import time
import numpy as np
import packing
import pipeline

WITH_SIGN = 15
WITHOUT_SIGN = 5
WORKABLE = 0.5
SEARCH_DRAWS = 300
JUDGE_DRAWS = (2000, 2000, 1500)


def main() -> None:
    began = time.time()
    seed = int(sys.argv[1])
    error = float(sys.argv[2]) if len(sys.argv) > 2 else 0.15
    pipeline.SKEW = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    rng = np.random.default_rng(seed)
    design = packing.transcript_blocks(packing.DESIGN)
    held_out = packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()
    variants = packing.all_variants()
    with_sign = [variant for variant in variants if pipeline.uses_sign(variant)]
    without_sign = [variant for variant in variants if not pipeline.uses_sign(variant) and variant[0][0] != "ISO"]
    drawn = [with_sign[at] for at in rng.choice(len(with_sign), WITH_SIGN, replace=False)] + [without_sign[at] for at in rng.choice(len(without_sign), WITHOUT_SIGN, replace=False)]
    print(f"seed {seed}; plants {len(drawn)}; error share {error}; skew {pipeline.SKEW}; search draws {SEARCH_DRAWS}; judge draws {JUDGE_DRAWS}\n")

    tally = {"workable": [0, 0], "not workable": [0, 0]}
    for variant in drawn:
        plant_design, meant_design, all_design = pipeline.planted(variant, design, packing.REAL, rng, error)
        plant_held, meant_held, all_held = pipeline.planted(variant, held_out, packing.REAL, rng, error)
        own = [(packing.score(variant, leaf, packing.REAL), pipeline.settable_column_pairs(variant, leaf, packing.REAL)) for leaf in (plant_design, plant_held)]
        kind = "workable" if all(reach > 0 and agreeing >= WORKABLE * reach for agreeing, reach in own) else "not workable"
        hit, frozen, verdicts = pipeline.found(plant_design, plant_held, rng, SEARCH_DRAWS, JUDGE_DRAWS)
        tally[kind][0] += hit
        tally[kind][1] += 1
        place = next((at for at, candidate in enumerate(frozen) if candidate.variant == variant), None)
        print(f"PLANT {packing.name_of(variant)}")
        print(f"   {kind}; own agreeing columns of those with two settings: design {own[0][0]}/{own[0][1]}, held-out {own[1][0]}/{own[1][1]}; groups written as meant {(meant_design + meant_held) / (all_design + all_held):.2f}")
        print(f"   sample: {' '.join(''.join(unit) for unit in plant_design[0].lines[0].units)} / {' '.join(''.join(unit) for unit in plant_design[0].lines[1].units)}")
        print(f"   found {hit}; the planted variant itself frozen at place {place}; judged {len(verdicts)} of {len(frozen)}")
        shown = len(verdicts) - 1 if hit else 0
        print(f"   {'passing' if hit else 'first'} frozen variant: {packing.name_of(frozen[shown].variant)}: held-out {verdicts[shown].real}, shares a {verdicts[shown].shuffled:.4f} b {show(verdicts[shown].signs)} c {show(verdicts[shown].wheel)}")

    print()
    for kind, (hits, plants) in tally.items():
        print(f"{kind} plants found: {hits} of {plants}")

    print(f"{time.time() - began:.0f} s")


def show(value: float | None) -> str:
    return "not used" if value is None else f"{value:.4f}"


if __name__ == "__main__":
    main()
