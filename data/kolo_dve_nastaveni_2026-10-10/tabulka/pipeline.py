"""
Design on two blocks, freeze, test on the held-out blocks. Used for the real leaf and for planted leaves alike.
"""

from __future__ import annotations

import random
import engine
import tab_common as tc


def tables_for(variant: engine.Variant, tables: dict[str, engine.Tables]) -> engine.Tables:
    return tables[variant.how]


def design_stage(blocks: list[engine.Block], draws: int, rng: random.Random, show: int = 12, quiet: bool = False) -> tuple[engine.Variant, list[tuple]]:
    """
    Every variant on the design blocks. The frozen one stands furthest above its own column-dealt draws:
    (hits - mean of the draws) / deviation of the draws, among variants that read at least five columns in both lines.
    Rows: (distance, share, hits, both, columns, number, variant, mean).
    """
    tables = {how: engine.Tables(how) for how in ("N", "B")}
    pairs = engine.pairs_of(blocks)
    rows = []
    for at, variant in enumerate(engine.variants()):
        table = tables_for(variant, tables)
        hits, both, columns = engine.score(variant, table, pairs)
        if hits == 0 or both < 5:
            rows.append((-9.0, 1.0, hits, both, columns, at, variant, 0.0))
            continue
        null = engine.null_columns(variant, table, pairs, draws, rng)
        mean = sum(null) / len(null)
        deviation = (sum((value - mean) ** 2 for value in null) / len(null)) ** 0.5
        rows.append(((hits - mean) / max(deviation, 0.5), tc.share(null, hits), hits, both, columns, at, variant, mean))
    rows.sort(key=lambda row: (-row[0], row[5]))
    if not quiet:
        print(f"  {len(rows)} variants; with a hit and at least five columns read in both lines: {sum(row[0] > -9 for row in rows)}; columns that could be compared: up to {max(row[4] for row in rows)}")
        for distance, share, hits, both, columns, at, variant, mean in rows[:show]:
            print(f"    distance {distance:5.2f}  share {share:.3f}  hits {hits:2} of {both:2} read in both lines ({columns} columns), dealt mean {mean:.2f}   {variant.name()}")
    return rows[0][6], rows


def heldout_stage(variant: engine.Variant, groups: dict[str, list[engine.Block]], draws: int, rng: random.Random, quiet: bool = False) -> dict[str, dict]:
    """
    The frozen variant on each group of blocks, with the three nulls.
    """
    tables = {how: engine.Tables(how) for how in ("N", "B")}
    table = tables_for(variant, tables)
    out = {}
    for label, blocks in groups.items():
        pairs = engine.pairs_of(blocks)
        hits, both, columns = engine.score(variant, table, pairs)
        null_a = engine.null_columns(variant, table, pairs, draws, rng)
        null_b = engine.null_signs(variant, table, blocks, draws, rng)
        null_c = engine.null_rings(variant, pairs, draws, rng)
        out[label] = {
            "hits": hits,
            "both": both,
            "columns": columns,
            "share_columns_dealt": tc.share(null_a, hits),
            "share_signs_dealt": tc.share(null_b, hits),
            "share_ring_dealt": tc.share(null_c, hits),
            "mean_columns_dealt": sum(null_a) / draws,
            "mean_signs_dealt": sum(null_b) / draws,
            "mean_ring_dealt": sum(null_c) / draws,
        }
        if not quiet:
            row = out[label]
            print(f"  {label}: hits {hits} of {both} read in both lines ({columns} columns compared)")
            print(f"      (a) columns of the second line dealt anew: mean {row['mean_columns_dealt']:.2f}, share at least as high {row['share_columns_dealt']:.3f}")
            print(f"      (b) signs dealt anew among the lines:      mean {row['mean_signs_dealt']:.2f}, share at least as high {row['share_signs_dealt']:.3f}")
            print(f"      (c) ring items dealt anew:                 mean {row['mean_ring_dealt']:.2f}, share at least as high {row['share_ring_dealt']:.3f}")
    return out


def worst(row: dict) -> float:
    return max(row["share_columns_dealt"], row["share_signs_dealt"], row["share_ring_dealt"])


def split(blocks_transcript: list[engine.Block], blocks_project: list[engine.Block]) -> tuple[list[engine.Block], dict[str, list[engine.Block]]]:
    design = [block for block in blocks_transcript if block.word in engine.DESIGN]
    held_t = [block for block in blocks_transcript if block.word in engine.HELD_TRANSCRIPT]
    return design, {"held-out transcript (sals dary ykeol saly)": held_t, "held-out project (blocks after the transcript)": blocks_project, "held-out, both together": held_t + blocks_project}
