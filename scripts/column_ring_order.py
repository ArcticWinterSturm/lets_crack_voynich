"""
Do the margin column of f49v and the ring of f57v give their shared glyphs in the same order?

The column is the six glyphs p o r y e @140 three times over; the ring is a series of seventeen glyphs four
times round. Each column glyph is given the places of the ring where a glyph of the same shape stands, the
ring is read from every one of its seventeen starting points, and the longest run of column glyphs that
keeps the order of the ring is counted. The null is every one of the 720 orders of the six glyphs, counted
the same way, so nothing is drawn at random.

Three ways of matching the shapes are run, since the match is the weak point:
- seen: what the scans show (r of the first cycle is place 4, @192 of the second and third is place 12,
  e is place 16, the arc @140 has no partner),
- loose: r may be either place 4 or place 12,
- arc: as loose, with the arc taken for @172 at place 17, which the scans do not support.

Run from the project root: uv run python scripts/column_ring_order.py
"""

from __future__ import annotations

from itertools import permutations

RING = ["o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;v", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
COLUMN = ["p", "o", "r", "y", "e", "@140;"]
MATCHES = {
    "seen, first cycle (r at 4)": {"p": [9], "o": [1], "r": [4], "y": [15], "e": [16], "@140;": []},
    "seen, later cycles (@192 at 12)": {"p": [9], "o": [1], "r": [12], "y": [15], "e": [16], "@140;": []},
    "loose (r at 4 or 12)": {"p": [9], "o": [1], "r": [4, 12], "y": [15], "e": [16], "@140;": []},
    "arc (@140 taken for @172)": {"p": [9], "o": [1], "r": [4, 12], "y": [15], "e": [16], "@140;": [17]},
}


def main() -> None:
    print("  ring:   " + " ".join(f"{i + 1}:{g}" for i, g in enumerate(RING)))
    print("  column: " + " ".join(COLUMN))
    for title, places in MATCHES.items():
        real, start = best(COLUMN, places)
        scores = [best(list(order), places)[0] for order in permutations(COLUMN)]
        shared = sum(1 for glyph in COLUMN if places[glyph])
        as_good = sum(score >= real for score in scores)
        print(f"\n  {title}")
        print(f"     glyphs with a partner in the ring: {shared} of {len(COLUMN)}")
        print(f"     in the order of the ring: {real} (ring read from place {start})")
        print(f"     orders of the six as good or better: {as_good} of {len(scores)} = {as_good / len(scores):.3f}")
        for value in sorted(set(scores)):
            print(f"        {value} in order: {scores.count(value)} orders")


def best(order: list[str], places: dict[str, list[int]]) -> tuple[int, int]:
    result = (0, 1)
    for start in range(1, len(RING) + 1):
        length = longest(order, places, start)
        if length > result[0]:
            result = (length, start)
    return result


def longest(order: list[str], places: dict[str, list[int]], start: int) -> int:
    ends: dict[int, int] = {}
    for glyph in order:
        new = dict(ends)
        for place in places[glyph]:
            turned = (place - start) % len(RING)
            before = max((length for last, length in ends.items() if last < turned), default=0)
            new[turned] = max(new.get(turned, 0), before + 1)
        ends = new
    return max(ends.values(), default=0)


if __name__ == "__main__":
    main()
