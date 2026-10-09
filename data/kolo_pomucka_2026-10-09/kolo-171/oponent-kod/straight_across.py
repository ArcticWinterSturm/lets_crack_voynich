"""
The observation of RemoteFox taken as he made it: a line from one sign of a word through the centre ends on
another sign of the word. Trial 7 turned it into "the same sign of the row in another quarter", which is a
different thing in quarters 2 and 4, where the 171 do not lie across from each other.

Across    For every word of the column the pairs of its different signs that lie straight across from each
          other among the single signs of rings 1, 3 and 4: the line from the middle of one through the centre
          ends on the ink of the other or within so many degrees of it (either way round).
Count     How many words have such a pair, for the line ending on the ink, within 1 and within 2 degrees of
          it; against the signs of the leaf dealt again among its lines, and against the texts of the single
          signs carried along each ring by a random number of places (the wheel keeps its places, the signs in
          them change).
Under     Of those pairs, the ones where both signs stand under 171.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/straight_across.py
"""

from __future__ import annotations

import kolo
import random
import itertools

NUMBER = "171"
REACHES = (0.0, 1.0, 2.0)
DEALS = 1000
SHIFTS = 1000
SEED = 11171

Pairs = set[tuple[str, str]]


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    blocks = kolo.leaf_blocks()
    windows = kolo.places_of(wheel, NUMBER)
    under = {(item.ring, item.start) for _, item in kolo.standing_under(windows, signs, kolo.either_middle)}

    print("== pairs of different signs of a word that lie straight across from each other (the line ends within 2 degrees of the ink) ==")
    for block in blocks:
        for one, other in itertools.combinations(sorted(set(block.letters)), 2):
            for item, facing in itertools.product(signs, signs):
                if item.text == one and facing.text == other and beside_ink(item, facing) <= max(REACHES):
                    both = "both under 171" if (item.ring, item.start) in under and (facing.ring, facing.start) in under else ""
                    print(f"  {block.word:<7} {one} (ring {item.ring[-1]}, {item.middle:.1f}) and {other} (ring {facing.ring[-1]}, {facing.middle:.1f}): the line ends {beside_ink(item, facing):.1f} beside the ink, middles {kolo.apart((item.middle + 180) % 360, facing.middle):.1f} off straight   {both}")
    print()

    deals = [kolo.dealt(blocks, random.Random(SEED + number)) for number in range(DEALS)]
    by_ring = {name: [item for item in signs if item.ring == name] for name in kolo.SIGN_RINGS}
    rng = random.Random(SEED)
    carried = [carried_along(by_ring, rng) for _ in range(SHIFTS)]
    for reach in REACHES:
        across = pairs_across(signs, reach)
        real = count(blocks, across)
        words = " ".join(block.word for block in blocks if has_pair(block, across))
        print(f"== the line ends within {reach:.0f} degrees of the ink: words {real} ({words or '-'}) ==")
        print(f"  signs of the leaf dealt again: {kolo.as_many_or_more(real, [count(again, across) for again in deals])}")
        print(f"  signs of the wheel carried along their rings: {kolo.as_many_or_more(real, [count(blocks, pairs_across(again, reach)) for again in carried])}")


def carried_along(by_ring: dict[str, list[kolo.Placed]], rng: random.Random) -> list[kolo.Placed]:
    again = []
    for found in by_ring.values():
        shift = rng.randrange(1, len(found))
        again += [kolo.Placed(item.ring, found[(place + shift) % len(found)].text, item.start, item.end) for place, item in enumerate(found)]

    return again


def pairs_across(signs: list[kolo.Placed], reach: float) -> Pairs:
    return {tuple(sorted((item.text, facing.text))) for item, facing in itertools.combinations(signs, 2) if item.text != facing.text and beside_ink(item, facing) <= reach}


def has_pair(block: kolo.Block, across: Pairs) -> bool:
    return any(pair in across for pair in itertools.combinations(sorted(set(block.letters)), 2))


def count(blocks: list[kolo.Block], across: Pairs) -> int:
    return sum(has_pair(block, across) for block in blocks)


def beside_ink(item: kolo.Placed, facing: kolo.Placed) -> float:
    """
    How many degrees beside the ink of one sign the line from the middle of the other through the centre ends;
    the better of the two ways round, zero when it ends on the ink.
    """
    one_way = max(0.0, kolo.apart((item.middle + 180) % 360, facing.middle) - facing.wide / 2)
    other_way = max(0.0, kolo.apart((facing.middle + 180) % 360, item.middle) - item.wide / 2)
    return min(one_way, other_way)


if __name__ == "__main__":
    main()
