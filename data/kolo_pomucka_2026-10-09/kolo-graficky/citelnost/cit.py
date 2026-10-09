"""
Unwrappings of a written word into "letters of the disk" (direction "citelnost", night to 9 Oct 2026).

The working hypothesis says a written word carries one or a few letters of the disk of f57v (the row and ring
4) and the rest is a wrapper chosen by the quarter and a rewritten seam. Here are the unwrappings as plain
functions glyphs -> units, the text they are tried on, and the disk as a table. Nothing is measured against
chance; the scripts beside this file print the unwrapped text to be looked at and run the substitution solver
of the project over the stream of units.

Nothing is merged: the words are raw EVA cut into glyphs (ch, sh, cXh, a run of i is one glyph). The text is
read from corpus/tokens.tsv; "stem" is the word without the extra sign before the first word of a line.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import re
import csv
import word_parts
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from dataclasses import dataclass

Word = tuple[str, ...]

GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|.")
TOKENS = Path("corpus/tokens.tsv")
TALL = {"k": "k", "t": "t", "p": "p", "f": "f", "ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
WHOLE_ENDS = (("d", "a", "r"), ("a", "r"), ("d", "y"))
ON_DISK = ("o", "l", "d", "r", "k", "m", "f", "p", "t", "y", "s")
ROW, INNER = "prstenec2", "prstenec4"
PLACE = 360 / 68
STEP_HOME = {"k": 7, "t": 11, "p": 9, "f": 9}
ROW_SIGNS = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172")
LEAF = "f66r"
LEAF_SIGNS = ("y", "o", "s", "sh", "y", "d", "o", "f", "169", "x")
BATHS = ("f78r", 2)
RECIPES = ("f103r", 2)


def glyphs_of(word: str) -> Word:
    return tuple(GLYPHS.findall(word))


def end_item(glyphs: Word) -> tuple[str, Word]:
    """
    The end of a word as ring 4 carries it whole (aiin, dar, ar) or as the task lists it (dy), else the last
    sign; and what stands before it. ain and aiiin count as aiin.
    """
    if len(glyphs) >= 3 and glyphs[-3] == "a" and set(glyphs[-2]) == {"i"} and glyphs[-1] == "n":
        return "aiin", glyphs[:-3]

    for piece in WHOLE_ENDS:
        if glyphs[-len(piece) :] == piece:
            return "".join(piece), glyphs[: -len(piece)]

    return glyphs[-1], glyphs[:-1]


def frame(glyphs: Word) -> list[str]:
    """
    (a) The frame alone: the first sign and the end, the inside thrown away.
    """
    end, before = end_item(glyphs)
    return [before[0], end] if before else [end]


def tall_and_end(glyphs: Word) -> list[str]:
    """
    (b) The tall sign and the end; the start is the seam and goes away.
    """
    end, before = end_item(glyphs)
    tall = next((TALL[glyph] for glyph in before if glyph in TALL), None)
    return [tall, end] if tall else [end]


def end_alone(glyphs: Word) -> list[str]:
    """
    (c) The end alone, as ring 4 carries it whole.
    """
    return [end_item(glyphs)[0]]


def ending_alone(glyphs: Word) -> list[str]:
    """
    (c2) The ending alone as the project cuts it (sixteen endings); a word with none gives its last sign.
    """
    ending = word_parts.split(glyphs)[2]
    return ["".join(ending) if ending else glyphs[-1]]


def count_of_e(glyphs: Word) -> int:
    return min(3, sum(glyph == "e" for glyph in glyphs))


def core_class(glyphs: Word) -> int:
    """
    The core as a number of the quarter: 0 nothing, 1 a tall sign, 2 a bench, 3 both.
    """
    middle = word_parts.split(glyphs)[1]
    tall = any(glyph in TALL for glyph in middle)
    bench = any(glyph in ("ch", "sh") or (glyph in TALL and len(glyph) == 3) for glyph in middle)
    return tall + 2 * bench if not (tall and bench) else 3


def end_and_e(glyphs: Word) -> list[str]:
    """
    (e) One sign of the disk (the end) and the count of e as the number of the quarter: one unit.
    """
    return [f"{end_item(glyphs)[0]}{count_of_e(glyphs)}"]


def end_and_core(glyphs: Word) -> list[str]:
    """
    (e2) The end and the core (nothing, tall sign, bench, both) as the number of the quarter: one unit.
    """
    return [f"{end_item(glyphs)[0]}{core_class(glyphs)}"]


def tall_and_e(glyphs: Word) -> list[str]:
    """
    (e3) The tall sign and the count of e right after it: one unit; a word with no tall sign gives a dash.
    """
    for place, glyph in enumerate(glyphs):
        if glyph in TALL:
            after = 0
            while place + 1 + after < len(glyphs) and glyphs[place + 1 + after] == "e":
                after += 1
            return [f"{TALL[glyph]}{min(after, 3)}"]

    return ["-"]


def steps_to_axis(glyphs: Word) -> list[str]:
    """
    (f) The tall sign is a place of the row (k 7, t 11, p and f 9) and every e right after it a step toward
    the axis, place 9; the unit is the sign of the row standing there. No tall sign, no unit.
    """
    for place, glyph in enumerate(glyphs):
        if glyph in TALL:
            home = STEP_HOME[TALL[glyph]]
            after = 0
            while place + 1 + after < len(glyphs) and glyphs[place + 1 + after] == "e":
                after += 1
            there = home + after if home < 9 else home - after if home > 9 else 9
            return [ROW_SIGNS[there - 1]] if 1 <= there <= 17 else ["?"]

    return []


def inside_alone(glyphs: Word) -> list[str]:
    """
    (g) The opposite of the frame: the start (the seam) and the end go away, what is left inside is one unit.
    """
    start = word_parts.split(glyphs)[0]
    rest = glyphs[len(start) :]
    if not rest:
        return ["-"]

    before = end_item(rest)[1]
    return ["".join(before) or "-"]


def all_on_disk(glyphs: Word) -> list[str]:
    """
    (h) Every sign of the word that ring 4 carries as a sign of its own (o l d r k m f p t y s, aiin, ar); what
    the disk does not have (q, ch, sh, e, and a, i, n outside aiin and ar) goes away.
    """
    out = []
    at = 0
    while at < len(glyphs):
        if glyphs[at] == "a" and at + 2 < len(glyphs) and set(glyphs[at + 1]) == {"i"} and glyphs[at + 2] == "n":
            out.append("aiin")
            at += 3
            continue

        if glyphs[at : at + 2] == ("a", "r"):
            out.append("ar")
            at += 2
            continue

        if glyphs[at] in TALL:
            out.append(TALL[glyphs[at]])
        elif glyphs[at] in ON_DISK:
            out.append(glyphs[at])
        at += 1
    return out


UNWRAPPINGS = {
    "a_ram": frame,
    "b_vysoky_a_konec": tall_and_end,
    "c_konec": end_alone,
    "c2_koncovka": ending_alone,
    "e_konec_a_pocet_e": end_and_e,
    "e2_konec_a_jadro": end_and_core,
    "e3_vysoky_a_pocet_e": tall_and_e,
    "f_kroky_k_ose": steps_to_axis,
    "g_vnitrek": inside_alone,
    "h_vse_z_kotouce": all_on_disk,
}


def unwrapped(words: tuple[str, ...], unwrap) -> list[list[str]]:
    return [unwrap(glyphs_of(word)) for word in words]


def shown(units: list[list[str]]) -> str:
    return "  ".join("·".join(word) if word else "∅" for word in units)


def read_text_lines() -> list[TextLine]:
    """
    The paragraph text of the book line by line, words with a doubtful or rare sign left out.
    """
    lines: dict[tuple[str, str], list[dict[str, str]]] = {}
    with TOKENS.open(encoding="utf-8", newline="") as source:
        for token in csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE):
            if token["kind"] == "P":
                lines.setdefault((token["page"], token["locus"]), []).append(token)

    out = []
    for (page, locus), tokens in lines.items():
        kept = [token for token in tokens if token["noise"] == "-" and token["written"].isalpha()]
        if not kept:
            continue

        out.append(
            TextLine(
                page=page,
                locus=int(locus),
                hand=tokens[0]["hand"],
                language=tokens[0]["language"],
                opens=tokens[0]["opens"] == "1",
                words=tuple(token["written"] for token in kept),
                stems=tuple(token["stem"] if token["stem"].isalpha() else token["written"] for token in kept),
            )
        )
    return out


def paragraphs_of(lines: list[TextLine], page: str, count: int) -> list[list[TextLine]]:
    """
    The first paragraphs of a page.
    """
    out: list[list[TextLine]] = []
    for line in lines:
        if line.page != page:
            continue

        if line.opens or not out:
            out.append([])
        out[-1].append(line)
    return out[:count]


def new_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def row_sign(text: str) -> str:
    return {"169v": "169", "p": "f"}.get(text, text)


def above(wheel: virtual.Wheel, angle: float) -> tuple[int, str] | None:
    """
    The quarter (from 1) and the sign of the row on the ray of an angle; the nearest sign within half a place
    when the ray falls into a gap of the row.
    """
    row = wheel.standing(ROW)
    nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, angle))
    if not row[nearest].covers(angle) and virtual.apart(row[nearest].middle, angle) > PLACE / 2:
        return None

    return nearest // 17 + 1, row_sign(row[nearest].text)


def disk_table(turned_places: float) -> dict[str, list[tuple[int, str]]]:
    """
    Ring 4 turned clockwise by a number of places of the row: every item of the ring -> (quarter, sign of the
    row above its middle) for each of its copies, in the order of the ring as drawn.
    """
    wheel = new_wheel()
    wheel.turn(INNER, turned_places * PLACE)
    table: dict[str, list[tuple[int, str]]] = {}
    for item in wheel.standing(INNER):
        stands = above(wheel, item.middle)
        if stands is not None:
            table.setdefault(item.text, []).append(stands)
    return table


def beak_turn() -> float:
    """
    The turn of ring 4, in places of the row, that puts its beak under the first beak of the row.
    """
    wheel = new_wheel()
    return wheel.align(wheel.place("4:v"), wheel.place("2:v")) / PLACE


@dataclass(frozen=True)
class TextLine:
    page: str
    locus: int
    hand: str
    language: str
    opens: bool
    words: tuple[str, ...]
    stems: tuple[str, ...]
