"""
Do ring1 and ring3 keep step only at quarters, or all the way round?

Both rings are cut into k parts of equal count (k = 2..8) and the distances between matching cuts are summed;
then the largest gap between the two running shares of items (how far round the ring each has got) is taken over all angles.
Null: each ring written in another order, every item keeping its width of ink and the gap after it.
"""

from __future__ import annotations

import random
import cuts
import tab_common as tc

DRAWS = 5000
RNG = random.Random(13)


def starts(start: float, parts: list[tuple[float, float]]) -> list[float]:
    """
    Angle from the start of the ring at which each item begins, and the full turn as the last value.
    """
    out, at = [], 0.0
    for width, gap in parts:
        out.append(at)
        at += width + gap
    out.append(at)
    return out


def parts_cut(begins: list[float], parts: list[tuple[float, float]], pieces: int) -> list[float]:
    count = len(parts)
    out = []
    for piece in range(1, pieces):
        first = -(-piece * count // pieces)
        end = begins[first - 1] + parts[first - 1][0]
        out.append((end + begins[first]) / 2)
    return out


def running_gap(one: list[float], two: list[float]) -> float:
    """
    Largest difference between the shares of items begun, over the angles where either ring begins an item.
    """
    a, b = one[:-1], two[:-1]
    worst = 0.0
    for angle in a + b:
        left = sum(value <= angle for value in a) / len(a)
        right = sum(value <= angle for value in b) / len(b)
        worst = max(worst, abs(left - right))
    return worst


def main() -> None:
    data = {name: cuts.spans(name) for name in ("ring1", "ring3", "ring4")}
    for one, two in (("ring1", "ring3"), ("ring1", "ring4"), ("ring3", "ring4")):
        offset = (data[two][0] - data[one][0] + 180) % 360 - 180
        real_one, real_two = starts(*data[one]), starts(*data[two])
        real_two_turned = [value + offset for value in real_two]
        print(f"{one} and {two} (the start of {two} stands {offset:+.1f} deg from the start of {one})")
        real = {pieces: sum(abs(a - b) for a, b in zip(parts_cut(real_one, data[one][1], pieces), parts_cut(real_two_turned, data[two][1], pieces))) / (pieces - 1) for pieces in range(2, 9)}
        real_gap = running_gap(real_one, real_two_turned)
        null = {pieces: [] for pieces in real}
        null_gap = []
        for _ in range(DRAWS):
            first, second = data[one][1][:], data[two][1][:]
            RNG.shuffle(first)
            RNG.shuffle(second)
            begins_one = starts(0.0, first)
            begins_two = [value + offset for value in starts(0.0, second)]
            for pieces in real:
                null[pieces].append(sum(abs(a - b) for a, b in zip(parts_cut(begins_one, first, pieces), parts_cut(begins_two, second, pieces))) / (pieces - 1))
            null_gap.append(running_gap(begins_one, begins_two))
        for pieces, value in real.items():
            draws = null[pieces]
            print(f"  cut into {pieces} equal-count parts: matching cuts {value:5.2f} deg apart on average; other orders: mean {sum(draws) / DRAWS:5.2f}, as close or closer in {sum(draw <= value + 1e-9 for draw in draws) / DRAWS:.4f}")
        print(f"  largest gap between the running shares of items: {real_gap:.3f}; other orders: mean {sum(null_gap) / DRAWS:.3f}, as small or smaller in {sum(draw <= real_gap + 1e-9 for draw in null_gap) / DRAWS:.4f}")


if __name__ == "__main__":
    main()
