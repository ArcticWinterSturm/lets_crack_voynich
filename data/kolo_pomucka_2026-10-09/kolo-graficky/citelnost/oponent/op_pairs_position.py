"""
Opponent of direction "citelnost", the position K4 stands on: with ring 4 turned four places clockwise, how many
of the pairs of marks of rings 1 and 3 stand as (sign of ring 4, sign of the row above it), and how many does
a ring 4 with its items dealt again among their places give?

A pair (A, B) holds when some copy of A on ring 4 covers the middle of some B of the row, or their middles are
within half a place. f and p of the row count as one sign, and the v beside 169 as v. Counted three ways: ring
4 turned four places; turned so that its beak stands under the first beak of the row (the reason the position
was taken); and the best of all 68 turns by whole places.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/op_pairs_position.py
"""

from __future__ import annotations

import random
import op_set
import f57v_virtual_wheel as virtual
from collections import Counter

ROW = "prstenec2"
INNER = "prstenec4"
PLACE = 360 / 68
PAIRS = (("o", "d"), ("l", "o"), ("y", "f"), ("s", "y"), ("v", "o"), ("l", "g"), ("f", "o"), ("a", "r"), ("v", "r"), ("o", "k"), ("v", "s"), ("d", "o"), ("o", "l"))
SHUFFLES = 200
SEED = 9102026


def main() -> None:
    rng = random.Random(SEED)
    wheel = op_set.new_wheel()
    row = [(sign(item.text), item.middle) for item in wheel.standing(ROW)]
    places = [item.middle for item in wheel.standing(INNER)]
    texts = [(item.text, (item.end - item.start) % 360) for item in wheel.standing(INNER)]

    print(f"pairs of marks tried: {' '.join(''.join(pair) for pair in PAIRS)} ({len(PAIRS)})\n")
    for title, turn_of in (("four places", lambda _: 4 * PLACE), ("beak under beak", beak_turn(row, places))):
        real = holding(row, places, texts, turn_of(texts))
        dealt = []
        for _ in range(SHUFFLES):
            mixed = rng.sample(texts, len(texts))
            dealt.append(len(holding(row, places, mixed, turn_of(mixed))))
        print(f"{title}: real ring 4 {len(real)} of {len(PAIRS)} ({' '.join(real)}); dealt again usually {usual(dealt)}; as many or more in {sum(found >= len(real) for found in dealt)} of {SHUFFLES}")

    best = lambda given: max(len(holding(row, places, given, step * PLACE)) for step in range(68))
    real = best(texts)
    where = [step for step in range(68) if len(holding(row, places, texts, step * PLACE)) == real]
    dealt = [best(rng.sample(texts, len(texts))) for _ in range(SHUFFLES)]
    print(f"the best of 68 turns by whole places: real ring 4 {real} (at {where} places); dealt again usually {usual(dealt)}; as many or more in {sum(found >= real for found in dealt)} of {SHUFFLES}")
    turn_of = beak_turn(row, places)
    crossed = lambda given: [pair for pair in (("o", "y"), ("y", "o")) if stands(row, places, given, turn_of(given), pair)]
    real_crossed = crossed(texts)
    dealt_crossed = Counter(len(crossed(rng.sample(texts, len(texts)))) for _ in range(SHUFFLES))
    print(f"beak under beak, the two signs of the leaf (o under y, y under o): real ring 4 {len(real_crossed)} of 2; dealt again {dict(sorted(dealt_crossed.items()))} (of 2 -> how many of {SHUFFLES})")
    print("\nreal ring 4, pairs holding at every turn by whole places:")
    for step in range(68):
        found = holding(row, places, texts, step * PLACE)
        if found:
            print(f"  {step:>2} places: {' '.join(found)}")


def sign(text: str) -> tuple[str, ...]:
    """
    A sign of the row as the signs a mark may name: p as f, the beak beside 169 as v too.
    """
    return {"p": ("f",), "169v": ("169", "v")}.get(text, (text,))


def beak_turn(row: list[tuple[tuple[str, ...], float]], places: list[float]):
    target = next(middle for names, middle in row if names == ("v",))

    def turn_of(texts: list[tuple[str, float]]) -> float:
        return (target - places[[text for text, _ in texts].index("v")]) % 360

    return turn_of


def holding(row: list[tuple[tuple[str, ...], float]], places: list[float], texts: list[tuple[str, float]], turned: float) -> list[str]:
    """
    The pairs that hold with the items standing at the middles of the places in the given order, each item
    as wide as its own ink, and the ring turned.
    """
    found = []
    for inner, above in PAIRS:
        for (text, width), middle in zip(texts, places):
            if text != inner:
                continue

            if any(above in names and under(middle + turned, width, at) for names, at in row):
                found.append(inner + above)
                break
    return found


def stands(row: list[tuple[tuple[str, ...], float]], places: list[float], texts: list[tuple[str, float]], turned: float, pair: tuple[str, str]) -> bool:
    inner, above = pair
    return any(text == inner and above in names and under(middle + turned, width, at) for (text, width), middle in zip(texts, places) for names, at in row)


def under(middle: float, width: float, at: float) -> bool:
    return virtual.apart(middle % 360, at) <= max(width / 2, PLACE / 2)


def usual(found: list[int]) -> str:
    return " or ".join(str(value) for value, _ in Counter(found).most_common(2))


if __name__ == "__main__":
    main()
