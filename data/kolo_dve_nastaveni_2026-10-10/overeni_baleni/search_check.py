"""
The cracker's search of all variants again with another seed: are the best-of-variants shares stable?

The claim says the best of 5874 variants on the design blocks stands no further from its
shuffle mean than the best variant of 35 percent of shuffled leaves, and 12 percent on the
held-out blocks (an exploration). The cracker's pipeline.search is run here unchanged, with a
seed of its own; nothing is written.

Run from data/: PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<baleni directory> uv run --project .. python <this file> [draws]
"""

from __future__ import annotations

import sys
import time
import numpy as np
import packing
import pipeline

SEED = 424242


def main() -> None:
    began = time.time()
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    rng = np.random.default_rng(SEED)
    design = packing.transcript_blocks(packing.DESIGN)
    held_out = packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()

    for label, blocks in (("design blocks", design), ("held-out blocks (exploration)", held_out)):
        ranking, best_of = pipeline.search(blocks, packing.REAL, draws, rng)
        print(f"{label}: {draws} column shuffles")
        for name, value in best_of.items():
            print(f"   best-of-variants share, {name}: {value:.4f}")
        for candidate in ranking[:3]:
            print(f"   {packing.name_of(candidate.variant):55s} {candidate.real:3d}  mean {candidate.mean:5.2f}  share {candidate.share:.4f}  distance {candidate.distance:5.2f}")

    print(f"{time.time() - began:.0f} s")


if __name__ == "__main__":
    main()
