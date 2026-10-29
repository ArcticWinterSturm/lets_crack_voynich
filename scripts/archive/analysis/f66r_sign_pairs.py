"""
The signs before the lines of f66r taken two by two, as pairs of a setting (the chapter "Kolo je dešifrovací
pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 16; RemoteFox, 9. 10. 2026, over a colour print of
the leaf: "they are pairs of settings of the cipher machine, and for that you need pairs").

Pairs     The column of signs read down two at a time. Left out: a sign without a line of its own, and
          the sign squeezed in before a paragraph (the seventh, o). For each pair the heights of its two
          signs on the scan and the word of the left column whose height lies between them (SLACK points
          of leeway).
Touching  For each pair where its two signs stand together on the wheel of f57v as drawn: side by side on
          one ring (rings 1, 3 and 4 and the row; the letters of a mark of two or three letters count as
          side by side), one over the other on one ray, or opposite each other through the centre (ACROSS
          degrees of leeway).
Dealt     The number of pairs that touch somewhere on the wheel, beside the same number with the signs
          dealt again into pairs, DEALS times (seed SEED).

169 of the leaf is 169v of the row, 195 is taken as 172, air as the marks a and r, a doubted r as r.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_sign_pairs.py > f66r_sign_pairs_run.txt
"""

from __future__ import annotations

import random
import f66r_figure as leaf
import f57v_reading as reading
import f66r_wheel_match as match
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from dataclasses import dataclass

RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
SQUEEZED = (6,)
SLACK = 30
MARK = 3
ACROSS = 3.0
DEALS = 2000
SEED = 20261009
AS_ON_WHEEL = {"169": ("169v",), "195": ("172",), "air": ("a", "r")}


def main() -> None:
    rows = leaf.read_rows()
    signs, words = rows["znak"], rows["slovo"]
    kept, pairs = column_pairs(rows)
    left_out = [f"{place + 1}. {match.shown(signs[place].text)}" for place in range(len(signs)) if place not in kept]
    print(f"{len(signs)} signs, left out: {', '.join(left_out)}; {len(pairs)} pairs and {len(kept) % 2} sign over\n")

    print("== the pairs and the word of the column that stands between their heights ==")
    for first, second in pairs:
        top, bottom = signs[first].middle, signs[second].middle
        beside = [f"{word.text} ({word.middle:.0f})" for word in words if top - SLACK <= word.middle <= bottom + SLACK]
        print(f"  {match.shown(signs[first].text):<4} {match.shown(signs[second].text):<4} {top:5.0f} to {bottom:5.0f}   {', '.join(beside) or '-'}")
    print()

    places = places_on_wheel(virtual.Wheel(reading.joined(turntable.ring_items())))
    read = [(match.shown(signs[first].text), match.shown(signs[second].text)) for first, second in pairs]
    print("== where the two signs of a pair stand together on the wheel ==")
    for one, other in read:
        print(f"  {one:<4} {other:<4} {'; '.join(touching(one, other, places)) or '-'}")
    real = sum(bool(touching(one, other, places)) for one, other in read)
    print(f"  pairs that touch somewhere: {real} of {len(read)}\n")

    pool = [sign for pair in read for sign in pair]
    counts = []
    for number in range(DEALS):
        dealt = pool[:]
        random.Random(SEED + number).shuffle(dealt)
        counts.append(sum(bool(touching(dealt[at], dealt[at + 1], places)) for at in range(0, len(dealt), 2)))
    print(f"== the same with the signs dealt again into pairs, {DEALS} times ==")
    print(f"  as written {real}; dealt again {sum(counts) / DEALS:.2f} on average, as many or more in {sum(count >= real for count in counts)} of {DEALS}")


def column_pairs(rows: dict[str, list[leaf.Row]]) -> tuple[list[int], list[tuple[int, int]]]:
    """
    The places of the column of signs that are read (a sign without a line of its own and the squeezed one
    are left out), and those places taken two by two.
    """
    signs = rows["znak"]
    with_line = {sign for sign, line in leaf.paired_off(rows) if sign is not None and line is not None}
    kept = [place for place in range(len(signs)) if place in with_line and place not in SQUEEZED]
    return kept, [(kept[at], kept[at + 1]) for at in range(0, len(kept) - 1, 2)]


def places_on_wheel(wheel: virtual.Wheel) -> list[Place]:
    """
    Every single letter of the wheel with its ring, its place in the order of the ring and its angles; a mark
    of two or three letters is taken apart and its letters share its span evenly; a word is one place.
    """
    places = []
    for name in RINGS:
        order = 0
        for item in wheel.standing(name):
            glyphs = GLYPHS.findall(item.text.replace(" ", ""))
            if item.text.isdigit() or item.text == "169v" or len(glyphs) > MARK or (len(glyphs) == MARK and " " not in item.text):
                glyphs = [item.text]

            span = (item.end - item.start) % 360
            for at, glyph in enumerate(glyphs):
                places.append(Place(glyph, name, order, (item.start + span * at / len(glyphs)) % 360, (item.start + span * (at + 1) / len(glyphs)) % 360))
                order += 1

    return places


def touching(one: str, other: str, places: list[Place]) -> list[str]:
    found = []
    for first in AS_ON_WHEEL.get(one, (one,)):
        for second in AS_ON_WHEEL.get(other, (other,)):
            for place in places:
                if place.glyph != first:
                    continue

                for facing in places:
                    if facing.glyph != second or facing is place:
                        continue

                    how = how_together(place, facing)
                    if how:
                        found.append(f"{first} and {second} {how}")

    return list(dict.fromkeys(found))


def how_together(place: Place, facing: Place) -> str:
    if place.ring == facing.ring:
        return f"side by side on {said(place.ring)} ({place.middle:.0f}°)" if abs(place.order - facing.order) == 1 else ""

    if place.covers(facing.middle) or facing.covers(place.middle):
        return f"on one ray, {said(place.ring)} and {said(facing.ring)} ({place.middle:.0f}°)"

    if abs(virtual.apart(place.middle, facing.middle) - 180) <= ACROSS:
        return f"opposite, {said(place.ring)} {place.middle:.0f}° and {said(facing.ring)} {facing.middle:.0f}°"

    return ""


def said(ring: str) -> str:
    return "the row" if ring == virtual.ROW else f"ring {ring[-1]}"


@dataclass(frozen=True)
class Place:
    glyph: str
    ring: str
    order: int
    start: float
    end: float

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360

    def covers(self, angle: float) -> bool:
        return (angle - self.start) % 360 <= (self.end - self.start) % 360


if __name__ == "__main__":
    main()
