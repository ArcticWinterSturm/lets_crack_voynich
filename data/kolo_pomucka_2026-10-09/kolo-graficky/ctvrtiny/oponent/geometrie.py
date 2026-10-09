"""
Geometry behind the candidate "ring 3 a quarter back" (f57v), read from the table of angles of the wheel:

1. How long the four repetitions of the row are, and how many signs of the row land on the same sign when the
   row is laid over itself a quarter on (a stiff quarter turn keeps the places only if the quarters are alike).
2. Where the items of the first quarter of ring 3 land in the fourth quarter of the row after the turn of K1:
   the place of the row over them as drawn and after the turn.
3. How many marks of ring 3 stand under a sign of the row the book does not write (v, x, c, 169 to 172), as
   drawn, after the turn of K1 and over all turns.
4. The observation of RemoteFox word for word ("the beak v of ring 3 points at y of ring 2, the beak of ring 1
   is at the o of ring 3"): every v of ring 3 put under every y of the row, and what of ring 3 then stands under
   every v of ring 1.
5. The columns of K2 with the place let half as loose again.

Nothing is tested against the book.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import sys
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).parent))
import kontroly as controls
import f57v_reading as reading
import f57v_turntable as turntable

UNWRITTEN = ("v", "x", "c", "169v", "170", "171", "172")
ROW = controls.ROW


def main() -> None:
    rings = {name: [(text.replace("@", "").replace(";", ""), start, end) for text, start, end in ring] for name, ring in reading.joined(turntable.ring_items()).items()}
    back = controls.quarter_back(rings)

    print("== 1. the four repetitions of the row")
    quarters(rings)

    print("\n== 2. the first quarter of ring 3 after the turn of K1")
    drift(rings, back)

    print("\n== 3. marks of ring 3 under signs of the row the book does not write")
    hanging(rings, back)

    print("\n== 4. the observation of RemoteFox word for word")
    beaks(rings)

    print("\n== 5. the columns of K2 with the place let looser (1.25 places)")
    controls.SAME_COLUMN = 1.25
    rng = random.Random(9102026)
    for name, keep in (("prstenec1", 0), ("prstenec3", -1)):
        found = controls.columns(rings, rings[name], True)
        counts = [len(controls.columns(rings, controls.shuffled(rings[name], rng, keep), True)) for _ in range(controls.DEALS)]
        print(f"  ring {name[-1]} as drawn: {len(found)}  {[' / '.join(group) for group in found]}")
        print(f"  ring {name[-1]} dealt again: {dict(sorted(Counter(counts).items()))}")


def quarters(rings: dict[str, list[controls.Item]]) -> None:
    row = rings[ROW]
    for quarter in range(4):
        signs = row[quarter * 17 : quarter * 17 + 17]
        after = row[(quarter * 17 + 17) % 68]
        span = (signs[-1][2] - signs[0][1]) % 360
        gap = (after[1] - signs[-1][2]) % 360
        print(f"  quarter {quarter + 1}: from {signs[0][1]:6.2f} to {signs[-1][2]:6.2f}, {span:5.2f} degrees for 17 signs ({span / 17:.2f} a place), gap to the next quarter {gap:.2f}")

    tried = []
    for step in range(-200, -159):
        turn = step * 0.5
        same = 0
        for at, item in enumerate(row):
            facing = row[(at - 17) % 68]
            if controls.apart(controls.middle(item) + turn, controls.middle(facing)) <= 1.5:
                same += 1
        tried.append((same, turn))
    best = max(tried)
    print(f"  the row turned a quarter back over itself: at most {best[0]} of 68 signs within 1.5 degrees of the same sign (turn {best[1]:+.1f}); at -90.0: {dict((turn, same) for same, turn in tried)[-90.0]}, at -87.0: {dict((turn, same) for same, turn in tried)[-87.0]}")
    for quarter in range(4):
        signs = row[quarter * 17 : quarter * 17 + 17]
        before = row[((quarter - 1) % 4) * 17 : ((quarter - 1) % 4) * 17 + 17]
        turn = (controls.middle(before[0]) - controls.middle(signs[0]) + 180) % 360 - 180
        offs = [((controls.middle(item) + turn - controls.middle(facing) + 180) % 360 - 180) for item, facing in zip(signs, before)]
        print(f"  quarter {quarter + 1} laid on quarter {(quarter - 1) % 4 + 1} with their first signs together (turn {turn:+.2f}): the last sign is {offs[-1]:+.1f} degrees off, the ninth {offs[8]:+.1f}")


def drift(rings: dict[str, list[controls.Item]], back: float) -> None:
    for text, start, end in rings["prstenec3"][:10]:
        angle = (start + ((end - start) % 360) / 2) % 360
        drawn = controls.place_of(rings, angle)
        after = controls.place_of(rings, (angle + back) % 360)
        print(f"  {text:8s} as drawn under place {drawn[1]:4.1f} of Q{drawn[0]}, after the turn under place {after[1]:4.1f} of Q{after[0]}")


def hanging(rings: dict[str, list[controls.Item]], back: float) -> None:
    marks = [item for item in rings["prstenec3"] if controls.is_mark(item[0]) or item[0].rstrip("v").isdigit()]
    print(f"  marks of ring 3: {' '.join(text for text, _, _ in marks)} ({len(marks)})")

    def hung(turn: float) -> list[str]:
        found = []
        for text, start, end in marks:
            angle = (start + ((end - start) % 360) / 2 + turn) % 360
            for sign, low, high in rings[ROW]:
                if sign in UNWRITTEN and (angle - low) % 360 <= (high - low) % 360:
                    found.append(f"{text} under {sign}")
        return found

    counts = {step * 0.5: len(hung(step * 0.5)) for step in range(-360, 360)}
    print(f"  as drawn: {len(hung(0.0))}  {hung(0.0)}")
    print(f"  after the turn of K1 ({back:+.2f}): {len(hung(back))}  {hung(back)}")
    print(f"  turns of 720 by the count: {dict(sorted(Counter(counts.values()).items()))}")
    print(f"  turns with most: {[(turn, count) for turn, count in counts.items() if count == max(counts.values())]}")


def beaks(rings: dict[str, list[controls.Item]]) -> None:
    third = [("the last v", controls.middle(rings["prstenec3"][-1]))]
    third += [("the v of vo", start + ((end - start) % 360) / 4) for text, start, end in rings["prstenec3"] if text == "vo"]
    first = [("the first v", controls.middle(rings["prstenec1"][0]))]
    first += [("the v of vs", start + ((end - start) % 360) / 4) for text, start, end in rings["prstenec1"] if text == "vs"]
    first += [("the v of v r", controls.middle(item)) for item in rings["prstenec1"][1:] if item[0] == "v"]
    glyphs = controls.letters(rings["prstenec3"], True) + controls.letters(rings["prstenec3"], False)
    for said, beak in third:
        for quarter, y in enumerate([controls.middle(item) for item in rings[ROW] if item[0] == "y"], start=1):
            turn = (y - beak + 180) % 360 - 180
            under = []
            for name, angle in first:
                near = sorted((controls.apart(where + turn, angle), glyph, text) for glyph, where, text in glyphs)[0]
                under.append(f"{name}: {near[1]} of {near[2]} ({near[0]:.1f} off)")
            print(f"  {said} of ring 3 under the y of Q{quarter} (turn {turn:+7.2f}); under ring 1, {'; '.join(under)}")


if __name__ == "__main__":
    main()
