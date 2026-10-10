"""
Hand run of the procedure "the sign before the line is an address on the wheel".

For every line of f66r: the items of rings 1, 3 and 4 that a word of the line carries whole (the body of the item,
that is the item without its start, of four glyphs or more, found inside a word of the line), with the angle of
the item and the places of the row that stand over it as the wheel is drawn. Then, for the lines whose sign is a
sign of the row: how far (in degrees, the shorter way round) the nearest carried item stands from the nearest of
the four copies of the sign of the line, and the same for every other sign of the row; the rank of the own sign.
Last the same count with the signs dealt anew among the lines (how many lines have their own sign nearest or
within REACH degrees).

Before the comparison both sides are made alike: t as k, f as p, sh as ch, a run of e as one e, a run of i as one
stroke, d before a final y after e left out (edy as ey), a tall sign set in a bench as bench and tall sign.
A look with a count beside it, not a test: the items are common words in part and the leaf is full of them.

Run: python3 postup_adresa.py > postup_adresa_run.txt
"""

from __future__ import annotations

import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "sev_zbytek"))

import kolo  # noqa: E402
import seamlib as s  # noqa: E402

GLYPHS = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|e+|.")
ALIKE = {"t": ("k",), "f": ("p",), "sh": ("ch",), "ckh": ("ch", "k"), "cth": ("ch", "k"), "cph": ("ch", "p"), "cfh": ("ch", "p")}
LONG = 4
REACH = 12.0
DEALS = 2000
ROW_SIGN = {"f": "f", "p": "f", "195": "172", "169": "169v"}


def alike(word: str) -> tuple[str, ...]:
    found = []
    for glyph in GLYPHS.findall(word):
        if glyph.startswith("e"):
            found.append("e")
        elif glyph.startswith("i"):
            found.append("i")
        else:
            found.extend(ALIKE.get(glyph, (glyph,)))
    if len(found) >= 3 and found[-1] == "y" and found[-2] == "d" and found[-3] == "e":
        del found[-2]
    return tuple(found)


def body(word: str) -> tuple[str, ...]:
    glyphs = alike(word)
    start, _, _ = s.word_parts.split(glyphs)
    return glyphs[len(start):]


def inside(part: tuple[str, ...], whole: tuple[str, ...]) -> bool:
    return any(whole[place : place + len(part)] == part for place in range(len(whole) - len(part) + 1))


def carried(words: list[str], items: list[kolo.Item]) -> list[tuple[kolo.Item, str]]:
    found = []
    for item in items:
        part = body(item.text)
        if len(part) < LONG:
            continue

        for word in words:
            if inside(part, alike(word)):
                found.append((item, word))
                break
    return found


def nearest(angles: list[float], places: list[float]) -> float:
    return min(kolo.apart(angle, place) for angle in angles for place in places)


def main() -> None:
    pack = kolo.pack()
    row = kolo.ring("row")
    items = [item for name in ("ring1", "ring3", "ring4") for item in kolo.ring(name) if item.kind == "word"]
    signs = sorted({sign.text for sign in row})
    where = {sign: [place.middle for place in row if place.text == sign] for sign in signs}
    where["f"] = where["f"] + where.pop("p")
    signs = sorted(where)

    lines = [(line["sign"], line["locus"], line["words"]) for block in pack["leaf_project"] for line in block["lines"] if line["words"]]
    judged = []
    print("LEAF f66r: items of the wheel carried whole by the line (body of four glyphs or more)\n")
    for sign, locus, words in lines:
        found = carried(words, items)
        print(f"  {sign:>4} {locus}")
        for item, word in sorted(found, key=lambda pair: pair[0].middle):
            over = " ".join(f"{place.text}({kolo.row_quarter(place)}.{kolo.row_place(place)})" for place in row if kolo.covers(item, place.middle, 1.0))
            print(f"         {word:14} carries {item.ring[-1]}:{item.text:10} at {item.start:5.1f}-{item.end:5.1f}   row over it: {over}")
        own = ROW_SIGN.get(sign, sign)
        if own in where and found:
            angles = [item.middle for item, _ in found]
            far = {other: nearest(angles, where[other]) for other in signs}
            rank = 1 + sum(1 for other in signs if far[other] < far[own] - 1e-9)
            judged.append((locus, own, angles, far[own], rank))
            print(f"         own sign {own}: nearest item {far[own]:.1f} deg away; rank {rank} of {len(signs)} signs of the row")
        print()

    near = sum(1 for _, _, _, far, _ in judged if far <= REACH)
    first = sum(1 for _, _, _, _, rank in judged if rank == 1)
    print(f"lines with a sign of the row and at least one carried item: {len(judged)}")
    print(f"  the nearest carried item within {REACH:.0f} deg of a copy of the own sign: {near}")
    print(f"  the own sign is the nearest sign of the row (rank 1): {first}")

    rng = random.Random(57)
    dealt_near, dealt_first = [], []
    for _ in range(DEALS):
        given = [own for _, own, _, _, _ in judged]
        rng.shuffle(given)
        count_near = count_first = 0
        for (_, _, angles, _, _), own in zip(judged, given):
            far = {other: nearest(angles, where[other]) for other in signs}
            count_near += far[own] <= REACH
            count_first += not any(far[other] < far[own] - 1e-9 for other in signs)
        dealt_near.append(count_near)
        dealt_first.append(count_first)
    print(f"  signs dealt anew among these lines, {DEALS} deals: within {REACH:.0f} deg on average {sum(dealt_near) / DEALS:.1f}, as many or more in {sum(1 for count in dealt_near if count >= near)} deals")
    print(f"  rank 1 on average {sum(dealt_first) / DEALS:.1f}, as many or more in {sum(1 for count in dealt_first if count >= first)} deals")


if __name__ == "__main__":
    main()
