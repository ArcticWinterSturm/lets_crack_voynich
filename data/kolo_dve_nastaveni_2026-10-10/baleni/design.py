"""
Design phase of the cracker 'baleni': which packing variant makes the lines of the blocks rary and
qor of RemoteFox's transcript carry the same string?

Every variant of packing.all_variants() is scored on the two design blocks (number of columns in
which two lines of a block give the same plain value) against the column shuffle (null a). The best
five variants that use the sign of the line, the best three with a free constant shift and the best
three that use neither the sign nor the wheel are frozen and written to frozen.json; nothing else of
the leaf is read here.

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> > design_run.txt
"""

from __future__ import annotations

import json
import time
import numpy as np
import packing
import pipeline
from pathlib import Path

HERE = Path(__file__).parent
DRAWS = 5000
SEED = 5750


def main() -> None:
    began = time.time()
    rng = np.random.default_rng(SEED)
    design = packing.transcript_blocks(packing.DESIGN)
    variants = packing.all_variants()
    with_sign = sum(pipeline.uses_sign(variant) for variant in variants)
    print(f"variants tried: {len(variants)} ({with_sign} use the sign of the line, {len(variants) - with_sign} do not); decoders {len(packing.DECODERS)}")
    print(f"design blocks: {[(block.name, [line.sign for line in block.lines], [len(line.units) for line in block.lines]) for block in design]}")
    print(f"column pairs in the design blocks: {column_pairs(design)}; shuffles: {DRAWS}\n")

    ranking, best_of = pipeline.search(design, packing.REAL, DRAWS, rng)
    for name, value in best_of.items():
        print(f"best-of-variants share, {name}: {value:.4f}")

    print("\nbest 25 of all variants (agreeing columns, shuffle mean, share of shuffles at least as high, distance in sd)")
    show(ranking[:25])
    print("\nbest 15 that use the sign of the line")
    show([candidate for candidate in ranking if pipeline.uses_sign(candidate.variant)][:15])

    frozen = pipeline.frozen_of(ranking)
    print(f"\nFROZEN ({len(frozen)}): {pipeline.FROZEN}, distinct in behaviour on the design blocks")
    show(frozen)
    (HERE / "frozen.json").write_text(json.dumps([{"variant": candidate.variant, "design_score": candidate.real, "design_mean": candidate.mean, "design_share": candidate.share, "design_distance": candidate.distance} for candidate in frozen], indent=1))

    for candidate in frozen:
        print(f"\n--- {packing.name_of(candidate.variant)}")
        for block in design:
            show_block(candidate.variant, block)

    print(f"\n{time.time() - began:.0f} s")


def column_pairs(blocks: list[packing.Block]) -> int:
    return sum(min(len(one.units), len(two.units)) for block in blocks for at, one in enumerate(block.lines) for two in block.lines[at + 1 :])


def show(candidates: list[pipeline.Candidate]) -> None:
    for candidate in candidates:
        print(f"   {packing.name_of(candidate.variant):62s} {candidate.real:3d}  mean {candidate.mean:5.2f}  share {candidate.share:.4f}  distance {candidate.distance:5.2f}")


def show_block(variant: packing.Variant, block: packing.Block) -> None:
    """
    The block column by column: group, carried sign, plain value.
    """
    for lines in packing.read_out(variant, block, packing.REAL):
        for line, columns in zip(block.lines, lines):
            cells = [f"{''.join(unit)}:{sign}>{plain}" for unit, (sign, plain) in zip(line.units, columns)]
            print(f"   {block.name:6s} {line.sign:4s} " + "  ".join(cells))


if __name__ == "__main__":
    main()
