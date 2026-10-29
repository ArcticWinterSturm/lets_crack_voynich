"""
Does the sign before a line of f66r set the two wheels of f57v? (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 22)

The wheel as two wheels (trial 20): the inner one (rings 3 and 4) turns against the outer one (ring 1 and the
row). A line is read through them the way a cipher disc is read: every sign of the line that stands alone on
ring 4 is replaced by the sign of the row over it. If the sign before the line is the setting, the lines read
each with its own setting fall into one alphabet: the same signs of the row come out again and again. Read
with the signs dealt among the lines anew they do not.

Settings  The inner wheel is turned until its mark stands under the sign of the line in the row, in one of
          the four quarters. The mark is the first o of ring 4, the v of ring 4 or the v of ring 3. Lines
          whose sign is not in the row (s, sh, air) are left out.
Direction "ring 4 to row": a sign of the line is found alone on ring 4 and the sign of the row over it is
          read. "row to ring 4": a sign of the line is found in the row and the sign alone on ring 4 under it
          is read.
Reading   Which of several places of a sign is taken: "first" is the first clockwise from the mark;
          "walking by word" and "walking by line" go on clockwise from the place of the sign before,
          starting again at the mark at every word or only at every line.
Forms     The line as written, or with a and its strokes and closing sign as one sign (aiin and ar stand on
          ring 4 as items).
Measure   All signs of the row that come out of all lines are pooled, and the share of pairs among them
          that are the same sign is taken (the index of coincidence). Beside it the same with the signs
          dealt anew among the lines, DEALS times: the share of deals with an index at least as high.
Control   A planted leaf for every setting and reading: lines of the same lengths made of signs of the row
          drawn with uneven chances, written through the wheels at the setting of the sign of the line (one
          of the places of the sign in the row, the item of ring 4 under it), and read back the same way.
          The measure has to single the true signs out there, or it cannot see such a setting at all.

The lines: the first from the transcript of RemoteFox (papir_prepis.txt, not in the repository), the rest as
the project reads the leaf. A hundred and forty-four ways are tried, so a share under one in 144 is what chance gives once.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_setting_by_sign.py > f66r_setting_by_sign_run.txt
"""

from __future__ import annotations

import random
import f57v_reading as reading
import f66r_along_rings as along
import f57v_aligned_pair as aligned
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
import f66r_ring_stretch_of_line as stretch
from collections import Counter

MARKS = {"the first o of ring 4": ("prstenec4", "o"), "the v of ring 4": ("prstenec4", "v"), "the v of ring 3": ("prstenec3", "v")}
DIRECTIONS = ("ring 4 to row", "row to ring 4")
READINGS = ("first", "walking by word", "walking by line")
FORMS = ("as written", "merged, a with its strokes as one sign")
QUARTER = 17
WITHIN = 3.0
DEALS = 300
SEED = 20261010


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = sorted(wheel.standing(virtual.ROW), key=lambda sign: (sign.middle - along.DRAWN_START) % 360)
    letters = [(aligned.place_of(item.shown), item.middle) for item in wheel.standing("prstenec4") if figures.single(item.text) or item.text[0].isdigit() or item.text in ("ar", "aiin")]
    in_row = {aligned.place_of(sign.shown) for sign in row}
    lines = [(aligned.place_of(sign), words) for sign, words in stretch.lines_of_leaf() if aligned.place_of(sign) in in_row]
    print(f"{len(lines)} lines with a sign of the row; {len(letters)} signs alone on ring 4\n")
    print(f"{'direction':<17}{'mark':<24}{'quarter':<9}{'reading':<17}{'form':<42}{'signs out':>10}{'index':>8}{'dealt as high':>15}{'planted':>10}")

    rng = random.Random(SEED)
    shown = []
    for said, (name, text) in MARKS.items():
        mark = next(item.middle for item in wheel.standing(name) if item.text == text)
        for quarter in range(4):
            for direction in DIRECTIONS:
                tables = {aligned.place_of(sign.shown): table(letters, row, mark, (sign.middle - mark) % 360, direction) for sign in row[quarter * QUARTER : (quarter + 1) * QUARTER]}
                for form in FORMS:
                    written = [(sign, [stretch.units(word, form) for word in words]) for sign, words in lines]
                    for way in READINGS:
                        real = index([sign for sign, _ in written], written, tables, way)
                        share = dealt_share(written, tables, way, real[0], DEALS, rng)
                        made = planted(written, tables, rng)
                        seen = dealt_share(made, tables, way, index([sign for sign, _ in made], made, tables, way)[0], DEALS // 3, rng)
                        shown.append((share, direction, said, quarter + 1, way, form, real, seen))

    for share, direction, said, quarter, way, form, (found, count), seen in sorted(shown):
        print(f"{direction:<17}{said:<24}{quarter:<9}{way:<17}{form:<42}{count:>10}{found:>8.4f}{share:>15.1%}{seen:>10.1%}")


def table(letters: list[tuple[str, float]], row: list[virtual.Standing], mark: float, turn: float, direction: str) -> tuple[float, dict[str, list[tuple[float, str | None]]]]:
    """
    For one turn of the inner wheel: where the mark stands, and for every sign that is looked for its places,
    each with the sign read there on the other wheel (None at a gap).
    """
    inner = [(glyph, (angle + turn) % 360) for glyph, angle in letters]
    outer = [(aligned.place_of(sign.shown), sign.middle) for sign in row]
    sought, read = (inner, outer) if direction == DIRECTIONS[0] else (outer, inner)
    places: dict[str, list[tuple[float, str | None]]] = {}
    for glyph, at in sought:
        near, where = min(read, key=lambda other: virtual.apart(other[1], at))
        places.setdefault(glyph, []).append((at, near if virtual.apart(where, at) <= WITHIN else None))
    return (mark + turn) % 360, places


def index(signs: list[str], written: list[tuple[str, list[tuple[str, ...]]]], tables: dict[str, tuple[float, dict[str, list[tuple[float, str | None]]]]], way: str) -> tuple[float, int]:
    out: Counter[str] = Counter()
    for sign, (_, words) in zip(signs, written):
        out.update(read(words, tables[sign], way))
    count = sum(out.values())
    return (sum(n * (n - 1) for n in out.values()) / (count * (count - 1)) if count > 1 else 0.0), count


def read(words: list[tuple[str, ...]], setting: tuple[float, dict[str, list[tuple[float, str | None]]]], way: str) -> list[str]:
    """
    The signs of the row over the signs of the words on ring 4 at one setting of the inner wheel.
    """
    start, places = setting
    out = []
    finger = start
    for word in words:
        if way == "walking by word":
            finger = start
        for glyph in word:
            found = places.get(aligned.place_of(glyph))
            if not found:
                continue

            origin = start if way == "first" else finger
            finger, over = min(found, key=lambda place: (place[0] - origin - 0.01) % 360)
            if over is not None:
                out.append(over)
    return out


def dealt_share(written: list[tuple[str, list[tuple[str, ...]]]], tables: dict[str, tuple[float, dict[str, list[tuple[float, str | None]]]]], way: str, real: float, deals: int, rng: random.Random) -> float:
    as_high = 0
    for _ in range(deals):
        signs = [sign for sign, _ in written]
        rng.shuffle(signs)
        as_high += index(signs, written, tables, way)[0] >= real
    return as_high / deals


def planted(written: list[tuple[str, list[tuple[str, ...]]]], tables: dict[str, tuple[float, dict[str, list[tuple[float, str | None]]]]], rng: random.Random) -> list[tuple[str, list[tuple[str, ...]]]]:
    """
    A leaf of the same lines written through the wheels from signs of the row drawn with uneven chances.
    """
    wanted = sorted(tables)
    chances = [1 / (rank + 1) for rank in range(len(wanted))]
    made = []
    for sign, words in written:
        under: dict[str, list[str]] = {}
        for glyph, found in tables[sign][1].items():
            for _, over in found:
                if over is not None:
                    under.setdefault(over, []).append(glyph)
        line = []
        for word in words:
            drawn = [rng.choices(wanted, chances)[0] for _ in range(max(1, len(word) // 2))]
            line.append(tuple(rng.choice(under[plain]) for plain in drawn if plain in under))
        made.append((sign, line))
    return made


if __name__ == "__main__":
    main()
