"""
Reverse cross-check of the cracker 'baleni': do the variants that look best on the held-out blocks
show anything on the design blocks, which had no part in choosing them?

The eight best variants that use the sign of the line and the three best that do not, as the
exploration of heldout.py ranks them on the held-out blocks (column shuffle, same seed), are judged
on the blocks rary and qor against the three nulls. Eleven looks, so the smallest share is
multiplied by eleven.

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> > reverse_check_run.txt
"""

from __future__ import annotations

import numpy as np
import packing
import pipeline

SEARCH_DRAWS = 2000
DRAWS = (20000, 2000, 2000)
SEED = 6650


def main() -> None:
    rng = np.random.default_rng(SEED)
    held_out = packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()
    design = packing.transcript_blocks(packing.DESIGN)
    ranking, _ = pipeline.search(held_out, packing.REAL, SEARCH_DRAWS, rng)
    with_sign = [candidate for candidate in ranking if pipeline.uses_sign(candidate.variant)]
    without_sign = [candidate for candidate in ranking if not pipeline.uses_sign(candidate.variant)]
    chosen = pipeline.distinct_best(with_sign, 8) + pipeline.distinct_best(without_sign, 3)
    print(f"chosen on the held-out blocks, judged on the design blocks (23 column pairs); draws {DRAWS}")
    smallest = 1.0
    for candidate in chosen:
        verdict = pipeline.judged(candidate.variant, design, packing.REAL, DRAWS, rng)
        smallest = min(smallest, verdict.worst)
        signs = "not used" if verdict.signs is None else f"{verdict.signs:.4f}"
        wheel = "not used" if verdict.wheel is None else f"{verdict.wheel:.4f}"
        print(f"   {packing.name_of(candidate.variant):52s} held-out {candidate.real:3d} (mean {candidate.mean:6.2f}, share {candidate.share:.4f}) | design {verdict.real:2d} (mean {verdict.shuffled_mean:5.2f}) a {verdict.shuffled:.4f} b {signs} c {wheel}")

    print(f"smallest largest-null-share on the design blocks: {smallest:.4f}; times {len(chosen)} = {min(1.0, smallest * len(chosen)):.4f}")


if __name__ == "__main__":
    main()
