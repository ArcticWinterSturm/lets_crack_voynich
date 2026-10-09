"""
How unusual the crowd of single signs under 171 is once the place is allowed to be any of the seventeen kinds of
signs of the row, and how often a sign stands under the index in every quarter.

Kinds     For the wheel as drawn: the places under every kind of sign of the row and whether every quarter has
          one.
Slid      The four cells of 171 carried round the wheel (more than 3 degrees from where they are): how often
          every quarter has a single sign under its cell.
Turned    Rings 1, 3 and 4 turned at random, TURNS times: how often 171 has as many places as drawn, how often
          the best of the seventeen kinds has, how often 171 has a sign in every quarter.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/crowd.py
"""

from __future__ import annotations

import kolo
import places
import random

NUMBER = "171"
STEP = 0.25
TURNS = 6000
SEED = 10171


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    kinds = list(dict.fromkeys(item.text for _, item in kolo.row_by_quarters(wheel)))
    cells = {kind: kolo.places_of(wheel, kind) for kind in kinds}

    print("== the wheel as drawn ==")
    for kind in kinds:
        under = kolo.standing_under(cells[kind], signs, kolo.either_middle)
        print(f"  {kind:<5} places {len(under)}, quarters with a sign {len({quarter for quarter, _ in under})}")
    real = len(kolo.standing_under(cells[NUMBER], signs, kolo.either_middle))
    print()

    windows = cells[NUMBER]
    every, tried = 0, 0
    for step in range(-int(45 / STEP), int(45 / STEP)):
        if abs(step * STEP) <= 3:
            continue

        moved = [(quarter, window.moved(step * STEP)) for quarter, window in windows]
        tried += 1
        every += len({quarter for quarter, _ in kolo.standing_under(moved, signs, kolo.either_middle)}) == kolo.QUARTERS
    print(f"== the cells of 171 carried round the wheel: a single sign under the cell in every quarter {every} of {tried} ==\n")

    rng = random.Random(SEED)
    own, best, every = 0, 0, 0
    for _ in range(TURNS):
        again = kolo.single_signs(places.turned(wheel, {name: rng.uniform(0, 360) for name in kolo.SIGN_RINGS}))
        sizes = {kind: kolo.standing_under(cells[kind], again, kolo.either_middle) for kind in kinds}
        own += len(sizes[NUMBER]) >= real
        best += max(len(under) for under in sizes.values()) >= real
        every += len({quarter for quarter, _ in sizes[NUMBER]}) == kolo.QUARTERS
    print(f"== rings turned at random, {TURNS} times ==")
    print(f"  171 has {real} places or more: {own}")
    print(f"  the best of the seventeen kinds has {real} places or more: {best}")
    print(f"  171 has a single sign under it in every quarter: {every}")


if __name__ == "__main__":
    main()
