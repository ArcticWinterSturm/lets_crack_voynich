"""
Is the seam a wheel being turned: are the starts of words after different endings one distribution, shifted?

Point 11 of "Co by teorii kola rozhodlo" in remotefox_analyza_kola.md. In the wheel theory the last glyph of the word written sets the
inner wheel, and the start of the next word is read off it. If the start is read from one ring of starts at a
place shifted by the setting, the distribution of starts after every ending is the same distribution moved
round the ring: the same shares, standing at other starts. Whatever the order on the ring, two things must
hold, and both can be checked without knowing it:

  the starts are as uneven after every ending (the same entropy);
  the shares sorted from the largest are the same after every ending.

Measure   For every common last glyph of a word (at least FLOOR pairs) the entropy of the first glyph of the
          next word inside the line, with its spread over RESAMPLES resamplings; and for every two endings the
          distance of their sorted shares (half the sum of absolute differences), against the same distance
          for two samples of those sizes drawn from one sorted distribution (their pooled one): the share of
          draws at least as far apart. A small share means the two endings cannot be one distribution shifted.
Planted   A seam made by a shift: the starts stand on a ring in a random order, every ending has its shift,
          and the start is drawn from the pooled distribution of the manuscript moved by the shift; the
          numbers of pairs per ending as in the manuscript. The test must let it pass.
Text      Five forms; hands 2 and 3 together, and 1, 2, 3. Free variants merged. Words of one glyph left out
          on both sides.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_as_shift.py > seam_as_shift_run.txt
"""

from __future__ import annotations

import math
import random
import corpus
import metrics
from collections import Counter

FLOOR = 250
RESAMPLES = 400
SHOWN = 5
HANDS = ("23", "1", "2", "3")

Rows = dict[str, list[str]]


def main() -> None:
    rng = random.Random(1)
    for stack in metrics.STACKS:
        for hands in HANDS:
            text = corpus.paragraphs(metrics.LAYERS[stack] + ("merged",), hands=hands)
            pairs = [(a[-1], b[0]) for paragraph in text for line in paragraph for a, b in zip(line, line[1:]) if len(a) > 1 and len(b) > 1]
            rows = by_ending(pairs)
            print(f"\n##### {stack}, hands {hands}: {len(pairs)} pairs")
            report("manuscript", rows, rng)
            if stack == "written":
                report("planted shift", planted(rows, rng), rng)


def by_ending(pairs: list[tuple[str, str]]) -> Rows:
    rows: Rows = {}
    for end, start in pairs:
        rows.setdefault(end, []).append(start)
    return {end: starts for end, starts in sorted(rows.items(), key=lambda row: -len(row[1])) if len(starts) >= FLOOR}


def planted(rows: Rows, rng: random.Random) -> Rows:
    pooled = Counter(start for starts in rows.values() for start in starts)
    ring = list(pooled)
    rng.shuffle(ring)
    weights = [pooled[start] for start in ring]
    out: Rows = {}
    for end, starts in rows.items():
        shift = rng.randrange(len(ring))
        moved = ring[shift:] + ring[:shift]
        out[end] = rng.choices(moved, weights=weights, k=len(starts))
    return out


def report(name: str, rows: Rows, rng: random.Random) -> None:
    print(f"  {name}")
    for end, starts in rows.items():
        low, high = spread(starts, rng)
        counts = Counter(starts)
        shares = " ".join(f"{start}:{times / len(starts):.0%}" for start, times in counts.most_common(SHOWN))
        print(f"    after -{end:3} {len(starts):5} pairs  entropy {entropy(counts):.2f} ({low:.2f} to {high:.2f})  {shares}")

    entropies = [entropy(Counter(starts)) for starts in rows.values()]
    print(f"    entropies from {min(entropies):.2f} to {max(entropies):.2f}")
    ends = list(rows)
    same = []
    for i, first in enumerate(ends):
        for second in ends[i + 1 :]:
            seen = distance(rows[first], rows[second])
            chance = as_far(rows[first], rows[second], seen, rng)
            same.append((chance, first, second, seen))
    print("    two endings as one distribution shifted (distance of the sorted shares; share of draws from one distribution at least as far):")
    for chance, first, second, seen in sorted(same, reverse=True):
        print(f"      -{first} and -{second}: {seen:.3f}  {chance:.1%}")


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(times / total * math.log2(times / total) for times in counts.values())


def spread(starts: list[str], rng: random.Random) -> tuple[float, float]:
    drawn = sorted(entropy(Counter(rng.choices(starts, k=len(starts)))) for _ in range(RESAMPLES))
    return drawn[int(0.025 * RESAMPLES)], drawn[int(0.975 * RESAMPLES) - 1]


def sorted_shares(starts: list[str]) -> list[float]:
    return sorted((times / len(starts) for times in Counter(starts).values()), reverse=True)


def distance(first: list[str], second: list[str]) -> float:
    a, b = sorted_shares(first), sorted_shares(second)
    size = max(len(a), len(b))
    a, b = a + [0.0] * (size - len(a)), b + [0.0] * (size - len(b))
    return sum(abs(x - y) for x, y in zip(a, b)) / 2


def as_far(first: list[str], second: list[str], seen: float, rng: random.Random) -> float:
    """
    The share of draws in which two samples of the sizes of the two rows, drawn from one distribution (the mean
    of their sorted shares), have sorted shares at least as far apart as the rows have.
    """
    a, b = sorted_shares(first), sorted_shares(second)
    size = max(len(a), len(b))
    pooled = [(x + y) / 2 for x, y in zip(a + [0.0] * (size - len(a)), b + [0.0] * (size - len(b)))]
    names = list(range(size))
    far = 0
    for _ in range(RESAMPLES):
        far += distance(rng.choices(names, weights=pooled, k=len(first)), rng.choices(names, weights=pooled, k=len(second))) >= seen
    return far / RESAMPLES


if __name__ == "__main__":
    main()
