"""
Play: read across the centre. For every item of rings 1, 3 and 4 what stands on the same diameter on the
other side (its span turned by half a circle), on every ring and in the row; and for every sign of the row
which sign of the row lies across.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import geo


def main() -> None:
    made = geo.wheel()
    print("== the row across the centre: sign -> what the row has on the same diameter")
    for place in geo.row(made):
        low, high = (place.start + 180) % 360, (place.end + 180) % 360
        facing = geo.within(made, geo.ROW, low, high, 0.25)
        told = ", ".join(f"{item.text}" for item in facing) or "gap"
        across = geo.place_at(made, (place.middle + 180) % 360, 4.0)
        shift = f"{across.place - place.place:+d}" if across else "?"
        print(f"  Q{place.quarter} {place.place:2d} {place.sign:5s} {place.middle:6.1f} -> {(place.middle + 180) % 360:6.1f}: {told:14s} shift {shift}")
    print()
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        print(f"== ring {name[-1]}: item -> across the centre")
        for item in geo.items(made, (name,)):
            low, high = (item.start + 180) % 360, (item.end + 180) % 360
            there = "  |  ".join(f"{geo.SHORT[other]}: {geo.said(geo.within(made, other, low, high))}" for other in geo.RINGS)
            print(f"  {item.text:10s} {item.start:6.1f}-{item.end:6.1f}  ->  {there}")
        print()


if __name__ == "__main__":
    main()
