"""
Play 3: do the marks of rings 1 and 3 hang on the signs of the row the book does not write? For every
group of marks (single signs before a word) the sign of the row nearest to its first sign, with the wheel
as drawn; the same count for every turn of the ring, to see whether the drawn position is one of a kind;
and a picture of the four quarters with the marks and the signs they hang on.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import zob
import f57v_virtual_wheel as virtual
from PIL import Image

SPECIAL = {"v", "x", "169v", "170", "171", "c", "172"}
DOUBTFUL = {"r?"}
MARKS = {"v", "vs", "vo", "o", "d", "l", "g", "f", "s", "y", "a", "r", "k", "x", "sh", "yf", "172", "ar"}
NEAR = 2.7
TIGHT = 1.0


def groups(wheel: virtual.Wheel, name: str) -> list[list[virtual.Standing]]:
    """
    The marks of a ring gathered into groups of neighbours (o d, l o, d o l, ...): single signs and the
    items of two glyphs read as marks; ar counts as a mark only in ring 1 behind vs.
    """
    out: list[list[virtual.Standing]] = []
    before = None
    for item in wheel.standing(name):
        mark = item.text in MARKS and not (item.text == "ar" and (before is None or before.text != "vs"))
        if mark and out and before is not None and before is out[-1][-1]:
            out[-1].append(item)
        elif mark:
            out.append([item])
        before = item
    return out


def nearest(wheel: virtual.Wheel, angle: float) -> tuple[virtual.Standing, float]:
    row = wheel.standing(zob.ROW)
    sign = min(row, key=lambda sign: virtual.apart(sign.middle, angle))
    return sign, (angle - sign.middle + 180) % 360 - 180


def hung(wheel: virtual.Wheel, name: str, reach: float) -> int:
    count = 0
    for group in groups(wheel, name):
        sign, off = nearest(wheel, group[0].middle)
        if sign.text in SPECIAL and abs(off) <= reach:
            count += 1
    return count


def told(wheel: virtual.Wheel, name: str) -> None:
    items = wheel.standing(name)
    for group in groups(wheel, name):
        place = items.index(group[-1])
        word = items[(place + 1) % len(items)].shown
        parts = []
        for item in group:
            sign, off = nearest(wheel, item.middle)
            kind = "SPECIAL" if sign.text in SPECIAL else ("doubted" if sign.shown in DOUBTFUL else "letter")
            parts.append(f"{item.shown}@{item.middle:.1f} ~ {sign.shown}@{sign.middle:.1f} ({off:+.1f}, {kind})")
        print(f"   [{' '.join(item.shown for item in group)}] {word:<10} " + "; ".join(parts))


def turned_counts(name: str) -> None:
    tried = []
    for half in range(720):
        wheel = zob.build()
        wheel.turn(name, half / 2)
        tried.append((hung(wheel, name, TIGHT), hung(wheel, name, NEAR), half / 2))
    drawn = tried[0]
    better_tight = sorted({turn for tight, near, turn in tried if tight > drawn[0]})
    better_near = sorted({turn for tight, near, turn in tried if near > drawn[1]})
    best = max(tried)
    print(f"   as drawn: {drawn[0]} groups within {TIGHT} deg of a special sign, {drawn[1]} within {NEAR}; of 720 turns {len(better_tight)} give more of the first and {len(better_near)} more of the second; the best turn anywhere: {best[0]} and {best[1]} at {best[2]:+.1f}")


def picture() -> None:
    wheel = zob.build()
    row = wheel.standing(zob.ROW)
    sheets = []
    for quarter in range(4):
        first, last = row[quarter * 17], row[quarter * 17 + 16]
        start = first.start - 6
        span = (last.end - first.start) % 360 + 12
        sheet = zob.Sheet(wheel, start, span, per_degree=17.0, zoom=1.0, rings=(zob.OUTER, zob.ROW, zob.THIRD))
        for sign in row[quarter * 17 : quarter * 17 + 17]:
            if sign.text in SPECIAL:
                sheet.box(zob.ROW, sign.start, sign.end, colour=(123, 31, 162), width=3)
        for name in (zob.OUTER, zob.THIRD):
            for group in groups(wheel, name):
                if (group[0].middle - start) % 360 > span:
                    continue
                sign, off = nearest(wheel, group[0].middle)
                on = sign.text in SPECIAL and abs(off) <= NEAR
                colour = (220, 0, 0) if on else (0, 120, 200)
                sheet.box(name, group[0].start, group[-1].end, colour=colour, width=3)
                if on:
                    top = sheet.y(zob.OUTER, 0.75) if name == zob.OUTER else sheet.y(zob.ROW, 0.80)
                    bottom = sheet.y(zob.ROW, 0.30) if name == zob.OUTER else sheet.y(zob.THIRD, 0.25)
                    sheet.draw.line([(sheet.x(sign.middle), top), (sheet.x(sign.middle), bottom)], fill=(220, 0, 0), width=3)
        path = sheet.save(f"h03_hang_q{quarter + 1}.jpg", f"Q{quarter + 1}: ring 1 (top), row, ring 3. Violet: signs of the row the book does not write. Red: marks standing at such a sign. Blue: marks that do not.")
        sheets.append(Image.open(path))
    zob.stacked(sheets, zob.HERE / "h03_hang.jpg")


def main() -> None:
    wheel = zob.build()
    for name in (zob.THIRD, zob.OUTER):
        print(f"== ring {name[-1]}: groups of marks, the word behind, and the sign of the row nearest to every mark")
        told(wheel, name)
        found = groups(wheel, name)
        print(f"   groups: {len(found)}; first mark within {NEAR} deg of a special sign: {hung(wheel, name, NEAR)}; within {TIGHT}: {hung(wheel, name, TIGHT)}")
        turned_counts(name)
        print()
    print("== ring 4: every single sign and the sign of the row over it")
    for item in wheel.standing(zob.INNER):
        sign, off = nearest(wheel, item.middle)
        covered = [other.shown for other in wheel.standing(zob.ROW) if item.covers(other.middle)]
        print(f"   {item.shown:<8} @{item.middle:6.1f}  nearest {sign.shown:<5} ({off:+.1f})   covers: {' '.join(covered)}")
    picture()


if __name__ == "__main__":
    main()
