"""
What the report needs beside the two stages: the frozen procedure walked through the columns of a
block, its agreeing units counted plainly, the variants that earlier freezing rules had chosen on
the same design blocks run on the held-out blocks (so that every procedure that was ever frozen is
on the table), and the counts behind the observations.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import numpy
import core
import stages
from core import Variant

EARLIER = (
    ("first grid of 2160 variants, plain count of agreeing units, highest excess", Variant("thru-A-S2", "first17", "glyph", "nearest", "nearest", "all", "step+")),
    ("final grid, bits, highest excess (before the wheel was asked too)", Variant("thru-B-S1", "angle", "glyph", "both", "nearest", "all", "step+")),
)


def main() -> None:
    wheel = core.Wheel(core.PACK["row"], core.PACK["ring4"])
    engine = core.Engine(wheel)
    blocks = core.leaf()
    chosen = Variant(**json.loads((core.HERE / "real_frozen.json").read_text())["variant"])
    print(f"frozen procedure: {chosen.label()}\n")
    walk(engine, chosen, next(block for block in blocks if block.name == "rary"), 0)
    counts(engine, chosen, blocks)
    earlier(engine, blocks)
    observations(wheel, blocks)


def walk(engine: core.Engine, chosen: Variant, block: core.Block, at: int) -> None:
    """
    The frozen 'thru' procedure on one pair of lines, column by column.
    """
    geometry = engine.geometry(chosen.geometry, chosen.tokens)
    upper = block.lines[at]
    lower = block.lines[at + 1]
    direction = chosen.reading[5]
    order = chosen.reading[7:]
    setting, row_cell, ring_cell = engine.settings(geometry, order, chosen.setting, upper.sign, lower.sign)[0]
    print(f"block {block.name}: upper line sign {upper.sign}, lower line sign {lower.sign}")
    print(f"setting: row cell {row_cell} (sign {engine.wheel.row_names[row_cell]}, quarter {row_cell // core.PLACES + 1}, place {row_cell % core.PLACES + 1} of 17) over ring4 cell {ring_cell + 1} of {geometry.count} (sign {geometry.ring[ring_cell].name}); in row cells the turn is {setting:.3f}")
    for own, partner in ((upper.sign, lower.sign), (lower.sign, upper.sign)):
        for name, rule in (("S1", "first"), ("S2", "first"), ("S1", "both"), ("S2", "both")):
            found = engine.settings(geometry, name, rule, own, partner)
            if found:
                turn, above, below = found[0]
                print(f"   for comparison, line {own}: {name}/{rule}: row cell {above} ({engine.wheel.row_names[above]}, quarter {above // core.PLACES + 1}) over ring4 cell {below + 1} ({geometry.ring[below].name}), turn {turn:.3f}")

    for column in range(min(len(upper.cells), len(lower.cells))):
        through = engine.word_settings(geometry, chosen, order, upper.sign, lower.sign, None, column)
        turn = through[0][0]
        print(f"\ncolumn {column + 1}: upper {' '.join(upper.cells[column])}   lower {' '.join(lower.cells[column])}   (turn {turn:.3f} row cells)")
        read = []
        for role, _, token in core.units_of(upper.cells[column], chosen.tokens, chosen.unit, engine.wheel.word_cells):
            stands = geometry.named.get(token, [])
            if not stands:
                print(f"   {token:>6}: does not stand on ring4, skipped")
                continue

            cell = stands[0]
            over = geometry.over(cell, turn)
            sign = engine.wheel.row_names[over]
            read.append(sign)
            print(f"   {token:>6}: ring4 cell {cell + 1:2d} -> row cell {over:2d} (quarter {over // core.PLACES + 1}, place {over % core.PLACES + 1:2d}) = {sign}")

        written = [token for _, _, token in core.units_of(lower.cells[column], chosen.tokens, chosen.unit, engine.wheel.word_cells)]
        above = engine.decoded_cell(geometry, chosen, direction, order, upper.sign, lower.sign, upper.cells[column], None, column)
        below = [(role, engine.written_value(direction, token)) for role, _, token in core.units_of(lower.cells[column], chosen.tokens, chosen.unit, engine.wheel.word_cells)]
        print(f"   read through the wheel: {' '.join(read) or '-'}   |   lower word as written: {' '.join(written)}   |   in the same order in both: {core.agreeing_units(chosen.unit, above, below)} sign(s)")


def counts(engine: core.Engine, chosen: Variant, blocks: list[core.Block]) -> None:
    """
    Plain counts behind the bits: how many units of the upper lines the procedure can read at all,
    and how many of them the lower line has in the same order in the same column.
    """
    print("\n\nplain counts of the frozen procedure, pair by pair:")
    rng = numpy.random.default_rng(7)
    for group, names in (("design", core.DESIGN), ("held out", core.HELD_OUT)):
        total_read = total_agree = 0
        shuffled = numpy.zeros(2000)
        for block, at in core.pairs_of(blocks, names):
            readers = engine.readers(chosen, block, at)
            if readers is None:
                print(f"  {group:>8} {block.name:>7} {block.lines[at].sign:>4}/{block.lines[at + 1].sign:<4} no setting on this wheel")
                continue

            upper_of, lower_of, _ = readers
            upper = block.lines[at]
            lower = block.lines[at + 1]
            columns = min(len(upper.cells), len(lower.cells))
            table = numpy.array([[core.agreeing_units(chosen.unit, upper_of(column, None), lower_of(cell, None)) for cell in range(len(lower.cells))] for column in range(columns)])
            readable = sum(1 for column in range(columns) for _, values in upper_of(column, None) if values)
            agree = int(sum(table[column, column] for column in range(columns)))
            orders = core.permutations(len(lower.cells), 2000, rng)
            dealt = sum(table[column, orders[:, column]] for column in range(columns))
            shuffled += dealt
            total_read += readable
            total_agree += agree
            print(f"  {group:>8} {block.name:>7} {upper.sign:>4}/{lower.sign:<4} columns {columns}, units read {readable:3d}, agreeing {agree:2d} (lower cells dealt anew: {dealt.mean():.2f})")

        print(f"  {group:>8} total: units read {total_read}, agreeing {total_agree}, lower cells dealt anew {shuffled.mean():.2f} +- {shuffled.std():.2f}, share of deals with at least as many {float((shuffled >= total_agree).mean()):.4f}")


def earlier(engine: core.Engine, blocks: list[core.Block]) -> None:
    """
    The variants that earlier freezing rules chose on the same two design blocks, on the held-out blocks.
    """
    print("\n\nvariants frozen by earlier rules, run on the held-out blocks:")
    pairs = core.pairs_of(blocks, core.HELD_OUT)
    for title, variant in EARLIER:
        orders = core.orders_for(pairs, stages.DRAWS, numpy.random.default_rng(6601))
        real, null = core.evaluate(engine, [variant], pairs, orders)
        print(f"\n{title}: {variant.label()}")
        print(f"  bits {real[0]:.1f}, lower cells dealt anew {null[:, 0].mean():.1f} +- {null[:, 0].std():.1f}, excess {core.excess(real[0], null[:, 0]):.2f}, null (a) share {float((null[:, 0] >= real[0] - 1e-9).mean()):.4f}")
        stages.signs_dealt_anew(engine, variant, blocks)
        stages.wheel_dealt_anew(variant, pairs)


def observations(wheel: core.Wheel, blocks: list[core.Block]) -> None:
    print("\n\ncounts behind the observations")
    project = core.leaf("project")
    signs = [line.sign for block in project for line in block.lines]
    ring = {cell.name for cell in wheel.rings["item"]}
    on_row = [sign for sign in signs if sign in wheel.place_of]
    on_ring = [sign for sign in signs if sign in ring]
    on_both = [sign for sign in signs if sign in wheel.place_of and sign in ring]
    print(f"signs before the lines (project reading, p counted as f, 169 as 169v): {len(signs)}: {' '.join(signs)}")
    print(f"  stand on the row: {len(on_row)}; on ring4: {len(on_ring)}; on both: {len(on_both)}; on neither: {sorted(set(signs) - set(wheel.place_of) - ring)}")
    usable = [(block.name, block.lines[at].sign, block.lines[at + 1].sign) for block, at in core.pairs_of(blocks, core.DESIGN + core.HELD_OUT) if all(sign in wheel.place_of and sign in ring for sign in (block.lines[at].sign, block.lines[at + 1].sign))]
    pairs = core.pairs_of(blocks, core.DESIGN + core.HELD_OUT)
    print(f"  pairs of neighbouring lines with text: {len(pairs)}; both signs on both wheels in {len(usable)}: {usable}")

    geometry = core.Geometry(wheel, "angle", "item")
    over = [len(geometry.above(0.0).get(cell, [])) for cell in range(geometry.count)]
    print(f"\nas drawn, row signs standing over one item of ring4: {sorted(over)}; mean {numpy.mean(over):.2f}; items with none: {[geometry.ring[cell].name for cell in range(geometry.count) if not over[cell]]}")
    text_signs: dict[str, int] = {}
    for block in blocks:
        for line in block.lines:
            for cell in line.cells:
                for word in cell:
                    for glyph in core.glyphs_of(word):
                        text_signs[glyph] = text_signs.get(glyph, 0) + 1

    total = sum(text_signs.values())
    print(f"glyphs of the leaf: {total}; on the row: {sum(count for glyph, count in text_signs.items() if glyph in wheel.place_of)} ({sum(count for glyph, count in text_signs.items() if glyph in wheel.place_of) / total:.0%}); on ring4 as a single sign: {sum(count for glyph, count in text_signs.items() if glyph in ring)} ({sum(count for glyph, count in text_signs.items() if glyph in ring) / total:.0%})")
    print("  most frequent: " + ", ".join(f"{glyph} {count}" for glyph, count in sorted(text_signs.items(), key=lambda pair: -pair[1])[:18]))
    whole = [(block.name, line.sign, word) for block in blocks for line in block.lines for cell in line.cells for word in cell if word in wheel.word_cells]
    print(f"words of the leaf that stand whole on ring4: {len(whole)}: {whole}")

    print("\nlast sign and gallows of the two words of one column, pair by pair (same / compared; in brackets the mean when the lower cells are dealt anew):")
    rng = numpy.random.default_rng(8)
    for unit in ("ends", "gallows"):
        same_total = compared_total = 0
        dealt_total = numpy.zeros(2000)
        for block, at in pairs:
            upper = block.lines[at]
            lower = block.lines[at + 1]
            columns = min(len(upper.cells), len(lower.cells))
            first = [last_or_gallows(cell, unit, wheel) for cell in upper.cells]
            second = [last_or_gallows(cell, unit, wheel) for cell in lower.cells]
            table = numpy.array([[int(first[column] is not None and first[column] == second[cell]) for cell in range(len(second))] for column in range(columns)])
            same = int(sum(table[column, column] for column in range(columns)))
            compared = sum(1 for column in range(columns) if first[column] is not None and second[column] is not None)
            orders = core.permutations(len(second), 2000, rng)
            dealt = sum(table[column, orders[:, column]] for column in range(columns))
            same_total += same
            compared_total += compared
            dealt_total += dealt
            print(f"  {unit:>7} {block.name:>7} {upper.sign:>4}/{lower.sign:<4} {same}/{compared} ({dealt.mean():.2f})  upper {' '.join(str(value or '-') for value in first[:columns])} | lower {' '.join(str(value or '-') for value in second[:columns])}")

        print(f"  {unit:>7} all pairs: same {same_total} of {compared_total} compared; lower cells dealt anew {dealt_total.mean():.2f} +- {dealt_total.std():.2f}; share of deals with at least as many {float((dealt_total >= same_total).mean()):.4f}")


def last_or_gallows(cell: tuple[str, ...], unit: str, wheel: core.Wheel) -> str | None:
    found = [token for role, _, token in core.units_of(cell, "glyph", unit, wheel.word_cells) if role in ("last", "any")]
    return found[0] if found else None


if __name__ == "__main__":
    main()
