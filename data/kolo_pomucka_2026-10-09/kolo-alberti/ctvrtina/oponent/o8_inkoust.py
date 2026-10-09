"""
Opponent's look at a cheap cause of "like forms stand in one sector across the rings": was the wheel of f57v
written sector by sector? If it was, the strength of the ink should rise and fall with the angle in all the
rings together (the pen is dipped, the sitting changes).

For every item of the four rings: the darkness of its ink, the median grey of its box (parchment) minus the
grey of the darkest twentieth of the box (ink). Printed by sectors of 15 degrees, a ring to a column, and for
every pair of rings in how many of the sectors both are above or both below their own middle value.

A look, not a test. Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import numpy
import itertools
import statistics
import o2_vyrezy as cuts
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image

RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
SECTOR = 15


def darkness(pixels: numpy.ndarray, name: str, item: virtual.Standing) -> float:
    inner, outer = cuts.BANDS[name]
    box = numpy.asarray(cuts.strip(pixels, inner + 15, outer - 15, item.start, item.end, 1.0).convert("L"), dtype=float)
    return float(numpy.median(box) - numpy.percentile(box, 5))


def main() -> None:
    pixels = numpy.asarray(Image.open(turntable.SCAN).convert("RGB"))
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    by_sector: dict[str, dict[int, list[float]]] = {name: {} for name in RINGS}
    for name in RINGS:
        for item in wheel.standing(name):
            by_sector[name].setdefault(int(item.middle // SECTOR), []).append(darkness(pixels, name, item))
    sectors = range(360 // SECTOR)
    table = {name: [statistics.median(by_sector[name][sector]) if sector in by_sector[name] else None for sector in sectors] for name in RINGS}
    print("sector   " + "  ".join(f"ring {name[-1]}" for name in RINGS))
    for sector in sectors:
        print(f"{sector * SECTOR:>3}-{sector * SECTOR + SECTOR:<3}  " + "  ".join(f"{table[name][sector]:6.0f}" if table[name][sector] is not None else "     -" for name in RINGS))
    middle = {name: statistics.median(value for value in table[name] if value is not None) for name in RINGS}
    print("middle   " + "  ".join(f"{middle[name]:6.0f}" for name in RINGS))
    for one, other in itertools.combinations(RINGS, 2):
        both = [sector for sector in sectors if table[one][sector] is not None and table[other][sector] is not None]
        same = sum(1 for sector in both if (table[one][sector] > middle[one]) == (table[other][sector] > middle[other]))
        print(f"rings {one[-1]} and {other[-1]}: on the same side of their middle in {same} of {len(both)} sectors")


if __name__ == "__main__":
    main()
