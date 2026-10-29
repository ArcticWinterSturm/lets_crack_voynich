"""
Observation (found while taking the held-out result of A4 apart, so NOT a blind test): do the signs of one block
of f66r, read round as 'each sign on ring4 under the next sign on the row' (the last under the first), name ONE
position of the two wheels, all pairs holding at once? The same question for the mark groups of ring1 and ring3.

Only the wheel and the column of signs are used, no text.

For a block with signs s1..sk (k at least 2, not all equal, every sign both on ring4 and on the row) each pair
(si under s(i+1)) gives a set of turns (all copies on ring4 x all four quarters of the row). Spread = half of the
shortest arc that holds one turn of every pair. 'At once' = spread at most half a row cell (2.65 degrees): every
inner sign then stands under its outer sign.

Nulls: (b2) the signs dealt anew among the lines whose sign stands on ring4 and on the row; (c) the marks of
ring4 dealt anew among its mark places and the row signs among the row places. For the groups: (c) and the marks
of ring1 / ring3 dealt anew among their mark places.

Run: python3 cycles.py
"""

from __future__ import annotations

import random
import common as c

DRAWS = 1000
SEED = 5537
HALF_CELL = c.ROW_PITCH / 2


def spread(wheel: c.Wheel, signs: tuple[str, ...], geometry: str, cache: dict | None = None) -> tuple[float, float] | None:
    """
    (spread, turn of the best common position), or None when the signs cannot name a position.
    """
    key = (signs, geometry)
    if cache is not None and key in cache:
        return cache[key]

    found = None
    if len(signs) >= 2 and len({c.canon(sign) for sign in signs}) > 1:
        candidates: list[list[float]] = []
        for at, sign in enumerate(signs):
            inner, outer = wheel.inner_places(sign), wheel.outer_places(signs[(at + 1) % len(signs)])
            if not inner or not outer:
                candidates = []
                break

            candidates.append(sorted({round(wheel.turn(one, other, geometry), 2) for one in inner for other in outer}))
        if candidates:
            found = (360.0, 0.0)
            for turns in candidates:
                for start in turns:
                    reach = max(min((one - start) % 360 for one in other) for other in candidates)
                    if reach / 2 < found[0]:
                        found = (reach / 2, (start + reach / 2) % 360)
    if cache is not None:
        cache[key] = found
    return found


def tuples_of(blocks: list[dict]) -> list[tuple[str, tuple[str, ...]]]:
    return [(block["word"], tuple(line["sign"] for line in block["lines"])) for block in blocks]


def count(wheel: c.Wheel, tuples: list[tuple[str, tuple[str, ...]]], geometry: str, cache: dict | None = None) -> tuple[int, int]:
    found = [spread(wheel, signs, geometry, cache) for _, signs in tuples]
    return sum(one is not None and one[0] <= HALF_CELL for one in found), sum(one is not None for one in found)


def dealt_inner(rng: random.Random) -> c.Wheel:
    rings = dict(c.RINGS)
    marks = [item["text"] for item in c.RINGS[4] if item["kind"] == "mark"]
    rng.shuffle(marks)
    left = iter(marks)
    rings[4] = [{**item, "text": next(left)} if item["kind"] == "mark" else item for item in c.RINGS[4]]
    return c.Wheel(rings, c.dealt_row(c.ROW, rng))


def dealt_groups(rng: random.Random) -> c.Wheel:
    rings = dict(c.RINGS)
    for ring in (1, 3):
        marks = [item["text"] for item in c.RINGS[ring] if item["kind"] == "mark"]
        rng.shuffle(marks)
        left = iter(marks)
        rings[ring] = [{**item, "text": next(left)} if item["kind"] == "mark" else item for item in c.RINGS[ring]]
    return c.Wheel(rings, c.ROW)


def groups_of(wheel: c.Wheel) -> list[tuple[str, tuple[str, ...]]]:
    return [(f"ring{ring} {' '.join(group['signs'])}", group["glyphs"]) for ring in (1, 3) for group in wheel.groups(ring)]


def main() -> None:
    wheel = c.Wheel()
    rng = random.Random(SEED)
    for reading, blocks in (("transcript where it exists, project elsewhere", c.leaf()), ("project", c.project_leaf())):
        tuples = tuples_of(blocks)
        column = c.sign_column(blocks)
        usable = {sign for sign in column if wheel.inner_places(sign) and wheel.outer_places(sign)}
        for geometry in ("angle", "bucket"):
            print(f"BLOCKS OF THE LEAF, reading: {reading}; geometry: {geometry}")
            for word, signs in tuples:
                found = spread(wheel, signs, geometry)
                if found is not None:
                    print(f"   {word:7} {' '.join(signs):9} spread {found[0]:5.2f} at turn {found[1]:5.1f} {'AT ONCE' if found[0] <= HALF_CELL else ''}")
            real, tested = count(wheel, tuples, geometry)
            among, inner = [], []
            cache: dict = {}
            for _ in range(DRAWS):
                keys = [rng.random() for _ in column]
                among.append(count(wheel, tuples_of(c.dealt_signs_among(blocks, usable, keys)), geometry, cache))
                inner.append(count(dealt_inner(rng), tuples, geometry))
            print(f"   at once in {real} of {tested} blocks that can be tested")
            print(f"   null (b2) signs dealt among usable lines: mean {sum(one[0] for one in among) / DRAWS:.2f} of {sum(one[1] for one in among) / DRAWS:.2f} blocks; share of deals with at least {real} at once: {sum(one[0] >= real for one in among) / DRAWS:.4f}; a single block is at once in {sum(one[0] for one in among) / max(1, sum(one[1] for one in among)):.3f} of cases")
            print(f"   null (c) ring4 marks and row signs dealt: mean {sum(one[0] for one in inner) / DRAWS:.2f} of {sum(one[1] for one in inner) / DRAWS:.2f} blocks; share of deals with at least {real} at once: {sum(one[0] >= real for one in inner) / DRAWS:.4f}")
    for geometry in ("angle", "bucket"):
        tuples = groups_of(wheel)
        print(f"MARK GROUPS OF THE WHEEL; geometry: {geometry}")
        for name, signs in tuples:
            found = spread(wheel, signs, geometry)
            if found is not None:
                print(f"   {name:14} spread {found[0]:5.2f} at turn {found[1]:5.1f} {'AT ONCE' if found[0] <= HALF_CELL else ''}")
        real, tested = count(wheel, tuples, geometry)
        inner = [count(dealt_inner(rng), tuples, geometry) for _ in range(DRAWS)]
        groups = [count(wheel, groups_of(dealt_groups(rng)), geometry) for _ in range(DRAWS)]
        print(f"   at once in {real} of {tested} groups that can be tested")
        print(f"   null ring4 marks and row signs dealt: mean {sum(one[0] for one in inner) / DRAWS:.2f} of {sum(one[1] for one in inner) / DRAWS:.2f}; share with at least {real}: {sum(one[0] >= real for one in inner) / DRAWS:.4f}")
        print(f"   null marks of ring1 and ring3 dealt: mean {sum(one[0] for one in groups) / DRAWS:.2f} of {sum(one[1] for one in groups) / DRAWS:.2f}; share with at least {real}: {sum(one[0] >= real for one in groups) / DRAWS:.4f}")


if __name__ == "__main__":
    main()
