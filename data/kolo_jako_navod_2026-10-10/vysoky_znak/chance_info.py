"""
How often three finds on the wheel come by chance, as information beside them.

1  The row's c (four rays) over a tall sign of ring 3 within REACH degrees in three quarters: ring 3 turned
   the whole way round by half a degree; the turns that give three or more.
2  The row's y over a t of ring 4 within REACH in two quarters: ring 4 turned the same way.
3  Ring 4: k right after l and t right after y (clockwise neighbours): the single signs of ring 4 dealt anew
   among their places (DEALS times).

Angles of the legs as in wheel_tall.py.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import json
import random
import wheel_tall

REACH = 2.0
DEALS = 20000


def main() -> None:
    pack = json.loads(wheel_tall.PACK.read_text())
    row = {sign: [item["middle"] for item in pack["row"] if item["sign"] == sign] for sign in ("c", "y")}
    ring3 = [angle for band, _, _, _, angle in wheel_tall.SIGNS if band == "ring3"]
    ring4_t = [angle for band, _, _, kind, angle in wheel_tall.SIGNS if band == "ring4" and kind == "t"]
    for name, rays, signs, wanted in (("row c over a tall sign of ring 3", row["c"], ring3, 3), ("row y over a t of ring 4", row["y"], ring4_t, 2)):
        counts = []
        for step in range(720):
            turned = [(angle + step / 2) % 360 for angle in signs]
            counts.append(sum(1 for ray in rays if any(wheel_tall.apart(ray, angle) <= REACH for angle in turned)))
        print(f"{name}: as drawn {counts[0]} of {len(rays)}; turns of the ring (720) that give {wanted} or more: {sum(1 for count in counts if count >= wanted)}")

    rng = random.Random(1)
    singles = [item["text"] for item in pack["ring4"] if item["kind"] == "mark"]
    places = [number for number, item in enumerate(pack["ring4"]) if item["kind"] == "mark"]
    texts = [item["text"] for item in pack["ring4"]]
    both = one = 0
    for _ in range(DEALS):
        dealt = list(texts)
        for place, sign in zip(places, rng.sample(singles, len(singles))):
            dealt[place] = sign
        after_l = any(dealt[number - 1] == "l" and sign == "k" for number, sign in enumerate(dealt))
        after_y = any(dealt[number - 1] == "y" and sign == "t" for number, sign in enumerate(dealt))
        both += after_l and after_y
        one += after_l or after_y
    print(f"ring 4, single signs dealt anew among their places ({len(singles)} signs): k right after l and t right after y both in {both} of {DEALS}; one of the two in {one}")
    cells = lambda dealt: (dealt[12], dealt[13], dealt[21], dealt[22])
    print("ring 4 as drawn, cells 4 and 5 of quarters 2 and 3:", cells(texts))


if __name__ == "__main__":
    main()
