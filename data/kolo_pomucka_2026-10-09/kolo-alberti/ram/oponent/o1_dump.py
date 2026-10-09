"""
The opponent's own reading of the wheel of f57v: every ring with the angle of each item and its quarter, the
table "what stands in ring 4 (and ring 3, ring 1) under each of the 17 places of the row in each quarter",
strictly (the middle of the sign of the row lies inside the ink of the item) and loosely (within 3 degrees),
and the examples T2 as the wheel gives them. Nothing is counted against chance.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import olib
import f57v_virtual_wheel as virtual


def main() -> None:
    wheel = olib.new_wheel()
    bounds = olib.quarter_bounds(wheel)
    print("quarter bounds:", " ".join(f"{bound:.1f}" for bound in bounds))
    print()
    for name in wheel.rings:
        print(name, f"({len(wheel.rings[name])} items)")
        for item in wheel.standing(name):
            print(f"  Q{olib.quarter_of(item.middle, bounds)} {item.start:7.2f} {item.middle:7.2f} {item.end:7.2f}  {item.shown}")
        print()

    row = wheel.standing(olib.ROW)
    for name in ("prstenec4", "prstenec3", "prstenec1"):
        print(f"under each place of the row: {name} (strictly | loosely extra)")
        for place in range(17):
            cells = []
            for quarter in range(4):
                sign = row[place + 17 * quarter]
                strict = olib.under(wheel, sign.middle, name, loose=False)
                loose = [text for text in olib.under(wheel, sign.middle, name) if text not in strict]
                cells.append((" ".join(strict) or "·") + (" (" + " ".join(loose) + ")" if loose else ""))
            print(f"  {place + 1:>2} {olib.plain(row[place].text):<4} " + " | ".join(f"{cell:<18}" for cell in cells))
        print()

    print("how far the middle of the nearest item of ring 4 is from the middle of each numbered sign of the row")
    inner = wheel.standing(olib.INNER)
    for place, sign in enumerate(row):
        if not sign.text.startswith("1"):
            continue

        near = sorted(inner, key=lambda item: virtual.apart(item.middle, sign.middle))[:2]
        said = "; ".join(f"{item.shown} {item.start:.1f}-{item.end:.1f} ({virtual.apart(item.middle, sign.middle):.1f} off{', covers' if item.covers(sign.middle) else ''})" for item in near)
        print(f"  Q{place // 17 + 1} {sign.text:<5} {sign.start:6.1f}-{sign.end:6.1f} middle {sign.middle:6.1f}: {said}")
    print()

    print("T2 as the wheel gives it")
    for example in olib.marked_words(wheel):
        print(f"  ring {example.ring} Q{example.quarter} ({' '.join(example.marks)}) {example.word}")


if __name__ == "__main__":
    main()
