"""
The opponent's second look at the turning of the centre against ring 4 (k4_turn.py): the peaks of the count over
all turns, and how the drawn turn stands when the classes of twins and the reach are changed.

Classes tried:
  same        only the same glyph
  tall        the same, or both tall (k t p f)
  liquid      tall, and l with r
  hook        liquid, and the hook of ring 4 (read r or s) counted with l and r
  all         hook, and m with the liquids
Only glyphs other than o, a, e are counted (the vowels meet everywhere). A peak is the best turn within PEAK
degrees. Also the same with the items of ring 4 dealt anew among its places (SHUFFLES wheels, the centre as drawn).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from k1_control import ARCS
from k4_turn import HOOKS
from k4_turn import apart
from k4_turn import glyphs_of

STEP = 0.5
PEAK = 4.0
SHUFFLES = 200
CLASSES = {
    "same": [],
    "tall": [set("ktpf")],
    "liquid": [set("ktpf"), {"l", "r"}],
    "hook": [set("ktpf"), {"l", "r", "2"}],
    "all": [set("ktpf"), {"l", "r", "2", "m"}],
}


def alike(one: str, other: str, classes: list[set[str]]) -> bool:
    return one == other or any(one in group and other in group for group in classes)


def count(ring: list[tuple[str, float]], arcs: list[tuple[str, str, float]], turn: float, classes: list[set[str]], reach: float) -> tuple[int, dict[str, int]]:
    per_arc: dict[str, int] = {}
    for name, sign, angle in arcs:
        if sign in "oae":
            continue
        if any(apart((angle + turn) % 360, where) <= reach and alike(sign, facing, classes) for facing, where in ring):
            per_arc[name] = per_arc.get(name, 0) + 1
    return sum(per_arc.values()), per_arc


def ring_glyphs(items: list[tuple[str, float, float, bool]]) -> list[tuple[str, float]]:
    found = []
    for text, start, end, hook in items:
        found += glyphs_of("2" if hook else text, start, end)
    return found


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    items = [(item.text, item.start, item.end, any(apart(item.middle, angle) < 1.0 for angle in HOOKS) and item.text in ("r", "s")) for item in wheel.standing("prstenec4")]
    ring = ring_glyphs(items)
    arcs = [(name, sign, angle) for name, (start, end) in ARCS.items() for sign, angle in glyphs_of(name, start, end)]
    turns = [place * STEP for place in range(int(360 / STEP))]

    for said, classes in CLASSES.items():
        for reach in (1.5, 1.8, 2.2):
            drawn, per_arc = count(ring, arcs, 0.0, classes, reach)
            counts = [count(ring, arcs, turn, classes, reach)[0] for turn in turns]
            peaks = []
            for found, turn in sorted(zip(counts, turns), reverse=True):
                if all(apart(turn, other) > PEAK for _, other in peaks):
                    peaks.append((found, turn))
                if len(peaks) == 5:
                    break
            ordered = sorted(counts)
            print(f"{said:<7} reach {reach}: drawn {drawn} ({' '.join(f'{name} {found}' for name, found in per_arc.items())}); median {ordered[len(ordered) // 2]}; turns with as many or more: {sum(1 for found in counts if found >= drawn)} of {len(turns)}; peaks: {'; '.join(f'{turn:.1f} deg {found}' for found, turn in peaks)}")

    print(f"\nthe items of ring 4 dealt anew among its places ({SHUFFLES} wheels), the centre as drawn, reach 1.8")
    rng = random.Random(4)
    for said, classes in CLASSES.items():
        drawn = count(ring, arcs, 0.0, classes, 1.8)[0]
        got = []
        for _ in range(SHUFFLES):
            texts = [(text, hook) for text, _, _, hook in items]
            rng.shuffle(texts)
            dealt = ring_glyphs([(text, start, end, hook) for (text, hook), (_, start, end, _) in zip(texts, items)])
            got.append(count(dealt, arcs, 0.0, classes, 1.8)[0])
        got.sort()
        print(f"   {said:<7} real {drawn}; shuffled median {got[len(got) // 2]}, from {got[0]} to {got[-1]}; as many as real or more in {sum(1 for found in got if found >= drawn)} of {SHUFFLES}")


if __name__ == "__main__":
    main()
