"""
Dump of the wheel as drawn: every item of every ring with its angles, the quarter of the row it stands in
and the signs of the row over it; then the row as 17 x 4 cells with what stands under each on rings 1, 3, 4.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import kolo


def main() -> None:
    wheel = kolo.build()
    for ring in (kolo.OUTER, kolo.ROW, kolo.THIRD, kolo.INNER):
        print(f"## {ring}")
        standing = wheel.standing(ring)
        for (shown, middle, above), item in zip(kolo.over(wheel, ring), standing):
            quarter = kolo.quarter_of(wheel, middle)
            print(f"  {shown:<10} {item.start:6.1f} {item.end:6.1f}  mid {middle:6.1f}  Q{quarter}  over: {' '.join(f'{cell.place}:{cell.text}' for cell in above)}")
        print()

    print("## cells")
    for cell in kolo.cells(wheel):
        print(f"Q{cell.quarter} {cell.place:>2} {cell.text:<5} {cell.middle:6.1f} | 1: {' '.join(kolo.under(wheel, cell, kolo.OUTER)):<12} | 3: {' '.join(kolo.under(wheel, cell, kolo.THIRD)):<10} | 4: {' '.join(kolo.under(wheel, cell, kolo.INNER))}")


if __name__ == "__main__":
    main()
