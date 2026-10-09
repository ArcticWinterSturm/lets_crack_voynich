"""
The count of trial 7 given how many signs stand under 171: two checks that keep which signs are neighbours.

Slid      The same places of the single signs, and in every ring the texts of its single signs carried along
          the ring by some number of places (every combination of the three rings, all of them): the nine
          places under 171 stay, the pairs of neighbours stay, the signs in the places change.
Turned    Rings 1, 3 and 4 each turned by a random angle, TURNS times; only the settings with as many places
          under the four cells of 171 as the wheel as drawn has.

The leaf stays as it is in both.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/given_places.py
"""

from __future__ import annotations

import kolo
import places
import random
import itertools

NUMBER = "171"
TURNS = 60000
SEED = 7171


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    blocks = kolo.leaf_blocks()
    windows = kolo.places_of(wheel, NUMBER)
    real = places.measured(blocks, windows, signs)
    print(f"as drawn: {places.said(real)}\n")

    by_ring = {name: [item for item in signs if item.ring == name] for name in kolo.SIGN_RINGS}
    slid = []
    for shifts in itertools.product(*(range(len(by_ring[name])) for name in kolo.SIGN_RINGS)):
        if not any(shifts):
            continue

        again = [kolo.Placed(item.ring, found[(place + shift) % len(found)].text, item.start, item.end) for name, shift in zip(kolo.SIGN_RINGS, shifts) for found in [by_ring[name]] for place, item in enumerate(found)]
        slid.append(places.measured(blocks, windows, again))
    places.summed_up("texts of the single signs carried along each ring, every combination", real, slid)

    rng = random.Random(SEED)
    crowded = []
    for _ in range(TURNS):
        again = kolo.single_signs(places.turned(wheel, {name: rng.uniform(0, 360) for name in kolo.SIGN_RINGS}))
        if len(kolo.standing_under(windows, again, kolo.either_middle)) >= real.places:
            crowded.append(places.measured(blocks, windows, again))
    places.summed_up(f"rings turned at random, the settings with {real.places} places or more under 171 (of {TURNS})", real, crowded)


if __name__ == "__main__":
    main()
