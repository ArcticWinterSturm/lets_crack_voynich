"""
Opponent, K2: the neighbours of rings 1, 3 and 4 that are a seam of T4, named, with and without a beak between.
"""

from __future__ import annotations

import o06_k2_beaks as beaks
import opp


def main() -> None:
    wheel = opp.wheel()
    for name in beaks.RINGS:
        ring = [item.text for item in wheel.standing(name)]
        for place in range(len(ring)):
            before, here = ring[place - 1], ring[place]
            if here in beaks.BEAKS:
                continue
            if before in beaks.BEAKS:
                pair = (beaks.last(ring[place - 2]), beaks.first(here))
                if pair in beaks.SEAMS:
                    print(f"ring {name[-1]}: {ring[place - 2]} [{before}] {here}   {pair[0]} -> {pair[1]}   (across a beak)")
                continue
            pair = (beaks.last(before), beaks.first(here))
            if pair in beaks.SEAMS:
                print(f"ring {name[-1]}: {before} {here}   {pair[0]} -> {pair[1]}")


if __name__ == "__main__":
    main()
