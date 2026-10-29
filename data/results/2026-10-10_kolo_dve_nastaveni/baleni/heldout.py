"""
Held-out phase of the cracker 'baleni': do the variants frozen on rary and qor make the lines of the
other blocks of f66r carry the same string?

Held-out blocks: sals, dary, ykeol, saly as RemoteFox's transcript aligns them (a column with several
words is one group), and the blocks of the project's reading that are not in the transcript (salf,
qotesy, ykaly, saiin, qokal, qolsa), aligned by word number. Line f66r.63 belongs to no pair: the
transcript ends before it and gives its block the lines f66r.61 and f66r.62.

Measure: columns in which two lines of a block give the same plain value (with two rules a column
counts twice; for ISO the unit is a pair of columns that repeat a sign in both lines). Nulls: (a) the groups of
every line but the first shuffled among the columns, (b) the signs dealt anew among the lines, (c) the
items of the wheel dealt anew. Shares count the real leaf among the draws. The frozen variants are
eleven, so the smallest share is multiplied by eleven.

First run (heldout_run_first.txt, frozen_first.json): ten frozen variants, five with the sign and five
without. The planted control then showed that a cipher which keeps the carried sign and changes only
the packing lost its places to free-shift variants; the classes got places of their own, which
brought one more variant (the third of the class 'no wheel') to the held-out blocks.

After that, as an exploration that is not a test: every variant of the family on the held-out blocks
with the best-of-variants share.

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> > heldout_run.txt
"""

from __future__ import annotations

import json
import time
import numpy as np
import packing
import pipeline
from pathlib import Path

HERE = Path(__file__).parent
DRAWS = (20000, 20000, 5000)
PART_DRAWS = (5000, 5000, 2000)
SEARCH_DRAWS = 2000
SEED = 6650


def main() -> None:
    began = time.time()
    rng = np.random.default_rng(SEED)
    transcript = packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT)
    project = packing.project_only_blocks()
    held_out = transcript + project
    frozen = [as_variant(entry["variant"]) for entry in json.loads((HERE / "frozen.json").read_text())]
    print(f"held-out blocks: {[(block.name, [line.sign for line in block.lines], [len(line.units) for line in block.lines]) for block in held_out]}")
    print(f"column pairs: transcript blocks {column_pairs(transcript)}, project-only blocks {column_pairs(project)}, together {column_pairs(held_out)}; by block: " + ", ".join(f"{block.name} {column_pairs([block])}" for block in held_out))
    print(f"draws for nulls (a, b, c): together {DRAWS}, parts {PART_DRAWS}\n")

    worst = []
    for variant in frozen:
        verdict = pipeline.judged(variant, held_out, packing.REAL, DRAWS, rng)
        worst.append(verdict.worst)
        print(f"FROZEN {packing.name_of(variant)}")
        print(f"   together          {described(verdict)}")
        print(f"   transcript blocks {described(pipeline.judged(variant, transcript, packing.REAL, PART_DRAWS, rng))}")
        print(f"   project-only      {described(pipeline.judged(variant, project, packing.REAL, PART_DRAWS, rng))}")
        print("   by block: " + ", ".join(f"{block.name} {packing.score(variant, [block], packing.REAL)}" for block in held_out))

    print(f"\nprimary frozen variant (best on design): {packing.name_of(frozen[0])}: largest null share on the held-out blocks {worst[0]:.4f}")
    print(f"smallest largest-null-share among the {len(frozen)} frozen: {min(worst):.4f} ({packing.name_of(frozen[int(np.argmin(worst))])}); times {len(frozen)} = {min(1.0, min(worst) * len(frozen)):.4f}")

    print(f"\nEXPLORATION, not a test: all {len(packing.all_variants())} variants on the held-out blocks, {SEARCH_DRAWS} column shuffles")
    explore(held_out, rng)
    print("\nEXPLORATION, not a test: all variants on the transcript held-out blocks only")
    explore(transcript, rng)
    print(f"\n{time.time() - began:.0f} s")


def as_variant(entry: list) -> packing.Variant:
    decoder, rule, merge, bench = entry
    return (tuple(decoder), tuple(rule) if isinstance(rule, list) else rule, merge, bench)


def column_pairs(blocks: list[packing.Block]) -> int:
    return sum(min(len(one.units), len(two.units)) for block in blocks for at, one in enumerate(block.lines) for two in block.lines[at + 1 :])


def described(verdict: pipeline.Verdict) -> str:
    signs = "not used" if verdict.signs is None else f"{verdict.signs:.4f} (mean {verdict.signs_mean:.2f})"
    wheel = "not used" if verdict.wheel is None else f"{verdict.wheel:.4f} (mean {verdict.wheel_mean:.2f})"
    return f"agreeing columns {verdict.real:3d} | (a) shuffle {verdict.shuffled:.4f} (mean {verdict.shuffled_mean:.2f}) | (b) signs {signs} | (c) wheel {wheel}"


def explore(blocks: list[packing.Block], rng: np.random.Generator) -> None:
    ranking, best_of = pipeline.search(blocks, packing.REAL, SEARCH_DRAWS, rng)
    for name, value in best_of.items():
        print(f"   best-of-variants share, {name}: {value:.4f}")

    for label, chosen in (("with the sign", True), ("without the sign", False)):
        print(f"   best 8 {label}:")
        for candidate in pipeline.distinct_best([candidate for candidate in ranking if pipeline.uses_sign(candidate.variant) == chosen], 8):
            print(f"      {packing.name_of(candidate.variant):62s} {candidate.real:3d}  mean {candidate.mean:5.2f}  share {candidate.share:.4f}  distance {candidate.distance:5.2f}")


if __name__ == "__main__":
    main()
