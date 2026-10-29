"""
Is the sign before a line of f66r an address on the wheel of f57v? (the chapter "Kolo je dešifrovací
pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 7)

Play, nothing measured. The first line of the leaf has the sign y and begins with the first three words of
ring 3; as the wheel is drawn, the last sign of ring 3 (v) stands under the y of the fourth quarter of the
row and those three words follow it. The try: the sign of a line is a place of the row, and the line is read
off the rings from the ray of that place on, clockwise.

Lines     Every line of the leaf with its sign, and for every place of the sign (the four of the row; for a
          sign the row does not have, its places on rings 1, 3 and 4) the next AHEAD words of rings 1, 3 and
          4 from that ray on. Words of the line like one of them are listed (f66r_along_rings.likeness at
          least LIKE).
Against   For every line the most words a place of its own sign gives, beside what the places of every
          other sign of the row give for the same line. If the sign were an address, its own places would
          give more than the others.

169 of the leaf is 169v of the row, 195 is looked for as 172, f and p as either (guesses of the page).

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_sign_address.py > f66r_sign_address_run.txt
"""

from __future__ import annotations

import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
from lines import GLYPHS
from dataclasses import dataclass

ROW = virtual.ROW
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
QUARTER = 17
AHEAD = 5
LIKE = 0.6
WORD = 3


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    lines = [line for block in decoding.blocks_of_leaf() for line in block.lines if line.locus]
    print(f"{len(lines)} lines of f66r with a sign; from every place of the sign the next {AHEAD} words of each ring\n")

    for number, line in enumerate(lines, 1):
        words = ["".join(glyphs) for glyphs in line.written]
        print(f"line {number:>2}  sign {line.sign:<4} {' '.join(words)}")
        for place in places_of(wheel, line.sign):
            read = {name: ahead(wheel, name, place.angle) for name in TEXT_RINGS}
            print(f"    {place.said:<20} " + " | ".join(f"{name[-1]}: {' '.join(items)}" for name, items in read.items()))
            alike = found(words, read)
            if alike:
                print(f"    {'':<20} -> " + "  ".join(f"{word}~{item}" for word, item in alike))
        print()

    print("== the most words a place of the line's own sign gives, and what the other signs of the row give ==")
    signs = row_signs(wheel)
    for number, line in enumerate(lines, 1):
        words = ["".join(glyphs) for glyphs in line.written]
        own = most(wheel, words, line.sign)
        others = sorted(most(wheel, words, sign) for sign in signs if sign not in looked_for(line.sign))
        print(f"  line {number:>2}  sign {line.sign:<4} own {own}   others {' '.join(str(count) for count in others)}")


def places_of(wheel: virtual.Wheel, sign: str) -> list[Place]:
    wanted = looked_for(sign)
    row = from_start(wheel.standing(ROW))
    places = [Place(f"{item.shown} of quarter {at // QUARTER + 1}", item.middle) for at, item in enumerate(row) if item.text in wanted]
    if places:
        return places

    return [Place(f"{item.shown} on ring {name[-1]}", item.middle) for name in TEXT_RINGS for item in wheel.standing(name) if item.text in wanted]


def looked_for(sign: str) -> tuple[str, ...]:
    return virtual.LOOKED_FOR.get(sign, (sign, sign + "v"))


def from_start(items: list[virtual.Standing]) -> list[virtual.Standing]:
    return sorted(items, key=lambda item: (item.middle - along.DRAWN_START) % 360)


def ahead(wheel: virtual.Wheel, name: str, angle: float) -> list[str]:
    """
    The next AHEAD words of a ring from a ray on, clockwise; the word the ray crosses is the first.
    """
    items = sorted(wheel.standing(name), key=lambda item: (item.end - angle) % 360)
    return [item.text for item in items if len(GLYPHS.findall(item.text)) >= WORD and not item.text.isdigit()][:AHEAD]


def found(words: list[str], read: dict[str, list[str]]) -> list[tuple[str, str]]:
    alike = []
    for word in words:
        best, item = max((along.likeness(word, item), item) for items in read.values() for item in items)
        if best >= LIKE:
            alike.append((word, item))

    return alike


def most(wheel: virtual.Wheel, words: list[str], sign: str) -> int:
    counts = [len(found(words, {name: ahead(wheel, name, place.angle) for name in TEXT_RINGS})) for place in places_of(wheel, sign)]
    return max(counts, default=0)


def row_signs(wheel: virtual.Wheel) -> list[str]:
    signs = []
    for item in from_start(wheel.standing(ROW))[:QUARTER]:
        signs.append(item.text.removesuffix("v") if item.text == "169v" else item.text)

    return signs


@dataclass(frozen=True)
class Place:
    said: str
    angle: float


if __name__ == "__main__":
    main()
