"""
Opponent's check of what is left of candidate 3: do words that begin with a tall sign stand on one ray in all
three rings (1, 3 and 4)? On the wheel as drawn `karody`, `tchor` and `teodar` do. The rings are turned each
by an angle of its own, 2000 times, and the texts of each ring are dealt again, 2000 times: how often is
there a ray that crosses a word beginning with a tall sign in every one of the three rings.

Also printed: the sign of the row over that ray.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import o1_f_p_kolo as first
import o5_prvni_znak_a_e as third
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

RINGS = ("prstenec1", "prstenec3", "prstenec4")
TRIES = 2000
STEP = 0.5


def shared(rings: dict[str, list[virtual.Standing]]) -> list[float]:
    """
    The angles (by half a degree) where every ring has a word that begins with a tall sign.
    """
    tall = {name: [item for item in rings[name] if third.is_word(name, item.text) and third.kind(item.text) == "tall"] for name in RINGS}
    return [count * STEP for count in range(int(360 / STEP)) if all(any(item.covers(count * STEP) for item in tall[name]) for name in RINGS)]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing("prstenec2")
    rings = {name: wheel.standing(name) for name in RINGS}
    real = shared(rings)
    print(f"the wheel as drawn: such a ray from {real[0]:.1f} to {real[-1]:.1f} degrees" if real else "the wheel as drawn: no such ray")
    if real:
        print("  words on it: " + ", ".join(f"{item.text} (ring {name[-1]}, {item.start:.0f}-{item.end:.0f})" for name in RINGS for item in rings[name] if third.kind(item.text) == "tall" and third.is_word(name, item.text) and item.covers(real[len(real) // 2])))
        print("  signs of the row over it: " + " ".join(sign.shown for sign in row if real[0] <= sign.middle <= real[-1]))
    rng = random.Random(11)
    for said, deal in (("each ring turned by its own angle", first.turned), ("the texts of each ring dealt again", first.dealt)):
        hits = sum(1 for _ in range(TRIES) if shared(deal(rings, rng)))
        print(f"{said}: such a ray on {hits} of {TRIES} wheels")


if __name__ == "__main__":
    main()
