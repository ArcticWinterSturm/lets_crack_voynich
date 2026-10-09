"""
The opponent's look at the register of the layers of the wheel of f57v: one layer stands still, another is turned by
half a degree all the way round, and at every turn the glyphs of the two are laid against each other (a glyph of
one and a glyph of the other meet when their middles are within REACH degrees; the glyphs of an item are taken as
evenly spaced over its ink). Counted: meetings of the same glyph, and of the same glyph or a twin (both tall,
k t p f; both liquid, l r and the hook of ring 4). The vowels o, a, e are left out.

Pairs of layers: the arcs of the centre against ring 4, against ring 3 and against the row; ring 4 against ring 3;
ring 3 against the row; ring 4 against the row. Printed for each: the count as drawn with the meetings, the median
over all turns, the best other peaks, and how many turns have as many as drawn or more.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from k1_control import ARCS
from k4_turn import HOOKS
from k4_turn import apart
from k4_turn import glyphs_of

STEP = 0.5
REACH = 1.8
PEAK = 4.0
TWINS = [set("ktpf"), {"l", "r", "2"}]
PAIRS = (("arcs", "prstenec4"), ("arcs", "prstenec3"), ("arcs", "prstenec2"), ("prstenec4", "prstenec3"), ("prstenec3", "prstenec2"), ("prstenec4", "prstenec2"), ("prstenec1", "prstenec2"), ("prstenec1", "prstenec3"))


def layer(wheel: virtual.Wheel, name: str) -> list[tuple[str, str, float]]:
    if name == "arcs":
        return [(text, sign, angle) for text, (start, end) in ARCS.items() for sign, angle in glyphs_of(text, start, end)]
    found = []
    for item in wheel.standing(name):
        hook = name == "prstenec4" and item.text in ("r", "s") and any(apart(item.middle, angle) < 1.0 for angle in HOOKS)
        text = "2" if hook else item.text.removesuffix("v") if name == "prstenec2" and item.text == "169v" else item.text
        found += [(item.text, sign, angle) for sign, angle in glyphs_of(text, item.start, item.end)]
    return found


def alike(one: str, other: str, twins: bool) -> bool:
    return one == other or (twins and any(one in group and other in group for group in TWINS))


def meetings(moved: list[tuple[str, str, float]], still: list[tuple[str, str, float]], turn: float, twins: bool) -> list[str]:
    found = []
    for text, sign, angle in moved:
        if sign in "oae":
            continue
        for facing_text, facing, where in still:
            if apart((angle + turn) % 360, where) <= REACH and alike(sign, facing, twins):
                found.append(f"{text}:{sign}/{facing_text}:{facing}")
                break
    return found


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    turns = [place * STEP for place in range(int(360 / STEP))]
    for moved_name, still_name in PAIRS:
        moved, still = layer(wheel, moved_name), layer(wheel, still_name)
        print(f"\n== {moved_name} turned against {still_name}")
        for twins in (False, True):
            drawn = meetings(moved, still, 0.0, twins)
            counts = [len(meetings(moved, still, turn, twins)) for turn in turns]
            peaks = []
            for found, turn in sorted(zip(counts, turns), reverse=True):
                if apart(turn, 0.0) > PEAK and all(apart(turn, other) > PEAK for _, other in peaks):
                    peaks.append((found, turn))
                if len(peaks) == 4:
                    break
            ordered = sorted(counts)
            best_near = max(found for found, turn in zip(counts, turns) if apart(turn, 0.0) <= 1.0)
            print(f"   {'same or twin' if twins else 'same':<12}: drawn {len(drawn)} (best within one degree of drawn {best_near}); median {ordered[len(ordered) // 2]}; other peaks: {'; '.join(f'{turn:.1f} deg {found}' for found, turn in peaks)}; turns with as many as drawn or more: {sum(1 for found in counts if found >= len(drawn))} of {len(turns)}")
            print(f"                 {' '.join(drawn)}")


if __name__ == "__main__":
    main()
