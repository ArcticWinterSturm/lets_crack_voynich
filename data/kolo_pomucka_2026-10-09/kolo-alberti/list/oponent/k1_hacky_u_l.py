"""
A side count for the leftovers of K1: how many of the five hooks of ring 4 (the items the transcript reads
r at 323 and 70 and s at 24, 137 and 282; one shape on the scan) stand next to an l or with one item
between, on the ring as drawn and on the ring in a random order.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import oplib
import random
import k1_okna

ORDERS = 300
SEED = 55


def main() -> None:
    wheel = oplib.build_wheel()
    ring = wheel.standing(oplib.INNER)
    texts = k1_okna.hooks_as(ring, "H", k1_okna.FIVE_HOOKS)
    print("ring 4 with the five hooks as H:", " ".join(texts))
    for reach in (1, 2):
        real = hooks_by_l(texts, reach)
        rng = random.Random(SEED)
        counts = []
        for _ in range(ORDERS):
            order = texts[:]
            rng.shuffle(order)
            counts.append(hooks_by_l(order, reach))

        counts.sort()
        print(f"hooks with an l at most {reach} item(s) away: {real} of 5; random order from {counts[0]} to {counts[-1]}, middle {counts[len(counts) // 2]}; {real} or more {sum(count >= real for count in counts)} of {ORDERS}")


def hooks_by_l(texts: list[str], reach: int) -> int:
    count = len(texts)
    found = 0
    for place, text in enumerate(texts):
        if text != "H":
            continue

        around = [texts[(place + step) % count] for step in range(-reach, reach + 1) if step]
        found += "l" in around

    return found


if __name__ == "__main__":
    main()
