"""
Does the sign before a line of f66r say where on the wheel of f57v the words of the line are taken from?
(the chapter "Kolo je dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 12)

Seen by eye first: line 11 has the sign air and the words qoty, qopchy and kardy; on ring 1 the words oty,
pchchy and karody stand round the marks a r. Trial 10 asked the same loosely (any word alike enough, five
words on from the sign) and drowned in common words. Here only words of the wheel that stand in the line
whole are taken, and the sign is looked for everywhere on the wheel, not only in the row.

Lines     Every line with its sign and the words of rings 1, 3 and 4 it holds whole: a word of the line is
          a word of the wheel when the two are the same merged (k/t, p/f, ch/sh, runs of e and i, edy as
          ey), or the same once a start (qo, q, o, y, d, s, l) is taken off the word of the line. Words of
          the wheel shorter than WORD glyphs are left out. For each the place on the wheel, and how many
          degrees it stands from the nearest place of the sign of the line.
Places    Where a sign of the leaf stands on the wheel: in the row (169 as 169v, 195 as 172, f and p as
          either), by itself on rings 1, 3 and 4, and air as the marks a and ar.
Against   For every line how many of its wheel words stand within NEAR degrees of its own sign, beside the
          same count for every other sign of the leaf. If the sign is an address, the own sign should give
          more than the others do.

Nothing is tested beyond that comparison.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_lines_from_wheel.py > f66r_lines_from_wheel_run.txt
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
STARTS = (("q", "o"), ("q",), ("o",), ("y",), ("d",), ("s",), ("l",))
AIR = ("a", "ar")
QUARTER = 17
WORD = 3
NEAR = 15


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    words = wheel_words(wheel)
    lines = [line for block in decoding.blocks_of_leaf() for line in block.lines if line.locus]
    signs = list(dict.fromkeys(line.sign for line in lines))

    print("== where the signs of the leaf stand on the wheel ==")
    for sign in signs:
        print(f"  {sign:<4} " + "  ".join(f"{place.said} {place.angle:.0f}°" for place in places_of(wheel, sign)))
    print()

    print(f"== the words of the wheel each line holds whole, and how far each stands from the sign of the line ==")
    held = []
    for number, line in enumerate(lines, 1):
        found = held_by(line, words)
        held.append(found)
        print(f"line {number:>2}  sign {line.sign:<4} {' '.join(''.join(glyphs) for glyphs in line.written)}")
        for written, item in found:
            away = apart_from(wheel, line.sign, item)
            print(f"      {written:<14} {item.text:<10} ring {item.ring[-1]}, quarter {quarter_of(wheel, item.angle)}, {item.angle:5.0f}°   {away:4.0f}° from the sign{'  *' if away <= NEAR else ''}")
    print()

    print(f"== wheel words within {NEAR}° of the line's own sign, and of every other sign of the leaf ==")
    best = 0
    for number, (line, found) in enumerate(zip(lines, held), 1):
        own = near(wheel, line.sign, found)
        others = sorted((near(wheel, sign, found) for sign in signs if sign != line.sign), reverse=True)
        best += bool(found) and own >= others[0] and own > 0
        print(f"  line {number:>2}  sign {line.sign:<4} words {len({item.text for _, item in found}):>2}   own {own}   others {' '.join(str(count) for count in others)}")
    print(f"  lines whose own sign gives at least as many as any other sign (and at least one): {best} of {sum(bool(found) for found in held)} with a wheel word")


def wheel_words(wheel: virtual.Wheel) -> list[OnWheel]:
    words = []
    for name in TEXT_RINGS:
        for item in wheel.standing(name):
            if len(GLYPHS.findall(item.text)) >= WORD and not item.text.isdigit():
                words.append(OnWheel(item.text, name, item.middle))

    return words


def held_by(line: decoding.Line, words: list[OnWheel]) -> list[tuple[str, OnWheel]]:
    """
    The words of the wheel that a line holds whole, each with the word of the line it was found in.
    """
    found = []
    for glyphs in line.written:
        written = "".join(glyphs)
        forms = forms_of(written)
        found.extend((written, item) for item in words if along.merged(item.text) in forms)

    return found


def forms_of(written: str) -> set[tuple[str, ...]]:
    whole = along.merged(written)
    forms = {whole}
    for start in STARTS:
        if whole[: len(start)] == start and len(whole) - len(start) >= WORD:
            forms.add(whole[len(start) :])

    return forms


def places_of(wheel: virtual.Wheel, sign: str) -> list[Place]:
    wanted = AIR if sign == "air" else virtual.LOOKED_FOR.get(sign, (sign, sign + "v"))
    places = [Place(f"row q{at // QUARTER + 1}", item.middle) for at, item in enumerate(from_start(wheel.standing(ROW))) if item.text in wanted]
    for name in TEXT_RINGS:
        places.extend(Place(f"ring {name[-1]}", item.middle) for item in wheel.standing(name) if item.text in wanted or (sign == "195" and item.text == "172"))

    return places


def from_start(items: list[virtual.Standing]) -> list[virtual.Standing]:
    return sorted(items, key=lambda item: (item.middle - along.DRAWN_START) % 360)


def quarter_of(wheel: virtual.Wheel, angle: float) -> int:
    row = from_start(wheel.standing(ROW))
    at = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, angle))
    return at // QUARTER + 1


def apart_from(wheel: virtual.Wheel, sign: str, item: OnWheel) -> float:
    return min((virtual.apart(place.angle, item.angle) for place in places_of(wheel, sign)), default=180.0)


def near(wheel: virtual.Wheel, sign: str, found: list[tuple[str, OnWheel]]) -> int:
    """
    How many different words of the line have a place on the wheel within NEAR degrees of a place of the sign.
    """
    return len({written for written, item in found if apart_from(wheel, sign, item) <= NEAR})


@dataclass(frozen=True)
class OnWheel:
    text: str
    ring: str
    angle: float


@dataclass(frozen=True)
class Place:
    said: str
    angle: float


if __name__ == "__main__":
    main()
