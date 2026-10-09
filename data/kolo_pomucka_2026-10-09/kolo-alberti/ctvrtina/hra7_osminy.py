"""
Play, nothing measured: do the items of rings 1, 3 and 4 of f57v end at the axis of a quarter (under the
ninth sign of the row) and at the boundary of quarters, so that a ring is laid out in eight parts?

An angle is "a seam" of a ring when it falls into a gap between two items or within 1 degree of the edge
of an item. Looked at: the middle of the sign of the row at every place 1 to 17 in each quarter (four
angles per place, twelve tries with three rings) and the four boundaries of quarters (the middle of the gap
between place 17 and place 1). The count for place 9 is the question; the other places show how often a
place is a seam anyway.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import kolo

RINGS = (kolo.OUTER, kolo.THIRD, kolo.INNER)
EDGE = 1.0


def seam(wheel, ring: str, angle: float) -> str | None:
    items = wheel.standing(ring)
    for item in items:
        inside = (angle - item.start) % 360 <= (item.end - item.start) % 360
        if not inside:
            continue

        near_start = (angle - item.start) % 360 <= EDGE
        near_end = (item.end - angle) % 360 <= EDGE
        if near_start:
            return f"start of {item.shown}"
        if near_end:
            return f"end of {item.shown}"
        return None
    after = min(items, key=lambda item: (item.start - angle) % 360)
    before = min(items, key=lambda item: (angle - item.end) % 360)
    return f"gap {before.shown}|{after.shown}"


def main() -> None:
    wheel = kolo.build()
    row = kolo.cells(wheel)
    by_place = {place: [cell.middle for cell in row if cell.place == place] for place in range(1, 18)}
    bounds = []
    for quarter in (1, 2, 3, 4):
        last = [cell for cell in row if cell.quarter == quarter and cell.place == 17][0]
        first = [cell for cell in row if cell.quarter == quarter % 4 + 1 and cell.place == 1][0]
        bounds.append((last.middle + ((first.middle - last.middle) % 360) / 2) % 360)

    def told(name: str, angles: list[float]) -> None:
        hits, said = 0, []
        for ring in RINGS:
            for angle in angles:
                found = seam(wheel, ring, angle)
                hits += found is not None
                said.append(f"{ring[-1]}@{angle:.0f}:{found or '-'}")
        print(f"{name:<22} seams {hits:>2} of {len(angles) * len(RINGS)}   " + "; ".join(said))

    told("boundary of quarters", bounds)
    for place in range(1, 18):
        told(f"place {place:>2} ({row[place - 1].text})", by_place[place])


if __name__ == "__main__":
    main()
