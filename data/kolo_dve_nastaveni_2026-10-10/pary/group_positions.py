"""
Question (the wheel only): if a mark group names a position of the two wheels (one of its glyphs on ring4 under
the next of its glyphs on the row), do the words that follow the group then stand over (or under) words of the
other wheel that look like them?

For every group of ring1 and ring3 with at least two glyphs and every pair of neighbouring glyphs in it, the
position is 'inner glyph under outer glyph' (4 variants: the earlier glyph inner or the later one; by angle or by
bucket; all copies of equal signs tried, the best one counts). At that position every word that follows the group
(up to the next group) is compared with the words of the other word ring whose span overlaps its own.

Measure: specific likeness = sum over the following words of the best word likeness (as in follow_tests: LCS
share, at least 0.6, free variants merged) to an overlapping word, minus the mean of the same sum over the 68
turns of one row cell. Summed over the groups. High if the claim is true.

Nulls: (c1) the marks of ring1 and ring3 dealt anew among their mark places (the words stay, the groups name
other positions); (c2) the marks of ring4 dealt anew among its mark places and the row signs among the row places
(the positions move, the groups stay). Best of the four variants corrected by the best-of-variants share.

Run: python3 group_positions.py
"""

from __future__ import annotations

import random
import common as c
from follow_tests import likeness, merged

DRAWS = 1000
SEED = 3315


def variants() -> list[tuple]:
    return [("W1", geometry, inner) for geometry in ("angle", "bucket") for inner in ("earlier", "later")]


def overlap_likeness(wheel: c.Wheel, ring: int, at: int, turn: float, geometry: str, spans: dict) -> float:
    """
    Best likeness of one word of a word ring to the words of the other word ring that overlap it at this turn.
    """
    other = 3 if ring == 1 else 1
    start, end = wheel.span(ring, at, geometry)
    shift = turn if ring == 3 else 0.0
    start, width = (start + shift) % 360, (end - start) % 360
    word = merged(wheel.rings[ring][at]["text"])
    best = 0.0
    for place, (low, high) in spans[other]:
        low = (low + (turn if other == 3 else 0.0)) % 360
        if (low - start) % 360 <= width or (start - low) % 360 <= (high - low) % 360:
            best = max(best, likeness(word, merged(wheel.rings[other][place]["text"])))
    return best


def score(variant: tuple, wheel: c.Wheel) -> tuple[float, int]:
    _, geometry, inner = variant
    spans = {ring: [(at, ((span := wheel.span(ring, at, geometry))[0], (span[0] + (span[1] - span[0]) % 360))) for at, item in enumerate(wheel.rings[ring]) if item["kind"] == "word"] for ring in (1, 3)}
    spans = {ring: [(at, (low % 360, low % 360 + (high - low))) for at, (low, high) in found] for ring, found in spans.items()}
    total, used = 0.0, 0
    for ring in (1, 3):
        for group in wheel.groups(ring):
            signs, after = group["glyphs"], group["after"]
            if len(signs) < 2 or not after:
                continue

            turns = set()
            for at in range(len(signs) - 1):
                inner_sign, outer_sign = (signs[at], signs[at + 1]) if inner == "earlier" else (signs[at + 1], signs[at])
                for one in wheel.inner_places(inner_sign):
                    for other in wheel.outer_places(outer_sign):
                        turns.add(round(wheel.turn(one, other, geometry), 2))
            if not turns:
                continue

            def at_turn(turn: float) -> float:
                return sum(overlap_likeness(wheel, ring, word, turn, geometry, spans) for word in after)

            yardstick = sum(at_turn(step * c.ROW_PITCH) for step in range(68)) / 68
            total += max(at_turn(turn) for turn in turns) - yardstick
            used += 1
    return total, used


def dealt_marks(rng: random.Random, names: tuple) -> c.Wheel:
    rings = dict(c.RINGS)
    for ring in names:
        if ring == "row":
            continue

        marks = [item["text"] for item in c.RINGS[ring] if item["kind"] == "mark"]
        rng.shuffle(marks)
        left = iter(marks)
        rings[ring] = [{**item, "text": next(left)} if item["kind"] == "mark" else item for item in c.RINGS[ring]]
    return c.Wheel(rings, c.dealt_row(c.ROW, rng) if "row" in names else c.ROW)


def main() -> None:
    wheel = c.Wheel()
    tested = variants()
    rng = random.Random(SEED)
    real = {variant: score(variant, wheel) for variant in tested}
    result: dict = {"real": {variant: real[variant][0] for variant in tested}, "units": {variant: real[variant][1] for variant in tested}, "groups dealt": {variant: [] for variant in tested}, "positions dealt": {variant: [] for variant in tested}}
    for _ in range(DRAWS):
        groups = dealt_marks(rng, (1, 3))
        positions = dealt_marks(rng, (4, "row"))
        for variant in tested:
            result["groups dealt"][variant].append(score(variant, groups)[0])
            result["positions dealt"][variant].append(score(variant, positions)[0])
    print(f"groups as positions on the wheel itself; {DRAWS} deals per null; 'groups' = groups with two glyphs, following words and a position")
    for variant in tested:
        cells = [f"{kind}: share {c.share(result['real'][variant], result[kind][variant]):.4f} (mean {sum(result[kind][variant]) / DRAWS:5.2f})" for kind in ("groups dealt", "positions dealt")]
        print(f"  {c.name_of(variant):22} groups {result['units'][variant]:2d}  score {result['real'][variant]:6.2f}   " + "   ".join(cells))
    for kind in ("groups dealt", "positions dealt"):
        best, corrected = c.best_of(result, kind, tested)
        print(f"  best-of-{len(tested)} under null '{kind}': best real share {best:.4f}, share of deals with a best share as small {corrected:.4f}")


if __name__ == "__main__":
    main()
