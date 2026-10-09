"""
The opponent's turning of the centre of f57v against ring 4 once more, with the places of the glyphs of the arcs read
off the ink (ink_profile.py and the strips pas_*.jpg), not taken as evenly spaced: ring 4 stands still, the four arcs
are turned together by half a degree all the way round, and at every turn a consonant of an arc is counted when the
middle of a glyph of ring 4 is within REACH degrees of it and the two are

  same     the same glyph
  twins    the same, or both tall (k t p f), or both liquid (l, r and the hook of ring 4 read r or s)

The vowels o, a, e, i are left out. The single signs of ring 4 stand where their ink was measured
(f57v_prstence.tsv); the glyphs of its words are evenly spaced over the ink of the word, except otodal, read off the
ink. Printed for three reaches: the count as drawn, the best count more than four degrees away from the drawn turn,
the median, and how many of the 720 turns have as many as drawn or more.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from k4_turn import HOOKS
from k4_turn import apart
from k4_turn import glyphs_of

ARC_GLYPHS = {
    "otodaram": (("o", 43.2), ("t", 48.0), ("o", 50.9), ("d", 54.9), ("a", 58.5), ("r", 62.3), ("a", 66.0), ("m", 70.0)),
    "oparairdly": (("o", 124.5), ("p", 127.5), ("a", 130.5), ("r", 135.5), ("a", 138.2), ("i", 142.0), ("r", 144.2), ("d", 148.4), ("l", 151.5), ("y", 154.3)),
    "olkeedal": (("o", 197.6), ("l", 201.8), ("k", 207.6), ("e", 210.5), ("e", 212.3), ("d", 216.25), ("a", 218.4), ("l", 224.1)),
    "otardaly": (("o", 250.5), ("t", 262.0), ("a", 266.0), ("r", 276.0), ("d", 282.0), ("a", 288.5), ("l", 293.0), ("y", 301.0)),
}
OTODAL = (("o", 203.9), ("t", 209.0), ("o", 212.1), ("d", 215.5), ("a", 219.4), ("l", 222.75))
VOWELS = "oaei"
TWINS = [set("ktpf"), {"l", "r", "2"}]
STEP = 0.5
FAR = 4.0


def alike(one: str, other: str, twins: bool) -> bool:
    return one == other or (twins and any(one in group and other in group for group in TWINS))


def count(ring: list[tuple[str, float]], turn: float, reach: float, twins: bool) -> list[str]:
    found = []
    for name, glyphs in ARC_GLYPHS.items():
        for sign, angle in glyphs:
            if sign in VOWELS:
                continue
            if any(apart((angle + turn) % 360, where) <= reach and alike(sign, facing, twins) for facing, where in ring):
                found.append(f"{name}:{sign}")
    return found


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    ring: list[tuple[str, float]] = []
    for item in wheel.standing("prstenec4"):
        if item.text == "otodal":
            ring += list(OTODAL)
            continue
        hook = item.text in ("r", "s") and any(apart(item.middle, angle) < 1.0 for angle in HOOKS)
        ring += glyphs_of("2" if hook else item.text, item.start, item.end)
    turns = [place * STEP for place in range(int(360 / STEP))]
    for twins in (False, True):
        for reach in (1.5, 2.0, 2.5):
            drawn = count(ring, 0.0, reach, twins)
            counts = [len(count(ring, turn, reach, twins)) for turn in turns]
            elsewhere = max((found, turn) for found, turn in zip(counts, turns) if apart(turn, 0.0) > FAR)
            ordered = sorted(counts)
            print(f"{'same or twin' if twins else 'same':<12} reach {reach}: drawn {len(drawn)} ({' '.join(drawn)}); best elsewhere {elsewhere[0]} (at {elsewhere[1]:.1f} deg); median {ordered[len(ordered) // 2]}; turns with as many as drawn or more: {sum(1 for found in counts if found >= len(drawn))} of {len(turns)}")


if __name__ == "__main__":
    main()
