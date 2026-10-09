"""
The opponent's check of K5 (the line of a quarter cuts off the outer glyph of a word): the four bounds of the
quarters moved together by half a degree all the way round a quarter.

At every shift: the items of rings 1, 3, 4 of two glyphs and more and the four arcs of the centre that a bound
crosses, and how many of them have the bound on their first glyph or on their last two (the searcher's "first or
last glyph, or breaks before the ending"; the glyphs of an item taken as evenly spaced over its ink). Also how many
bounds fall into a gap between two items of rings 1 and 3 (eight places: four bounds, two rings).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from k1_control import ARCS
from k1_control import BOUNDS

STEP = 0.5
QUARTER = 90.0


def crossed(items: list[tuple[str, float, float]], bounds: list[float]) -> tuple[int, int, list[str]]:
    crossing = fitting = 0
    said = []
    for text, start, end in items:
        signs = GLYPHS.findall(text)
        span = (end - start) % 360
        for bound in bounds:
            into = (bound - start) % 360
            if not 0 < into < span:
                continue
            crossing += 1
            place = into / span * len(signs)
            fits = place < 1 or place > len(signs) - 2
            fitting += fits
            cut = int(place)
            said.append(f"{''.join(signs[:cut])}|{''.join(signs[cut:])}{'' if fits else ' (no)'}")
    return crossing, fitting, said


def in_gaps(rings: dict[str, list[tuple[str, float, float]]], bounds: list[float]) -> int:
    return sum(1 for name in ("prstenec1", "prstenec3") for bound in bounds if not any(0 <= (bound - start) % 360 <= (end - start) % 360 for _, start, end in rings[name]))


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    rings = {name: [(item.text, item.start, item.end) for item in wheel.standing(name)] for name in ("prstenec1", "prstenec3", "prstenec4")}
    items = [given for found in rings.values() for given in found if len(GLYPHS.findall(given[0])) >= 2 and not given[0].isdigit()]
    items += [(name, start, end) for name, (start, end) in ARCS.items()]

    crossing, fitting, said = crossed(items, list(BOUNDS))
    print(f"as drawn: {fitting} of {crossing} items a bound crosses have it on the first glyph or the last two: {' '.join(said)}")
    print(f"as drawn: bounds in a gap between items of rings 1 and 3: {in_gaps(rings, list(BOUNDS))} of 8")

    shares = []
    gaps = []
    for place in range(1, int(QUARTER / STEP)):
        moved = [(bound + place * STEP) % 360 for bound in BOUNDS]
        some, good, _ = crossed(items, moved)
        shares.append((good, some))
        gaps.append(in_gaps(rings, moved))
    total = sum(some for _, some in shares)
    good = sum(found for found, _ in shares)
    as_good = sum(1 for found, some in shares if some and found / some >= fitting / crossing and found >= fitting)
    print(f"bounds moved ({len(shares)} shifts): on average {good / len(shares):.1f} of {total / len(shares):.1f} crossed items fit ({good / total:.0%}); shifts with {fitting} or more fitting: {as_good}")
    gaps.sort()
    print(f"bounds moved: bounds in a gap of rings 1 and 3: median {gaps[len(gaps) // 2]} of 8, from {gaps[0]} to {gaps[-1]}; shifts with as many as drawn or more: {sum(1 for found in gaps if found >= in_gaps(rings, list(BOUNDS)))}")
    near = sum(1 for name in ("prstenec1", "prstenec3") for bound in BOUNDS if any(min((bound - start) % 360, (start - bound) % 360) <= 1.5 or min((bound - end) % 360, (end - bound) % 360) <= 1.5 for text, start, end in rings[name] if len(GLYPHS.findall(text)) >= 2))
    counts = []
    for place in range(1, int(QUARTER / STEP)):
        moved = [(bound + place * STEP) % 360 for bound in BOUNDS]
        counts.append(sum(1 for name in ("prstenec1", "prstenec3") for bound in moved if any(min((bound - start) % 360, (start - bound) % 360) <= 1.5 or min((bound - end) % 360, (end - bound) % 360) <= 1.5 for text, start, end in rings[name] if len(GLYPHS.findall(text)) >= 2)))
    counts.sort()
    print(f"a word of ring 1 or 3 begins or ends within 1.5 degrees of the bound: as drawn {near} of 8; moved median {counts[len(counts) // 2]}, from {counts[0]} to {counts[-1]}; shifts with as many or more: {sum(1 for found in counts if found >= near)} of {len(counts)}")


if __name__ == "__main__":
    main()
