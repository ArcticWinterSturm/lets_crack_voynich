"""
The lines of f66r whose quarter the hypothesis of trial 7 names, quarter by quarter, and beside each quarter
what the wheel has in it; the lines left aside with their signs.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/lines_by_quarter.py
"""

from __future__ import annotations

import common


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    lines = common.lines_of_leaf()
    named = common.determined(lines)
    print(f"{len(named)} lines with text and a sign that names one quarter; {sum(1 for line in lines if line.number and not line.quarters)} lines left aside\n")

    for quarter in range(1, common.QUARTERS + 1):
        print(f"== quarter {quarter} ==")
        for name in common.TEXT_RINGS:
            here = [item for item in found if item.ring == name and item.quarter == quarter]
            print(f"  ring {name[-1]}: " + " ".join(f"{item.text}{'?' if item.doubted else ''}" for item in here))
        for line in named:
            if line.quarters == (quarter,):
                print(f"  line {line.number:>2} {line.locus:<8} p{line.paragraph} {line.word:<7} {line.sign:<3} {line.text}")
        print()

    print("== left aside ==")
    for line in lines:
        if not line.quarters or not line.number:
            print(f"  line {line.number:>2} {line.locus:<8} p{line.paragraph} {line.word:<7} {line.sign:<3} {line.text or '(no line)'}")


if __name__ == "__main__":
    main()
