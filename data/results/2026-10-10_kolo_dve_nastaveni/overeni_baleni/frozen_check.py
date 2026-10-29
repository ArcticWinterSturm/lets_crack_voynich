"""
The eleven frozen variants of 'baleni' through the cracker's own scoring, with two nulls the
cracker did not run.

The text of the claim defines only two of the eleven; the other nine are taken from the
cracker's modules, imported read-only. For every frozen variant on the held-out blocks:
  the score as the cracker's packing.score gives it;
  null 'lines dealt': the lines (each with its sign and its order of groups) dealt anew among
      the blocks, so that pairs of lines come from different blocks;
  null 'ring 4 only': the items of ring 4 dealt anew (marks among mark places, words among
      word places) with the row left as it is; the cracker's null (c) deals the row as well.
Also the number of variants in the family and in the exploration with the longest common
subsequence.

Run from data/: PYTHONPATH=<baleni directory> uv run --project .. python <this file> [draws]
"""

from __future__ import annotations

import sys
import json
import time
import numpy as np
import packing
import pipeline
from pathlib import Path

FROZEN = Path(packing.__file__).parent / "frozen.json"
SEED = 91


def main() -> None:
    began = time.time()
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    rng = np.random.default_rng(SEED)
    held_out = packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()
    design = packing.transcript_blocks(packing.DESIGN)

    variants = packing.all_variants()
    with_sign = sum(pipeline.uses_sign(variant) for variant in variants)
    single = [variant for variant in variants if variant[0][0] not in ("FREE", "ISO") and isinstance(variant[1], str)]
    behaviours = distinct_on(design + held_out, variants)
    print(f"variants in the family: {len(variants)} ({with_sign} with the sign, {len(variants) - with_sign} without); in the LCS exploration: {len(single)}; sum {len(variants) + len(single)}")
    print(f"variants that differ in what they read on the twelve blocks of the leaf: {behaviours}\n")

    for entry in json.loads(FROZEN.read_text()):
        decoder, rule, merge, bench = entry["variant"]
        variant = (tuple(decoder), tuple(rule) if isinstance(rule, list) else rule, merge, bench)
        real = packing.score(variant, held_out, packing.REAL)
        lines = np.array([packing.score(variant, dealt_lines(held_out, rng), packing.REAL) for _ in range(draws)])
        print(f"{packing.name_of(variant)}: design {packing.score(variant, design, packing.REAL)}, held-out {real}")
        print(f"   lines dealt anew among the blocks: mean {lines.mean():.2f}, share {packing.share(real, lines):.4f}")

        if packing.family_of(variant[0]) == "ANY":
            continue

        rings = np.array([packing.score(variant, held_out, ring4_dealt(rng)) for _ in range(draws)])
        print(f"   ring 4 dealt anew, the row as drawn: mean {rings.mean():.2f}, min {rings.min()}, share {packing.share(real, rings):.4f}")

    print(f"\n{time.time() - began:.0f} s")


def distinct_on(blocks: list[packing.Block], variants: list[packing.Variant]) -> int:
    """
    The number of variants that give different plain values somewhere on the leaf as written.
    """
    seen = set()
    for variant in variants:
        decoder, rule, merge, bench = variant
        read = packing.reading(decoder, packing.REAL, merge, bench)
        if read.kind != "table":
            seen.add(("not a table", variant))
            continue

        shown = tuple(str(packing.read_out(variant, block, packing.REAL)) for block in blocks)
        seen.add(shown)

    return len(seen)


def dealt_lines(blocks: list[packing.Block], rng: np.random.Generator) -> list[packing.Block]:
    lines = [line for block in blocks for line in block.lines]
    order = iter(rng.permutation(len(lines)))

    return [packing.Block(block.name, tuple(lines[next(order)] for _ in block.lines)) for block in blocks]


def ring4_dealt(rng: np.random.Generator) -> packing.Wheel:
    ring4 = list(packing.REAL.ring4)
    for kind in ("mark", "word"):
        places = [at for at, known in enumerate(packing.RING4_KINDS) if known == kind]
        for at, source in zip(places, rng.permutation(places)):
            ring4[at] = packing.REAL.ring4[source]

    return packing.Wheel(packing.REAL.row, tuple(ring4))


if __name__ == "__main__":
    main()
