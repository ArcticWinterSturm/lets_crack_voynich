"""
Play, nothing measured: are the four quarters of a ring of f57v four variants of one list?

Every item of rings 1, 3 and 4 gets its place in its quarter (the angle of its middle past the first sign
of the quarter, in places of the row; a quarter is 17 places). Two items of the same ring in different
quarters are "twins" when they stand within one place of each other and are alike: the same item, or words
of three glyphs or more whose longest common run of glyphs in order (not necessarily adjacent) covers at
least two thirds of the longer one; two single signs are twins only when they are the same sign.

The twins at the same place are listed. For a look at how cheap that is, the same count is printed with one
of the two quarters moved by 2 to 15 places (the same count for a wrong rule, not a test).

Then the same for groups: the run of items (marks and word) that covers places p-1 to p+1 in each quarter,
printed side by side, so that the eye can compare the four quarters place by place.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import kolo
from lines import GLYPHS

RINGS = (kolo.OUTER, kolo.THIRD, kolo.INNER)
NEAR = 1.0
ALIKE = 2 / 3


def glyphs(text: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(text))


def common(one: tuple[str, ...], other: tuple[str, ...]) -> int:
    table = [[0] * (len(other) + 1) for _ in range(len(one) + 1)]
    for row, left in enumerate(one, 1):
        for column, right in enumerate(other, 1):
            table[row][column] = table[row - 1][column - 1] + 1 if left == right else max(table[row - 1][column], table[row][column - 1])
    return table[-1][-1]


def alike(one: str, other: str) -> bool:
    left, right = glyphs(one), glyphs(other)
    if one == other:
        return True

    if min(len(left), len(right)) < 3:
        return False

    return common(left, right) >= ALIKE * max(len(left), len(right))


def placed(wheel, ring: str) -> list[tuple[str, int, float]]:
    """
    Every item of the ring: its text, its quarter and its place in the quarter (1.0 is the first sign).
    """
    row = kolo.cells(wheel)
    starts = {cell.quarter: cell.middle for cell in row if cell.place == 1}
    step = 360 / len(row)
    out = []
    for item in wheel.standing(ring):
        quarter = kolo.quarter_of(wheel, item.middle)
        out.append((item.text, quarter, 1 + ((item.middle - starts[quarter] + 180) % 360 - 180) / step))
    return out


def twins(items: list[tuple[str, int, float]], shift: float = 0.0) -> list[str]:
    out = []
    for index, (one, quarter, place) in enumerate(items):
        for other, later, where in items[index + 1 :]:
            if later == quarter:
                continue

            apart = abs((place + shift - where + 8.5) % 17 - 8.5)
            if apart <= NEAR and alike(one, other):
                out.append(f"{one}(Q{quarter},{place:.1f}) ~ {other}(Q{later},{where:.1f})")
    return out


def main() -> None:
    wheel = kolo.build()
    for ring in RINGS:
        items = placed(wheel, ring)
        found = twins(items)
        print(f"## {ring}: twins at the same place in two quarters: {len(found)}")
        for line in found:
            print(f"   {line}")
        print("   with one quarter moved by k places: " + " ".join(f"{shift}:{len(twins(items, shift))}" for shift in range(2, 16)))
        print()

    print("## the four quarters side by side, place by place (item whose middle is nearest, within half a place)")
    for ring in RINGS:
        items = placed(wheel, ring)
        print(f" {ring}")
        for place in range(1, 18):
            cells = []
            for quarter in (1, 2, 3, 4):
                here = [text for text, where_quarter, where in items if where_quarter == quarter and abs(where - place) <= 0.5]
                cells.append(" ".join(here) or "·")
            print(f"   {place:>2} | " + " | ".join(f"{cell:<12}" for cell in cells))
        print()


if __name__ == "__main__":
    main()
