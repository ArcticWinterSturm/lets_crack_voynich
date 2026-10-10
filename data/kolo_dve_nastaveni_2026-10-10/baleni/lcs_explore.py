"""
Exploration, not a test: do two lines of a block carry the same string when a group may be added or
dropped?

The main pipeline compares the lines of a block column by column. In the blocks outside RemoteFox's
transcript the columns are only word numbers and the lines differ in length, so one added word would
hide a shared string. Here the measure is the length of the longest common subsequence of the plain
strings of two lines, summed over all pairs of lines of all twelve blocks (design and held-out
together, so nothing here is a held-out result).

Variants: every decoder with a table (all but FREE and ISO) with every single rule, merge and bench.
Null: (a) the groups of every line but the first shuffled among its places; the best-of-variants
share is given for the variants that use the sign and for ZERO.

Control: PLANTS leaves written by workable variants of the family as in planted.py, then one group
dropped from every line but the first of each block, searched the same way.

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> > lcs_explore_run.txt
"""

from __future__ import annotations

import time
import numpy as np
import packing
import pipeline
from packing import ID

DRAWS = 400
PLANT_DRAWS = 200
PLANTS = 6
ERROR = 0.15
SEED = 6651


def main() -> None:
    began = time.time()
    rng = np.random.default_rng(SEED)
    blocks = packing.transcript_blocks(packing.DESIGN) + packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()
    variants = single_table_variants()
    print(f"variants: {len(variants)}; blocks: {len(blocks)}; column shuffles: {DRAWS}")
    report(blocks, variants, DRAWS, rng)

    print(f"\nCONTROL: planted leaves with one group dropped from every line but the first; {PLANT_DRAWS} shuffles")
    with_sign = [variant for variant in variants if pipeline.uses_sign(variant) and "gallows" != variant[1]]
    planted = 0
    while planted < PLANTS:
        variant = with_sign[rng.integers(len(with_sign))]
        leaf, _, _ = pipeline.planted(variant, blocks, packing.REAL, rng, ERROR)
        reach = pipeline.settable_column_pairs(variant, leaf, packing.REAL)
        if reach == 0 or packing.score(variant, leaf, packing.REAL) < 0.5 * reach:
            continue

        planted += 1
        dropped = [packing.Block(block.name, tuple(line if at == 0 else without_one(line, rng) for at, line in enumerate(block.lines))) for block in leaf]
        print(f"   PLANT {packing.name_of(variant)}: column by column {packing.score(variant, leaf, packing.REAL)} before the drop, {packing.score(variant, dropped, packing.REAL)} after")
        report(dropped, variants, PLANT_DRAWS, rng, variant)

    print(f"\n{time.time() - began:.0f} s")


def single_table_variants() -> list[packing.Variant]:
    return [variant for variant in packing.all_variants() if variant[0][0] not in ("FREE", "ISO") and isinstance(variant[1], str)]


def report(blocks: list[packing.Block], variants: list[packing.Variant], draws: int, rng: np.random.Generator, planted: packing.Variant | None = None) -> None:
    totals = common_totals(blocks, variants, draws, rng)
    furthest = {True: np.full(1 + draws, -np.inf), False: np.full(1 + draws, -np.inf)}
    rows = []
    for variant in variants:
        drawn = totals[variant].astype(np.float64)
        spread = drawn[1:].std()
        distance = (drawn - drawn[1:].mean()) / spread if spread > 0 else np.zeros(1 + draws)
        furthest[pipeline.uses_sign(variant)] = np.maximum(furthest[pipeline.uses_sign(variant)], distance)
        rows.append((packing.share(drawn[0], drawn[1:]), -distance[0], variant, int(drawn[0]), drawn[1:].mean()))

    rows.sort(key=lambda row: row[:2])
    print(f"      best-of-variants share: with the sign {packing.share(furthest[True][0], furthest[True][1:]):.4f}, ZERO {packing.share(furthest[False][0], furthest[False][1:]):.4f}")
    for share, distance, variant, real, mean in rows[: 3 if planted else 8]:
        print(f"      {packing.name_of(variant):58s} common {real:3d}  shuffle mean {mean:6.2f}  share {share:.4f}  distance {-distance:5.2f}")

    if planted:
        place = next(at for at, row in enumerate(rows) if row[2] == planted)
        print(f"      the planted variant stands at place {place + 1} of {len(rows)} with share {rows[place][0]:.4f}")


def common_totals(blocks: list[packing.Block], variants: list[packing.Variant], draws: int, rng: np.random.Generator) -> dict[packing.Variant, np.ndarray]:
    """
    For every variant the summed lengths of the longest common subsequences: entry 0 the leaf as
    written, the rest with shuffled lines.
    """
    order = packing.arrangements(blocks, draws, rng)
    layers: dict[tuple, dict] = {}
    readings: dict[tuple, packing.Reading] = {}
    totals = {}
    for variant in variants:
        decoder, rule, merge, bench = variant
        family = packing.family_of(decoder)
        key = packing.layer_key(rule, family, bench)
        if key not in layers:
            layers[key] = packing.arranged(blocks, rule, family, bench, order)

        if (decoder, merge, bench) not in readings:
            readings[(decoder, merge, bench)] = packing.reading(decoder, packing.REAL, merge, bench)

        read = readings[(decoder, merge, bench)]
        total = np.zeros(1 + draws, dtype=np.int32)
        for at, block in enumerate(blocks):
            setting = packing.settings(read, [ID[packing.sign_token(line.sign)] for line in block.lines])
            plain = [read.table[setting[number]][layers[key][(at, number)]] for number in range(len(block.lines))]
            for one in range(len(block.lines)):
                for two in range(one + 1, len(block.lines)):
                    total += common_lengths(plain[one], plain[two])

        totals[variant] = total

    return totals


def common_lengths(one: np.ndarray, two: np.ndarray) -> np.ndarray:
    """
    Longest common subsequence for every arrangement at once; a place without a plain value (-1)
    matches nothing. A row of the table is the running maximum of what the row above allows.
    """
    above = np.zeros((one.shape[0], two.shape[1] + 1), dtype=np.int16)
    for at in range(one.shape[1]):
        match = (one[:, at : at + 1] == two) & (one[:, at : at + 1] >= 0)
        here = np.zeros_like(above)
        here[:, 1:] = np.maximum.accumulate(np.maximum(above[:, 1:], np.where(match, above[:, :-1] + 1, 0)), axis=1)
        above = here

    return above[:, -1]


def without_one(line: packing.Line, rng: np.random.Generator) -> packing.Line:
    drop = int(rng.integers(len(line.units)))
    return packing.Line(line.sign, tuple(unit for at, unit in enumerate(line.units) if at != drop))


if __name__ == "__main__":
    main()
