"""
What stands on the wheel of f57v, listed for an argument about kinds of cipher aids (RemoteFox, 9 Oct 2026:
"if the whole text is enciphered, what is the cipher aid enciphered with?").

Question   What would each kind of aid need to show on the wheel (both sides of a conversion in one script;
           an open side given only by the order of places; an aid for a second step that turns one written
           form into another; a table of examples; no aid at all), and is it there among the items of the
           rings?
Measure    None. This is a listing to look at: the items of the four rings as we read them
           (f57v_reading.joined over f57v_turntable.ring_items), the row of seventeen quarter by quarter,
           which signs of the row stand alone in the other rings, every group of marks with the word after
           it, the pairs of words of the wheel that are one glyph apart, and for every pair of marks the
           places of its two signs in the row and the step from the first to the second.
Null       None, and none is claimed: nothing here is tested against chance. A count printed below is an
           inventory, not a finding. The measured statements about the wheel are on the page
           remotefox_analyza_kola.md and in ZNACKY.md.
Control    None for the same reason.
Merged     Nothing is merged: glyphs as corpus.glyphs_of(word, False) gives them (cth ckh cph cfh, ch, sh,
           a run of i, else one sign). The numbered signs of the transliteration (@169; and so on) are
           shown by their numbers and count as one sign each.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg
                python <this folder>/wheel_listed.py > <this folder>/wheel_listed_run.txt
"""

from __future__ import annotations

import re
from itertools import combinations

import corpus
import f57v_words
import f57v_reading
import f57v_turntable

ROW = "prstenec2"
TEXT_RINGS = ("prstenec1", "prstenec3")
ALL_RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
NUMBERED = re.compile(r"@(\d+);")
QUARTER = 17

Item = tuple[str, float, float]
Glyphs = tuple[str, ...]


def main() -> None:
    rings = f57v_reading.joined(f57v_turntable.ring_items())

    list_rings(rings)
    list_row(rings[ROW])
    list_signs_of_row_elsewhere(rings)
    list_mark_groups(rings)
    list_words_one_glyph_apart()
    list_steps_of_mark_pairs(rings)


def list_rings(rings: dict[str, list[Item]]) -> None:
    print("1. THE RINGS AS WE READ THEM (clockwise from the start of each ring)")

    for name in ALL_RINGS:
        kinds = [kind_of(name, text) for text, _, _ in rings[name]]
        counted = ", ".join(f"{kinds.count(kind)} {kind}" for kind in ("word", "single sign", "mark of two", "numbered sign") if kinds.count(kind))
        print(f"\n{name}: {len(rings[name])} items ({counted})")

        for text, start, end in rings[name]:
            print(f"  {start:7.2f}  {end:7.2f}  {kind_of(name, text):13s}  {shown(text)}")


def list_row(row: list[Item]) -> None:
    print("\n2. THE ROW OF SEVENTEEN, QUARTER UNDER QUARTER")
    quarters = [[shown(text) for text, _, _ in row[first : first + QUARTER]] for first in range(0, len(row), QUARTER)]

    for number, quarter in enumerate(quarters, start=1):
        print(f"  quarter {number}: " + " ".join(f"{sign:>5s}" for sign in quarter))

    differing = [place + 1 for place in range(QUARTER) if len({quarter[place] for quarter in quarters if place < len(quarter)}) > 1]
    print(f"  places where the four quarters differ: {differing or 'none'}")
    print(f"  different signs in the row: {len({sign for quarter in quarters for sign in quarter})}")


def list_signs_of_row_elsewhere(rings: dict[str, list[Item]]) -> None:
    print("\n3. SIGNS OF THE ROW THAT STAND ALONE IN THE OTHER RINGS")
    row_signs = [shown(text) for text, _, _ in rings[ROW][:QUARTER]]

    for name in ("prstenec1", "prstenec3", "prstenec4"):
        alone = [shown(text) for text, _, _ in rings[name] if kind_of(name, text) in ("single sign", "numbered sign")]
        of_row = {sign: alone.count(sign) for sign in row_signs if sign in alone or sign.rstrip("v") in alone}
        missing = [sign for sign in row_signs if sign not in alone and sign.rstrip("v") not in alone]
        outside_row = sorted({sign for sign in alone if sign not in row_signs and sign + "v" not in row_signs})
        print(f"\n  {name}: {len(alone)} single signs")
        print("    of the row, how many times: " + ", ".join(f"{sign} {times or alone.count(sign.rstrip('v'))}" for sign, times in of_row.items()))
        print("    of the row, never alone here: " + (" ".join(missing) or "none"))
        print("    alone here, not in the row: " + (" ".join(outside_row) or "none"))


def list_mark_groups(rings: dict[str, list[Item]]) -> None:
    print("\n4. GROUPS OF MARKS AND THE WORD AFTER THEM (a table of examples would be a list of these)")

    for name in TEXT_RINGS + ("prstenec4",):
        print(f"\n  {name}")

        for before, marks, after in mark_groups(name, rings[name]):
            glyphs = [glyph for mark in marks for glyph in glyphs_of(mark)]
            word = glyphs_of(after) if after else ()
            starts = bool(word) and word[0] == glyphs[0]
            ends = bool(word) and word[-1] in glyphs
            told = ("starts with the first mark" if starts else "") + (", " if starts and ends else "") + ("ends in one of the marks" if ends else "")
            print(f"    {shown(before) if before else '(start)':>10s} | {' '.join(shown(mark) for mark in marks):10s} | {shown(after) if after else '(end)':10s} {told}")


def list_words_one_glyph_apart() -> None:
    print("\n5. WORDS OF THE WHEEL ONE GLYPH APART (a second step would turn one of these into the other)")
    places = f57v_words.words_of_wheel()
    words = sorted(places)
    print(f"  different words on the wheel: {len(words)}")
    pairs = [(one, other) for one, other in combinations(words, 2) if one_apart(glyphs_of(one), glyphs_of(other))]

    for one, other in pairs:
        print(f"    {one:10s} {other:10s}  {difference(glyphs_of(one), glyphs_of(other)):22s}  {', '.join(places[one])} / {', '.join(places[other])}")

    print(f"  pairs: {len(pairs)}")


def list_steps_of_mark_pairs(rings: dict[str, list[Item]]) -> None:
    """
    One setting of two copies of the row against each other would give every pair of marks the same step.
    """
    print("\n6. PAIRS OF MARKS AS TWO PLACES OF THE ROW (one setting of two rows would give one step for all)")
    row = [shown(text) for text, _, _ in rings[ROW][:QUARTER]]
    places: dict[str, list[int]] = {}

    for place, sign in enumerate(row, start=1):
        for glyph in ("169", "v") if sign == "169v" else ("f", "p") if sign == "f" else (sign,):
            places.setdefault(glyph, []).append(place)

    print("  places of the row: " + ", ".join(f"{sign} {'/'.join(str(place) for place in found)}" for sign, found in places.items()))

    for name in TEXT_RINGS:
        for _, marks, after in mark_groups(name, rings[name]):
            glyphs = [shown(glyph) for mark in marks for glyph in glyphs_of(mark)]
            glyphs = [str(ord(glyph) - 0xE000) if len(glyph) == 1 and ord(glyph) >= 0xE000 else glyph for glyph in glyphs]

            if len(glyphs) != 2:
                continue

            first, second = (places.get(glyph, []) for glyph in glyphs)
            steps = sorted({(there - here) % QUARTER for here in first for there in second})
            told = "steps " + " or ".join(str(step) for step in steps) if steps else "no step: a sign is not in the row"
            print(f"    {name}  {' '.join(glyphs):6s} before {shown(after) or '(end)':10s}  {told}")


def mark_groups(name: str, items: list[Item]) -> list[tuple[str, list[str], str]]:
    """
    Every run of marks of a ring with the word before it and the word after it ('' at an end of the ring).
    """
    groups = []
    texts = [text for text, _, _ in items]
    place = 0

    while place < len(texts):
        if kind_of(name, texts[place]) == "word":
            place += 1
            continue

        last = place
        while last + 1 < len(texts) and kind_of(name, texts[last + 1]) != "word":
            last += 1

        groups.append((texts[place - 1] if place else "", texts[place : last + 1], texts[last + 1] if last + 1 < len(texts) else ""))
        place = last + 1

    return groups


def kind_of(name: str, text: str) -> str:
    if NUMBERED.match(text):
        return "numbered sign"

    if (name, text) in f57v_reading.RED:
        return "mark of two"

    return "single sign" if len(glyphs_of(text)) == 1 else "word"


def glyphs_of(text: str) -> Glyphs:
    return tuple(corpus.glyphs_of(NUMBERED.sub(lambda found: chr(0xE000 + int(found.group(1))), text), False))


def shown(text: str) -> str:
    return NUMBERED.sub(lambda found: found.group(1), text)


def one_apart(one: Glyphs, other: Glyphs) -> bool:
    if len(one) == len(other):
        return sum(first != second for first, second in zip(one, other)) == 1

    longer, shorter = (one, other) if len(one) > len(other) else (other, one)

    return len(longer) - len(shorter) == 1 and any(longer[:place] + longer[place + 1 :] == shorter for place in range(len(longer)))


def difference(one: Glyphs, other: Glyphs) -> str:
    if len(one) == len(other):
        place = next(place for place in range(len(one)) if one[place] != other[place])
        return f"{one[place]} / {other[place]} at place {place + 1}"

    longer, shorter = (one, other) if len(one) > len(other) else (other, one)
    place = next(place for place in range(len(longer)) if longer[:place] + longer[place + 1 :] == shorter)

    return f"{longer[place]} more at place {place + 1}"


if __name__ == "__main__":
    main()
