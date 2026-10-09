"""
Play, nothing measured: the wheel of f57v set so that o and y stand on each other (ring 4 turned until its o
stands under the y of the row; its y then stands under the o of the row), and the first lines of f66r taken
through it bucket by bucket with the beginnings taken off.

Two ways through the wheel, the finger going clockwise from the place where o and y lock:
  in   a glyph of the word that stands by itself on ring 4 is replaced by the sign of the row above it
  out  a glyph of the word that is a sign of the row is replaced by what ring 4 has under it

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file> [ring4_item row_item]
"""

from __future__ import annotations

import sys
import word_parts
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from q_marker import read_lines
from lines import GLYPHS

ROW = "prstenec2"
INNER = "prstenec4"
REACH = 3.2
GALLOWS = ("p", "t", "k", "f")
LINES = 4


def main() -> None:
    moved, onto = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("4:o#2", "2:y#2")
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    by = wheel.align(wheel.place(moved), wheel.place(onto))
    lock = wheel.standing(wheel.place(onto)[0])[wheel.place(onto)[1]].middle
    print(f"setting: {moved} onto {onto}, ring 4 turned by {by:+.1f} degrees; the lock is at {lock:.0f} degrees\n")

    row = in_order(wheel.standing(ROW))
    inner = wheel.standing(INNER)
    print("the row and what stands under each sign (ring 4 as turned; rings 1 and 3 as drawn)")
    for place, sign in enumerate(row):
        under = [facing(wheel, name, sign.middle) for name in (INNER, "prstenec3", "prstenec1")]
        print(f"  {place // 17 + 1}.{place % 17 + 1:<2} {sign.middle:5.0f}  {sign.shown:<5} | {shown(under[0]):<8} | {shown(under[1]):<9} | {shown(under[2])}")
    print()

    text = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")][:LINES]
    for number, line in enumerate(text, 1):
        print(f"line {number}: {' '.join(line.words)}")
        finger_in, finger_out = lock, lock
        for place, word in enumerate(line.words):
            glyphs = tuple(GLYPHS.findall(word.replace(",", "")))
            ornament = ()
            if place == 0 and number == 1 and glyphs[0] in GALLOWS:
                ornament, glyphs = glyphs[:1], glyphs[1:]
            start, core, ending = word_parts.split(glyphs)
            rest = core + ending
            taken_in, finger_in = through_in(inner, row, rest, finger_in)
            taken_out, finger_out = through_out(wheel, row, rest, finger_out)
            fresh_in, _ = through_in(inner, row, rest, lock)
            fresh_out, _ = through_out(wheel, row, rest, lock)
            print(f"  {word:<10} {''.join(ornament) or '-':<2}|{''.join(start) or '-':<3}|{''.join(core) or '-':<9}|{''.join(ending) or '-':<5}  in: {taken_in:<28} out: {taken_out:<34} | from the lock each word  in: {fresh_in:<28} out: {fresh_out}")
        print()


def in_order(row: list[virtual.Standing]) -> list[virtual.Standing]:
    start = min(range(len(row)), key=lambda place: (row[place].middle - 304) % 360)
    return row[start:] + row[:start]


def facing(wheel: virtual.Wheel, name: str, angle: float) -> virtual.Standing | None:
    covering = [item for item in wheel.standing(name) if item.covers(angle)]
    if covering:
        return covering[0]

    near = sorted(wheel.standing(name), key=lambda item: virtual.apart(item.middle, angle))
    return near[0] if near and virtual.apart(near[0].middle, angle) <= REACH else None


def shown(item: virtual.Standing | None) -> str:
    return item.shown if item else "."


def ahead(angle: float, finger: float) -> float:
    return (angle - finger) % 360


def through_in(inner: list[virtual.Standing], row: list[virtual.Standing], glyphs: tuple[str, ...], finger: float) -> tuple[str, float]:
    """
    Every glyph that stands by itself on ring 4 becomes the sign of the row above the next such place clockwise.
    """
    out = []
    for glyph in glyphs:
        places = [item for item in inner if item.text == glyph]
        if not places:
            out.append(f"({glyph})")
            continue

        chosen = min(places, key=lambda item: ahead(item.middle, finger) or 360)
        finger = chosen.middle
        above = min(row, key=lambda sign: virtual.apart(sign.middle, chosen.middle))
        out.append(f"[{above.shown}]" if virtual.apart(above.middle, chosen.middle) <= REACH else "[_]")
    return "".join(out), finger


def through_out(wheel: virtual.Wheel, row: list[virtual.Standing], glyphs: tuple[str, ...], finger: float) -> tuple[str, float]:
    """
    Every glyph that is a sign of the row becomes what ring 4 has under the next such place clockwise.
    """
    out = []
    for glyph in glyphs:
        places = [sign for sign in row if sign.text in (glyph, glyph + "v")]
        if not places:
            out.append(f"({glyph})")
            continue

        chosen = min(places, key=lambda sign: ahead(sign.middle, finger) or 360)
        finger = chosen.middle
        under = facing(wheel, INNER, chosen.middle)
        out.append(f"[{under.shown}]" if under else "[_]")
    return "".join(out), finger


if __name__ == "__main__":
    main()
