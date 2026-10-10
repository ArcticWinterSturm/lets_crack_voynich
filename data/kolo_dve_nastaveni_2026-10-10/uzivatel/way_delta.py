"""
Way D, 'one turn between the two lines': whatever rule makes the setting out of the signs, a turned
disc shifts every sign by the same number of places. For a pair of lines take one sign of every word
(last, first after the start, gallows), find its place in an alphabet of the wheel (the row of 17, or
ring 4 by its first occurrences in a ring of 36 cells), and count the columns that share the most
common shift that is not zero (zero is plain likeness).

Null a: the signs of the second line shuffled among the columns. Null c: the order of the alphabet dealt anew.

Run: python3 way_delta.py [draws]
"""

from __future__ import annotations

import sys
import random
from collections import Counter
from common import all_blocks, DESIGN
from wheel import Wheel, PLACE
from ways import word_sign, paired, line_words


def alphabets() -> dict[str, tuple[dict[str, int], int]]:
    wheel = Wheel()
    ring4 = {}
    for at, text in enumerate(wheel.texts["ring4"]):
        ring4.setdefault(text, at + 1)
    return {"row": (dict(PLACE), 17), "ring4": (ring4, 36)}


def modal(first: list, second: list, size: int) -> int:
    shifts = Counter((other - one) % size for one, other in zip(first, second) if one is not None and other is not None)
    shifts.pop(0, None)
    return max(shifts.values()) if shifts else 0


def pairs_of(blocks: list[dict], which: str, direction: str, places: dict[str, int]) -> list[tuple[list, list]]:
    out = []
    for block in blocks:
        lines = block["lines"]
        for one in range(len(lines)):
            for other in range(one + 1, len(lines)):
                signs_one = [places.get(word_sign(word, which, direction)) for _, word in line_words(lines[one])]
                signs_other = [places.get(word_sign(word, which, direction)) for _, word in line_words(lines[other])]
                matched = paired(lines[one], lines[other])
                out.append(([signs_one[left] for left, _ in matched], [signs_other[right] for _, right in matched]))
    return out


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    which_blocks = sys.argv[2] if len(sys.argv) > 2 else "design"
    blocks = [block for block in all_blocks() if (block["word"] in DESIGN) == (which_blocks == "design")]
    rng = random.Random(41)
    print(f"blocks {[block['word'] for block in blocks]}; {draws} draws")
    for label, (places, size) in alphabets().items():
        direction = "in" if label == "row" else "out"
        for which in ("last", "first", "gallows"):
            pairs = pairs_of(blocks, which, direction, places)
            real = sum(modal(first, second, size) for first, second in pairs)
            usable = sum(one is not None and other is not None for first, second in pairs for one, other in zip(first, second))
            beaten_a = beaten_c = 0
            mean_a = mean_c = 0.0
            for _ in range(draws):
                total = 0
                for first, second in pairs:
                    mixed = second[:]
                    rng.shuffle(mixed)
                    total += modal(first, mixed, size)
                beaten_a += total >= real
                mean_a += total / draws
                names = sorted(set(places.values()))
                dealt_values = names[:]
                rng.shuffle(dealt_values)
                remap = dict(zip(names, dealt_values))
                dealt = {sign: remap[place] for sign, place in places.items()}
                total = sum(modal(first, second, size) for first, second in pairs_of(blocks, which, direction, dealt))
                beaten_c += total >= real
                mean_c += total / draws
            print(f"D/{which}/{label:6s} columns sharing the commonest shift, summed over {len(pairs)} pairs: {real:3d} (usable columns {usable})   null a: mean {mean_a:5.2f} share {beaten_a / draws:.3f}   null c: mean {mean_c:5.2f} share {beaten_c / draws:.3f}", flush=True)


if __name__ == "__main__":
    main()
