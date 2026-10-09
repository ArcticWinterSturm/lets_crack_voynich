"""
Play 4: the positions of ring 3 its own marks ask for. Ring 3 carries a sign of the row written by a number
twice (172, and the loop of 169 in vo) and a beak at its end; it is turned so that 172 stands under a 172 of
the row, vo under a 169v, and the beak under the first o, under the beak of the row and under every y. For
each position: under which sign of the row every mark of ring 3 stands, what the beaks of rings 1 and 4 and
the beaks of the row point at on ring 3, and which word stands on one ray on two rings. A picture of the
start of the rings for the position "172 under 172".

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import zob
import h03_hang as hang
import f57v_virtual_wheel as virtual
from PIL import Image

REACH = 2.7


def over(wheel: virtual.Wheel, angle: float) -> str:
    sign, off = hang.nearest(wheel, angle)
    return f"{sign.shown}(Q{wheel.standing(zob.ROW).index(sign) // 17 + 1},{off:+.1f})"


def same_words(wheel: virtual.Wheel) -> list[str]:
    out = []
    for item in wheel.standing(zob.THIRD):
        if len(item.text) < 2 or item.text in ("vo", "yf", "sh"):
            continue
        for name in (zob.OUTER, zob.INNER):
            for other in wheel.standing(name):
                if other.text == item.text and (virtual.apart(other.middle, item.middle) <= 4.0 or item.covers(other.middle) or other.covers(item.middle)):
                    out.append(f"{item.text} of ring 3 and of ring {name[-1]} at {other.middle:.0f}")
    return out


def told(title: str, by: float) -> virtual.Wheel:
    wheel = zob.build()
    wheel.turn(zob.THIRD, by)
    ring = wheel.standing(zob.THIRD)
    row = wheel.standing(zob.ROW)
    print(f"== {title}: ring 3 turned {by:+.1f} ({by / zob.PLACE:+.1f} places)")
    marks = [item for item in ring if item.text in ("vo", "172", "v")]
    print("   its marks: " + "; ".join(f"{item.text}@{item.middle:.0f} under {over(wheel, zob.beak_angle(item) if item.text != '172' else item.middle)}" for item in marks))
    print(f"   groups of marks at a sign the book does not write: {hang.hung(wheel, zob.THIRD, hang.TIGHT)} within a degree, {hang.hung(wheel, zob.THIRD, hang.NEAR)} within half a place")
    start = row[0]
    print(f"   at the start of the row (o at {start.middle:.0f}): ring 3 has {zob.at(wheel, zob.THIRD, start.middle)}; the beak of ring 4 (307) points at {zob.at(wheel, zob.THIRD, 307.1)}, the beak of ring 1 (309) stands over {zob.at(wheel, zob.THIRD, 309.1)}")
    print("   under the beaks of the row: " + "; ".join(f"Q{place // 17 + 1} {sign.text}: {zob.at(wheel, zob.THIRD, zob.beak_angle(sign))}" for place, sign in enumerate(row) if sign.text in ("v", "169v")))
    print("   same word on one ray: " + ("; ".join(same_words(wheel)) or "-"))
    order = sorted(ring, key=lambda item: (item.start - 304.0) % 360)
    print("   ring 3 read clockwise from the drawn line of the start: " + " ".join(item.shown for item in order[:12]))
    print()
    return wheel


def main() -> None:
    home = zob.build()
    ring = home.standing(zob.THIRD)
    row = home.standing(zob.ROW)
    beak = [item for item in ring if item.text == "v"][0]
    numbered = [item for item in ring if item.text == "172"][0]
    loop = [item for item in ring if item.text == "vo"][0]
    told("as drawn", 0.0)
    for quarter, sign in enumerate(sign for sign in row if sign.text == "172"):
        told(f"172 under the 172 of quarter {quarter + 1}", (sign.middle - numbered.middle + 180) % 360 - 180)
    for quarter, sign in enumerate(sign for sign in row if sign.text == "169v"):
        told(f"vo under the 169v of quarter {quarter + 1}", (sign.middle - loop.middle + 180) % 360 - 180)
    told("beak under the first o", (row[0].middle - beak.middle + 180) % 360 - 180)
    told("beak under the beak of the row, quarter 1", (row[4].middle - beak.middle + 180) % 360 - 180)
    for quarter, sign in enumerate(sign for sign in row if sign.text == "y"):
        told(f"beak under the y of quarter {quarter + 1}", (sign.middle - beak.middle + 180) % 360 - 180)
    told("the second best of play 3b", 108.5)

    by = (row[67].middle - numbered.middle + 180) % 360 - 180
    sheets = []
    for title, turn in (("as drawn: the row ends 172, the line of the start, ring 3 begins daiin", 0.0), (f"ring 3 turned {by:+.1f}: its 172 under the 172 of the row, its second daiin where the first stood", by)):
        wheel = zob.build()
        wheel.turn(zob.THIRD, turn)
        sheet = zob.Sheet(wheel, 284, 62, per_degree=28.0, zoom=1.0, rings=(zob.OUTER, zob.ROW, zob.THIRD, zob.INNER))
        for item in wheel.standing(zob.THIRD):
            if item.text in ("172", "v") and (item.middle - 284) % 360 < 62:
                sheet.box(zob.THIRD, item.start, item.end, colour=(220, 0, 0))
            if item.text == "daiin" and (item.middle - 284) % 360 < 62:
                sheet.box(zob.THIRD, item.start, item.end, colour=(0, 90, 220))
        for sign in wheel.standing(zob.ROW):
            if sign.text in ("172", "c") and (sign.middle - 284) % 360 < 62:
                sheet.box(zob.ROW, sign.start, sign.end, colour=(123, 31, 162))
        sheet.ray(304.0, colour=(0, 0, 0), width=1)
        sheets.append(Image.open(sheet.save(f"h04_start_{'drawn' if not turn else 'second'}.jpg", title)))
    zob.stacked(sheets, zob.HERE / "h04_second_start.jpg")


if __name__ == "__main__":
    main()
