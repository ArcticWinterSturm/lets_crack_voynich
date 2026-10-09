"""
The leaf and the wheel written out, to look at before anything is tried.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/dump.py
"""

from __future__ import annotations

import common
import f57v_drawing as drawing
import f57v_virtual_wheel as virtual


def main() -> None:
    drawn = common.wheel()
    edges = common.bounds(drawn)
    print("== bounds of the quarters (degrees) ==")
    print("  " + "  ".join(f"{edge:.1f}" for edge in edges))
    print()

    print("== the row, quarter by quarter ==")
    row = common.row_of(drawn)
    for quarter in range(common.QUARTERS):
        signs = row[quarter * common.QUARTER : (quarter + 1) * common.QUARTER]
        print(f"  q{quarter + 1}: " + " ".join(f"{sign.shown}@{sign.middle:.0f}" for sign in signs))
    print()

    print("== the items of rings 1, 3 and 4 by quarter ==")
    found = common.items(drawn)
    for quarter in range(1, common.QUARTERS + 1):
        for name in common.TEXT_RINGS:
            here = [item for item in found if item.ring == name and item.quarter == quarter]
            print(f"  q{quarter} {name[-1]}: " + "  ".join(f"{item.text}{'?' if item.doubted else ''}[{item.place}|{item.start:.0f}-{item.end:.0f}]" for item in here))
        print()

    print("== the centre ==")
    for text, heading in virtual.SPOKES.items():
        print(f"  ray  {text:<14} heads to {heading:.1f}  quarter {common.quarter_of(heading, edges)}")
    for text, start, end, radius in drawing.ALONG:
        print(f"  arc  {text:<14} {start} to {end}  quarters {common.quarter_of(start, edges)} to {common.quarter_of(end, edges)}")
    print()

    print("== the leaf ==")
    for line in common.lines_of_leaf():
        said = ",".join(str(quarter) for quarter in line.quarters) or "-"
        print(f"  {line.number:>2} {line.locus:<9} p{line.paragraph}.{line.in_paragraph:<2} {line.word:<7} {line.sign:<4} q{said:<3} {line.text}")
    print()

    print("== the leaf, bucket form ==")
    for line in common.lines_of_leaf():
        print(f"  {line.number:>2} {line.sign:<4} {' '.join(''.join(word) for word in line.bucket)}")


if __name__ == "__main__":
    main()
