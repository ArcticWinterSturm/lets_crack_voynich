"""
K1 of the seeker on the scan: ring 3 turned so that its beak (the last sign before the line of the start)
stands under the y of the third quarter of the row. Straightened sectors where the seeker says the position is
marked: o k of ring 1 over okeeod, o of ring 4 under the o of the pair l o, the beaks of rings 1 and 4 at the
start of lkeeol, a over daiin and r over daro. Nothing is counted; the pictures are to be looked at.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import oplib


def main() -> None:
    made = oplib.wheel()
    beak = [item for item in made.standing("prstenec3") if item.text == "v"][0]
    third_y = [item for item in made.standing("prstenec2") if item.text == "y"][2]
    exact = (third_y.middle - beak.middle + 180) % 360 - 180
    print(f"beak of ring 3 {beak.start:.2f} to {beak.end:.2f}, y of Q3 {third_y.start:.2f} to {third_y.end:.2f}, turn {exact:+.2f}")

    pixels = oplib.scan_pixels()
    for turn, said in ((exact, "presne"), (-86.0, "m86_0"), (0.0, "nakreslene")):
        turns = {"prstenec3": turn} if turn else {}
        oplib.sector(pixels, 270, 52, turns, f"f57v, 3. prstenec o {turn:+.2f}°: o k nad okeeod, o pod o, zobáčky u lkeeol", oplib.HERE / f"k1_ok_okeeod_{said}.jpg", per_degree=34)
        oplib.sector(pixels, 150, 62, turns, f"f57v, 3. prstenec o {turn:+.2f}°: a nad daiin, r nad daro, zobáček pod y", oplib.HERE / f"k1_a_r_{said}.jpg", per_degree=30)


if __name__ == "__main__":
    main()
