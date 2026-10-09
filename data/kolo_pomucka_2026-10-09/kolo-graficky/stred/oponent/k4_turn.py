"""
The opponent's check of K4 (an arc of the centre is the stretch of ring 4 above it wrapped into a word) by turning:
ring 4 stands still, the centre is turned by half a degree all the way round, and at every turn the glyphs of the
four arcs are laid against the glyphs of ring 4 above them.

A glyph of an arc and a glyph of ring 4 meet when their middles are within REACH degrees (the glyphs of an item
are taken as evenly spaced over its ink). Counted at every turn:
  same     the two glyphs are the same glyph
  twins    the same, or both tall (k t p f), or both liquid (l r, with the hook read r or s, and m)
Printed: the count as drawn, with the meeting glyphs, and how the drawn turn stands among all 720.

The hook of ring 4 (read r or s by the transliteration) is taken as one sign, written 2.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from k1_control import ARCS

REACH = 1.8
HOOKS = (323.23, 24.23, 69.55, 106.2, 137.35, 281.95)
TALL = set("ktpf")
LIQUID = {"l", "r", "2", "m"}
STEP = 0.5


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def glyphs_of(text: str, start: float, end: float) -> list[tuple[str, float]]:
    signs = [text] if text.isdigit() else GLYPHS.findall(text)
    span = (end - start) % 360
    return [(sign, (start + span * (place + 0.5) / len(signs)) % 360) for place, sign in enumerate(signs)]


def alike(one: str, other: str, twins: bool) -> bool:
    if one == other:
        return True
    return twins and ((one in TALL and other in TALL) or (one in LIQUID and other in LIQUID))


def meetings(ring: list[tuple[str, float]], arcs: list[tuple[str, str, float]], turn: float, twins: bool) -> list[str]:
    found = []
    for name, sign, angle in arcs:
        for facing, where in ring:
            if apart((angle + turn) % 360, where) <= REACH and alike(sign, facing, twins):
                found.append(f"{name}:{sign}/{facing}")
    return found


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    ring = []
    for item in wheel.standing("prstenec4"):
        hook = any(apart(item.middle, angle) < 1.0 for angle in HOOKS) and item.text in ("r", "s")
        ring += glyphs_of("2" if hook else item.text, item.start, item.end)
    arcs = [(name, sign, angle) for name, (start, end) in ARCS.items() for sign, angle in glyphs_of(name, start, end)]
    print(f"glyphs of ring 4: {len(ring)}; glyphs of the four arcs: {len(arcs)}")
    for twins in (False, True):
        said = "twins" if twins else "same"
        drawn = meetings(ring, arcs, 0.0, twins)
        counts = [len(meetings(ring, arcs, place * STEP, twins)) for place in range(int(360 / STEP))]
        ranked = sorted(counts, reverse=True)
        print(f"\n{said}: as drawn {len(drawn)}: {' '.join(drawn)}")
        print(f"   all {len(counts)} turns: median {sorted(counts)[len(counts) // 2]}, most {ranked[0]}; turns with as many as drawn or more: {sum(1 for count in counts if count >= len(drawn))}")
        consonants = [given for given in drawn if given.split(":")[1][0] not in "oae"]
        per_turn = [sum(1 for given in meetings(ring, arcs, place * STEP, twins) if given.split(":")[1][0] not in "oae") for place in range(int(360 / STEP))]
        print(f"   without o, a, e: as drawn {len(consonants)}: {' '.join(consonants)}; all turns median {sorted(per_turn)[len(per_turn) // 2]}, most {max(per_turn)}; as many as drawn or more: {sum(1 for count in per_turn if count >= len(consonants))}")
        best = sorted(((count, place * STEP) for place, count in enumerate(counts)), reverse=True)[:6]
        print("   best turns: " + "; ".join(f"{turn:.1f} deg {count}" for count, turn in best))


if __name__ == "__main__":
    main()
