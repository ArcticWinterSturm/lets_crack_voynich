"""
Play 3b: how the count of play 3 (groups of marks of ring 3 whose first sign stands within a degree, or
within half a place, of a sign of the row the book does not write) falls out over every turn of the ring.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import zob
import h03_hang as hang
from collections import Counter


def main() -> None:
    for name in (zob.THIRD, zob.OUTER):
        tight, near, runs = Counter(), Counter(), []
        for half in range(720):
            wheel = zob.build()
            wheel.turn(name, half / 2)
            one, other = hang.hung(wheel, name, hang.TIGHT), hang.hung(wheel, name, hang.NEAR)
            tight[one] += 1
            near[other] += 1
            if other >= 6 or one >= 5:
                runs.append(f"{half / 2:+.1f}:{one}/{other}")
        print(f"ring {name[-1]}: turns by count within {hang.TIGHT} deg: {dict(sorted(tight.items()))}")
        print(f"ring {name[-1]}: turns by count within {hang.NEAR} deg: {dict(sorted(near.items()))}")
        print(f"ring {name[-1]}: turns with 5 or more tight or 6 or more near: {' '.join(runs)}")


if __name__ == "__main__":
    main()
