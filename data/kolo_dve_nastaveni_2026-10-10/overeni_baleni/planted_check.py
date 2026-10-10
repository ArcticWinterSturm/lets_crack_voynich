"""
Does the cracker's own pipeline find its design-best variant when that variant is planted?

The planted control of 'baleni' draws variants of the family at random; the frozen variant
'G4/2 | penult | bench 1' itself was never planted, and the planted leaves write signs the
text never writes (170, 171, 172, x, v) at the carrying place. Two batches, both written by
the cracker's pipeline.planted on the real wheel with 15 percent of errors:
  free:       as the cracker plants, any sign of the row may be written;
  realistic:  only glyphs that stand second to last in at least REAL_MINIMUM groups of the
              real leaf may be written.
Each plant goes through the cracker's whole pipeline (search on the design blocks, eleven
frozen, judged on the held-out blocks, times eleven at most 0.01) and, separately, through
the frozen variant alone.

The cracker's modules are imported read-only; nothing is written to their directory.

Run from data/: PYTHONPATH=<baleni directory> uv run --project .. python <this file> [plants]
"""

from __future__ import annotations

import sys
import time
import numpy as np
import packing
import pipeline
from collections import Counter

VARIANT = (("G4", 2), "penult", 0, 1)
ERROR = 0.15
REAL_MINIMUM = 3
SEARCH_DRAWS = 300
JUDGE_DRAWS = (2000, 2000, 1500)
SEED = 77


def main() -> None:
    began = time.time()
    plants = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    rng = np.random.default_rng(SEED)
    design = packing.transcript_blocks(packing.DESIGN)
    held_out = packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()

    written = Counter(packing.carried(group, "penult", frozenset()) for group in pipeline.POOL)
    member = packing.members("ROW", 1)
    realistic = frozenset(token for token, count in written.items() if count >= REAL_MINIMUM and token in member)
    print("second-to-last glyphs of the real groups:", dict(written.most_common()))
    print(f"row signs written there at least {REAL_MINIMUM} times:", sorted(realistic))
    print(f"real leaf: own agreeing columns design {packing.score(VARIANT, design, packing.REAL)}/{pipeline.settable_column_pairs(VARIANT, design, packing.REAL)}, "
          f"held-out {packing.score(VARIANT, held_out, packing.REAL)}/{pipeline.settable_column_pairs(VARIANT, held_out, packing.REAL)}\n")

    unrestricted = pipeline.can_carry
    for label, allowed in (("free", None), ("realistic", realistic)):
        pipeline.can_carry = unrestricted if allowed is None else only_tokens(allowed, unrestricted)
        found_by_pipeline = 0
        found_by_variant = 0
        for number in range(plants):
            plant_design, meant_design, all_design = pipeline.planted(VARIANT, design, packing.REAL, rng, ERROR)
            plant_held, meant_held, all_held = pipeline.planted(VARIANT, held_out, packing.REAL, rng, ERROR)
            own_design = (packing.score(VARIANT, plant_design, packing.REAL), pipeline.settable_column_pairs(VARIANT, plant_design, packing.REAL))
            own_held = (packing.score(VARIANT, plant_held, packing.REAL), pipeline.settable_column_pairs(VARIANT, plant_held, packing.REAL))
            hit, frozen, verdicts = pipeline.found(plant_design, plant_held, rng, SEARCH_DRAWS, JUDGE_DRAWS)
            alone = pipeline.judged(VARIANT, plant_held, packing.REAL, JUDGE_DRAWS, rng)
            place = next((at for at, candidate in enumerate(frozen) if candidate.variant == VARIANT), None)
            found_by_pipeline += hit
            found_by_variant += alone.worst * 11 <= pipeline.HIT_LEVEL
            print(f"{label} plant {number + 1}: groups written as meant {(meant_design + meant_held) / (all_design + all_held):.2f}; "
                  f"own agreeing columns design {own_design[0]}/{own_design[1]}, held-out {own_held[0]}/{own_held[1]} of 135")
            print(f"   sample: {' '.join(''.join(unit) for unit in plant_held[1].lines[0].units)} / {' '.join(''.join(unit) for unit in plant_held[1].lines[1].units)}")
            print(f"   pipeline found {hit}; planted variant frozen at place {place}; the variant alone on held-out: {alone.real}, "
                  f"shares a {alone.shuffled:.4f} b {alone.signs:.4f} c {alone.wheel:.4f}, largest times 11 = {min(1.0, alone.worst * 11):.4f}")
        print(f"{label}: pipeline found {found_by_pipeline} of {plants}; the frozen variant alone would pass in {found_by_variant} of {plants}\n")

    pipeline.can_carry = unrestricted
    print(f"{time.time() - began:.0f} s")


def only_tokens(allowed: frozenset[str], unrestricted):
    def can_carry(token: str, rule: str, member: frozenset[str], rng: np.random.Generator) -> bool:
        return token in allowed and unrestricted(token, rule, member, rng)

    return can_carry


if __name__ == "__main__":
    main()
