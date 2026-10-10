"""
For every block of f66r whose signs name one common position (cycles.py, measured angles): which copy of each
sign on ring4 stands under which copy of the next sign on the row at that position, and how far off it is.

Run: python3 cycles_detail.py
"""

from __future__ import annotations

import common as c
import cycles


def main() -> None:
    wheel = c.Wheel()
    seen = set()
    for word, signs in cycles.tuples_of(c.project_leaf()):
        found = cycles.spread(wheel, signs, "angle")
        if found is None:
            continue

        again = " (same signs as an earlier block)" if signs in seen else ""
        seen.add(signs)
        print(f"{word} ({' '.join(signs)}): common turn {found[1]:.1f}, spread {found[0]:.2f}{again}")
        for at, sign in enumerate(signs):
            follower = signs[(at + 1) % len(signs)]
            best = min(((abs((wheel.turn(inner, outer, 'angle') - found[1] + 180) % 360 - 180), inner, outer) for inner in wheel.inner_places(sign) for outer in wheel.outer_places(follower)))
            off, inner, outer = best
            item, cell = c.RINGS[4][inner[1]], c.ROW[outer[1]]
            print(f"    ring4 item {inner[1]:2d} '{item['text']}' (middle {item['middle']:5.1f}) under row '{cell['sign']}' of quarter {cell['quarter'] + 1} (middle {cell['middle']:5.1f}): own turn {wheel.turn(inner, outer, 'angle'):5.1f}, off by {off:.2f}")


if __name__ == "__main__":
    main()
