"""
Opponent's own recount of candidate 1 on the wheel of f57v: do the items of rings 1, 3 and 4 that carry f
stand in the half of the wheel where the ninth place of the row is f (quarters 1 and 2), and those that
carry p in the half where it is p (quarters 3 and 4)?

Printed: every item with f or p (cfh counts as f, cph as p) with its angles, the quarter of the sign of the
row nearest to its middle, and whether the rule fits; the same for the two inscriptions of the centre that
carry one (angles of the gallows read off the opponent's own cuts); then every f and p of the wheel in the
order of the angle, the row included, and how a plain rule of a sector (f from A to B clockwise, p elsewhere)
fits for the best A and B.

Controls, nothing more than "the real wheel k of n, dealt again usually so many":
  dealt     the texts of every ring dealt again among the places of that ring (the places stay), 300 times
  turned    every ring turned by an angle of its own (order and neighbours stay), 300 times
A wheel is counted by the number of its f and p items that stand in the half the rule names.

Nothing is merged. Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import random
import statistics
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from collections import Counter

ROW = "prstenec2"
RINGS = ("prstenec1", "prstenec3", "prstenec4")
KIND = re.compile(r"cph|cfh|p|f")
SAID = {"p": "p", "cph": "p", "f": "f", "cfh": "f"}
CENTRE = (("oparairdly", "p", 124.0, 131.0), ("ocfhor okear", "f", 219.0, 224.0))
TRIES = 300


def kinds(text: str) -> list[str]:
    return [SAID[found] for found in KIND.findall(text)]


def quarter_of(row: list[virtual.Standing], angle: float) -> int:
    nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, angle))
    return nearest // 17 + 1


def half_of(row: list[virtual.Standing], angle: float) -> str:
    return "f" if quarter_of(row, angle) <= 2 else "p"


def carried(rings: dict[str, list[virtual.Standing]]) -> list[tuple[str, str, virtual.Standing]]:
    return [(name, kind, item) for name in RINGS for item in rings[name] for kind in kinds(item.text)]


def fitting(row: list[virtual.Standing], rings: dict[str, list[virtual.Standing]]) -> int:
    return sum(1 for _, kind, item in carried(rings) if half_of(row, item.middle) == kind)


def dealt(rings: dict[str, list[virtual.Standing]], rng: random.Random) -> dict[str, list[virtual.Standing]]:
    out = {}
    for name in RINGS:
        texts = [item.text for item in rings[name]]
        rng.shuffle(texts)
        out[name] = [virtual.Standing(text, item.start, item.end) for text, item in zip(texts, rings[name])]
    return out


def turned(rings: dict[str, list[virtual.Standing]], rng: random.Random) -> dict[str, list[virtual.Standing]]:
    out = {}
    for name in RINGS:
        by = rng.uniform(0, 360)
        out[name] = [virtual.Standing(item.text, (item.start + by) % 360, (item.end + by) % 360) for item in rings[name]]
    return out


def sector(points: list[tuple[float, str]]) -> tuple[int, float, float]:
    """
    The best plain rule "f from A clockwise to B, p elsewhere": how many of the points it fits, A and B.
    """
    angles = sorted(angle for angle, _ in points)
    best = (0, 0.0, 0.0)
    for start in angles:
        for end in angles:
            hits = sum(1 for angle, kind in points if ((angle - start) % 360 <= (end - start) % 360) == (kind == "f"))
            if hits > best[0]:
                best = (hits, start, end)
    return best


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(ROW)
    rings = {name: wheel.standing(name) for name in RINGS}

    print("## items of rings 1, 3 and 4 that carry f or p")
    for name, kind, item in carried(rings):
        quarter = quarter_of(row, item.middle)
        print(f"  ring {name[-1]}  {item.text:<10} {kind}  {item.start:6.1f} to {item.end:6.1f}  Q{quarter}  {'fits' if half_of(row, item.middle) == kind else 'DOES NOT FIT'}")
    real = fitting(row, rings)
    total = len(carried(rings))
    print(f"  -> the real wheel: fits {real} of {total}\n")

    print("## the centre (angles of the gallows from the opponent's cuts)")
    centre_hits = 0
    for text, kind, start, end in CENTRE:
        middle = (start + end) / 2
        fits = half_of(row, middle) == kind
        centre_hits += fits
        print(f"  {text:<13} {kind}  {start:.0f} to {end:.0f}  Q{quarter_of(row, middle)}  {'fits' if fits else 'DOES NOT FIT'}")
    print(f"  -> with the centre: fits {real + centre_hits} of {total + len(CENTRE)}\n")

    points = [(item.middle, kind) for _, kind, item in carried(rings)]
    points += [(item.middle, item.text) for item in row if item.text in ("f", "p")]
    points += [((start + end) / 2, kind) for _, kind, start, end in CENTRE]
    print("## every f and p of the wheel in the order of the angle (rings, row, centre)")
    print("  " + "  ".join(f"{kind}@{angle:.0f}" for angle, kind in sorted(points)))
    by_half = sum(1 for angle, kind in points if half_of(row, angle) == kind)
    hits, start, end = sector(points)
    print(f"  the rule of the halves of the row fits {by_half} of {len(points)} (the four signs of the row fit by definition)")
    print(f"  the best plain sector (f from {start:.0f} clockwise to {end:.0f}, p elsewhere) fits {hits} of {len(points)}\n")

    rng = random.Random(57)
    for said, deal in (("dealt (texts of a ring dealt again among its places)", dealt), ("turned (every ring turned by its own angle)", turned)):
        counts = [fitting(row, deal(rings, rng)) for _ in range(TRIES)]
        spread = Counter(counts)
        print(f"## {said}, {TRIES} times")
        print(f"  real wheel {real} of {total}; usually {statistics.median(counts):.0f} of {total} (from {min(counts)} to {max(counts)}); {real} or more came {sum(1 for count in counts if count >= real)} times")
        print("  " + "  ".join(f"{count}: {spread[count]}" for count in sorted(spread)) + "\n")


if __name__ == "__main__":
    main()
