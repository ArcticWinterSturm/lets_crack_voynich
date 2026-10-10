"""
Checks of the shared machinery against numbers known from the task, and a look at the design blocks.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import core


def main() -> None:
    wheel = core.Wheel(core.PACK["row"], core.PACK["ring4"])
    check_settings(wheel)
    show_alphabets(wheel)
    blocks = core.leaf()
    show_units(wheel, [block for block in blocks if block.name in core.DESIGN])
    show_pairs(blocks)
    print("variants in the grid:", len(core.all_variants()))


def check_settings(wheel: core.Wheel) -> None:
    angle = core.Geometry(wheel, "angle", "item")
    first_o = angle.named["o"][0]
    third_y = angle.named["y"][2]
    known = [(wheel.row_cells["y"][0], first_o, 89.0), (wheel.row_cells["y"][3], first_o, 350.3), (wheel.row_cells["o"][0], third_y, 156.2)]
    for row_cell, cell, expected in known:
        setting = angle.setting(row_cell, cell)
        assert abs(setting - expected) < 0.06, (setting, expected)
        assert angle.over(cell, setting) == row_cell
        assert angle.under(row_cell, setting) == cell

    as_drawn = sorted({angle.ring[cell].name for cell in range(angle.count) if wheel.row_names[angle.over(cell, 0.0)] == angle.ring[cell].name})
    assert as_drawn == ["d", "l", "r", "y"], as_drawn
    second_o = angle.named["o"][1]
    second_y = angle.named["y"][1]
    assert wheel.row_names[angle.over(second_o, 22.0)] == "y" and wheel.row_names[angle.over(second_y, 22.0)] == "o"
    print("as drawn exactly d, l, r, y of ring4 stand under their own sign of the row; at a turn of 22 degrees y stands over o and o over y")
    for kind in ("cells", "bar", "first17"):
        geometry = core.Geometry(wheel, kind, "item")
        for name, cells in geometry.named.items():
            for cell in cells:
                for row_cell in geometry.row_copies("y"):
                    setting = geometry.setting(row_cell, cell)
                    assert geometry.over(cell, setting) % core.PLACES == row_cell % core.PLACES, (kind, name, cell, row_cell)
                    assert geometry.under(row_cell, setting) == cell, (kind, name, cell, row_cell, geometry.under(row_cell, setting))

    print("settings: the three turns of the task (89.0, 350.3, 156.2) and the round trip over/under hold in all four geometries")


def show_alphabets(wheel: core.Wheel) -> None:
    print("row places:", " ".join(f"{place}:{name}" for name, place in sorted(wheel.place_of.items(), key=lambda pair: pair[1])))
    for mode in core.TOKENS:
        cells = wheel.rings[mode]
        print(f"ring4 as {mode}: {len(cells)} cells:", " ".join(cell.name for cell in cells))

    print("words that stand whole on ring4:", sorted(wheel.word_cells))


def show_units(wheel: core.Wheel, blocks: list[core.Block]) -> None:
    for block in blocks:
        print(f"\nblock {block.name}")
        for line in block.lines:
            print(f"  sign {line.sign}")
            for mode in core.TOKENS:
                print(f"    tokens {mode}: " + " | ".join(" ".join(".".join(core.word_tokens(word, mode, wheel.word_cells)) for word in cell) for cell in line.cells))

            for unit in ("ends", "gallows"):
                print(f"    {unit} (item): " + " | ".join(",".join(f"{role[0]}={token}" for role, _, token in core.units_of(cell, "item", unit, wheel.word_cells)) or "-" for cell in line.cells))


def show_pairs(blocks: list[core.Block]) -> None:
    for name, group in (("design", core.DESIGN), ("held out, transcript", core.HELD_OUT_TRANSCRIPT), ("held out, project", core.HELD_OUT_PROJECT)):
        pairs = core.pairs_of(blocks, group)
        print(f"\n{name}: " + "; ".join(f"{block.name} {block.lines[at].sign}/{block.lines[at + 1].sign} {len(block.lines[at].cells)}x{len(block.lines[at + 1].cells)}" for block, at in pairs))


if __name__ == "__main__":
    main()
