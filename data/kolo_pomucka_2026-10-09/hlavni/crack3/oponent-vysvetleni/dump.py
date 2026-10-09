"""
Dump of the wheel of f57v and of the leaf f66r as the code of trial 7 sees them: every item with its angles,
every single sign of rings 1, 3 and 4 with the places of the row it stands under, and the blocks of the leaf.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import f66r_figure as leaf
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
import f66r_signs_under_numbers as under


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = sorted(wheel.standing(virtual.ROW), key=lambda item: (item.middle - along.DRAWN_START) % 360)

    print("== row ==")
    for at, sign in enumerate(row):
        print(f"  {at:>2} q{at // 17 + 1} p{at % 17 + 1:<2} {sign.shown:<5} {sign.start:7.2f} {sign.end:7.2f} mid {sign.middle:7.2f} width {(sign.end - sign.start) % 360:5.2f}")

    for name in under.ALL_RINGS:
        print(f"\n== {name} ==")
        for item in wheel.standing(name):
            over = [f"{sign.shown}@q{at // 17 + 1}p{at % 17 + 1}" for at, sign in enumerate(row) if under.stands_under(item, sign)]
            single = "single" if under.is_single(item.text) else "      "
            print(f"  {item.shown:<10} {item.start:7.2f} {item.end:7.2f} mid {item.middle:7.2f} width {(item.end - item.start) % 360:5.2f} {single} under: {' '.join(over)}")

    print("\n== leaf ==")
    ends = leaf.paragraph_ends()
    print("paragraph ends:", sorted(ends))
    for block in decoding.blocks_of_leaf():
        print(f"  {block.word:<8} signs {block.signs}")
        for line in block.lines:
            print(f"      sign {line.sign:<4} locus {line.locus:<10} {' '.join(''.join(word) for word in line.written)}")


if __name__ == "__main__":
    main()
