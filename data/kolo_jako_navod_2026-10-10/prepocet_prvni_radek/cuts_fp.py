"""
The nine items of the rings that hold f or p and the four ninth places of the row, cut from the scan,
straightened and enlarged: to see by eye whether each tall sign has one loop (f) or two (p).
"""

from __future__ import annotations

from cut import BANDS
from sheet import grid


def band(ring: int, pad: int = 28) -> tuple[int, int]:
    return BANDS[ring][0] - pad, BANDS[ring][1] + pad


def main() -> None:
    grid("fp_row", [
        ("row 9, quarter 1 (read f, 350.1)", 344.0, 356.0, *band(2), 5.0),
        ("row 9, quarter 2 (read f, 85.0)", 79.0, 91.0, *band(2), 5.0),
        ("row 9, quarter 3 (read p, 175.2)", 169.0, 181.5, *band(2), 5.0),
        ("row 9, quarter 4 (read p, 254.9)", 248.5, 261.5, *band(2), 5.0),
    ])
    grid("fp_first_half", [
        ("ring 3 ofchey 329.3-341.9", 328.0, 343.0, *band(3), 4.0),
        ("ring 1 soefchees 357.8-8.4", 356.5, 9.5, *band(1), 3.5),
        ("ring 4 single f 13.5-20.5 (c before, s after)", 6.0, 27.0, *band(4), 4.0),
        ("ring 1 defo, f, o 30.2-41.8", 29.0, 43.0, *band(1), 3.5),
    ])
    grid("fp_second_half", [
        ("ring 1 sh, ofol 55.4-67.2", 54.0, 68.5, *band(1), 3.5),
        ("ring 3 yf 66.7-75.0", 64.0, 78.0, *band(3), 4.0),
        ("ring 1 oty, pchchy 143.8-156.2", 142.5, 157.5, *band(1), 3.5),
        ("ring 1 a, r, opaiin 158.6-174.7", 157.5, 176.0, *band(1), 3.5),
    ])


if __name__ == "__main__":
    main()
