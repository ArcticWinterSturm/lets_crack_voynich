"""
The walk of the margin sign of f66r along the row (18 pairs of 24 forward by 1 to 8 places), dealt anew.

Deal 1   the 34 signs of the column in a new order (keeps only which signs there are).
Deal 2   the signs of the row dealt among the places where a sign of the row stands; the five signs that are
         not in the row (s, sh, air, sh, s) stay where they are, so the 24 pairs stay the same 24 places.
Deal 3   as deal 2, and the sign stays in its half of the column (signs 1 to 16, signs 17 to 34).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import f66r_figure as leaf

PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "169": 10, "t": 11, "192": 12, "170": 13, "171": 14, "y": 15, "c": 16, "172": 17, "195": 17}
DEALS = 20000


def forward(column: list[str]) -> tuple[int, int]:
    places = [PLACE.get(sign) for sign in column]
    steps = [(b - a) % 17 for a, b in zip(places, places[1:]) if a is not None and b is not None]
    return sum(1 <= step <= 8 for step in steps), len(steps)


def main() -> None:
    column = [row.text.replace("@", "").replace(";", "") for row in leaf.read_rows()["znak"]]
    seen, pairs = forward(column)
    print("the column:", " ".join(column))
    print(f"forward by 1 to 8 places: {seen} of {pairs}")
    rng = random.Random(3)
    as_many = 0
    for _ in range(DEALS):
        dealt = column[:]
        rng.shuffle(dealt)
        got, of = forward(dealt)
        as_many += got * pairs >= seen * of and got >= seen - 2
    print(f"deal 1: as large a share (and at least {seen - 2} pairs) in {as_many} of {DEALS}")
    where = [at for at, sign in enumerate(column) if sign in PLACE]
    for name, groups in (("deal 2", [where]), ("deal 3", [[at for at in where if at < 16], [at for at in where if at >= 16]])):
        as_many = 0
        for _ in range(DEALS):
            dealt = column[:]
            for group in groups:
                signs = [column[at] for at in group]
                rng.shuffle(signs)
                for at, sign in zip(group, signs):
                    dealt[at] = sign
            as_many += forward(dealt)[0] >= seen
        print(f"{name}: {seen} or more of {pairs} in {as_many} of {DEALS}")
    lower = column[16:]
    seen_lower, pairs_lower = forward(lower)
    where = [at for at, sign in enumerate(lower) if sign in PLACE]
    as_many = 0
    for _ in range(DEALS):
        dealt = lower[:]
        signs = [lower[at] for at in where]
        rng.shuffle(signs)
        for at, sign in zip(where, signs):
            dealt[at] = sign
        as_many += forward(dealt)[0] >= seen_lower
    print(f"lower half alone (signs 17 to 34): {seen_lower} of {pairs_lower}; dealt inside the half: as many in {as_many} of {DEALS}")


if __name__ == "__main__":
    main()
