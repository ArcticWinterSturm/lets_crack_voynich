"""
Second part of the unwrappings of direction "citelnost" (night to 9 Oct 2026): the text in three forms of the
corpus, the disk read as a table (ring 4 under the row, as drawn and four places on), two unwrappings of my
own, the unwrappings that give two units for a word (to be read as consonant and vowel), and the set of
examples T1 to T3 of the task.

Nothing is merged unless a function says so. Nothing is measured against chance: these are functions
word -> units for the scripts beside this file, which print the unwrapped text and run the substitution
solver of the project over the stream of units.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import csv
import cit
import f57v_virtual_wheel as virtual

FORMS = {"stem": "stem", "standing": "standing_stem", "bucket": "bucket_stem"}
HANDS = {"B": ("2", "3"), "A": ("1",)}
ANCHOR_HOME = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "p": 9, "f": 9, "t": 11, "y": 15}
AXIS = 9
MERGED = {"t": "k", "cth": "ckh", "p": "f", "cph": "cfh", "sh": "ch"}
NOTHING = "∅"

T1 = (
    ("rary", ("y", "o")),
    ("sals", ("s", "sh")),
    ("qor", ("y", "d", "o")),
    ("dary", ("f", "169")),
    ("ykeol", ("x", "air", "d")),
    ("saly", ("sh", "y")),
    ("salf", ("f", "f")),
    ("fary", ("y", "o")),
    ("qotesy", ("d", "s", "f")),
    ("ykaly", ("c", "172")),
    ("doly", ("x", "t")),
    ("saiin", ("o", "172", "l")),
    ("qokal", ("r", "t")),
    ("qolsa", ("o", "x", "p")),
    ("raral", ("d",)),
)
T2 = (
    ("3", ("o", "d"), "okeeod"),
    ("3", ("l", "o"), "lkeeol"),
    ("3", ("y", "f"), "aros"),
    ("3", ("s", "y"), "chedaiin"),
    ("3", ("k",), "eeety"),
    ("3", ("x",), "deeodal"),
    ("3", ("v", "o"), "tchor"),
    ("3", ("sh",), "kedar"),
    ("3", ("172",), "daiin"),
    ("1", ("v",), "saly"),
    ("1", ("v", "s", "ar"), "okees"),
    ("1", ("o", "d"), "soefchees"),
    ("1", ("l", "g"), "sos"),
    ("1", ("f", "o"), "rkedam"),
    ("1", ("sh",), "ofol"),
    ("1", ("s", "y"), "daiir"),
    ("1", ("a", "r"), "opaiin"),
    ("1", ("v", "r"), "okeey"),
    ("1", ("d", "o", "l"), "shkeal"),
    ("1", ("o", "k"), "sher"),
)
T3 = (("daiin", "daiin"), ("otey", "oteedy"), ("ofchey", "opchedy"))


def text_lines(form: str, hands: tuple[str, ...]) -> list[list[str]]:
    """
    The paragraph lines of some hands in one form of the corpus, a line a list of words; words with a doubtful
    or rare sign are left out. stem: the word as written without the extra sign before the first word of a
    line; standing: cut into words that stand alone; bucket: pieces with no core glued to the next word.
    """
    column = FORMS[form]
    lines: dict[tuple[str, str], list[str]] = {}
    with cit.TOKENS.open(encoding="utf-8", newline="") as source:
        for token in csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE):
            if token["kind"] != "P" or token["hand"] not in hands:
                continue

            line = lines.setdefault((token["page"], token["locus"]), [])
            if token["noise"] != "-":
                continue
            line += [word for word in token[column].split() if word.isalpha()]
    return [line for line in lines.values() if line]


def stream_of(lines: list[list[str]], unwrap) -> list[str]:
    """
    The units of every word of every line poured into one stream, across the spaces and the ends of lines.
    """
    return [unit for line in lines for word in line for unit in unwrap(cit.glyphs_of(word))]


def capped(stream: list[str], kept: int) -> list[str]:
    """
    The stream with all but its most written units turned into one unit, so that the solver has an alphabet.
    """
    counts: dict[str, int] = {}
    for unit in stream:
        counts[unit] = counts.get(unit, 0) + 1

    if len(counts) <= kept:
        return stream

    most = set(sorted(counts, key=counts.get, reverse=True)[: kept - 1])
    return [unit if unit in most else "…" for unit in stream]


def above_place(wheel: virtual.Wheel, angle: float) -> tuple[int, int] | None:
    """
    The quarter and the place of the row (both from 1) on the ray of an angle; the nearest sign within half a
    place when the ray falls into a gap of the row.
    """
    row = wheel.standing(cit.ROW)
    nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, angle))
    if not row[nearest].covers(angle) and virtual.apart(row[nearest].middle, angle) > cit.PLACE / 2:
        return None

    return nearest // 17 + 1, nearest % 17 + 1


def disk(turned_places: float) -> dict[str, list[tuple[int, str]]]:
    """
    Ring 4 turned clockwise by a number of places of the row, as a table for reading: every item of the ring
    -> (quarter it stands in, sign of the row above its middle) for each of its copies, in the order of the
    ring. The row keeps its seventeen signs apart (r of the fourth place and r? of the twelfth).
    """
    wheel = cit.new_wheel()
    wheel.turn(cit.INNER, turned_places * cit.PLACE)
    table: dict[str, list[tuple[int, str]]] = {}
    for item in wheel.standing(cit.INNER):
        stands = above_place(wheel, item.middle)
        if stands is not None:
            quarter, place = stands
            table.setdefault(item.text, []).append((quarter, cit.ROW_SIGNS[place - 1]))
    return table


def quarter_of_e(glyphs: cit.Word) -> int:
    return cit.count_of_e(glyphs) + 1


def quarter_of_core(glyphs: cit.Word) -> int:
    return cit.core_class(glyphs) + 1


def disk_sign(sign: str) -> str:
    """
    A sign of a word as ring 4 carries it: a tall sign in a bench as the tall sign, dy as its y (the leaf
    writes oteedy where the wheel has otey), p as f (ring 4 has no p).
    """
    sign = cit.TALL.get(sign, sign)
    return {"dy": "y", "p": "f"}.get(sign, sign)


def frame_through_disk(table: dict[str, list[tuple[int, str]]], quarter_of):
    """
    (d) The frame read by the disk: each sign of the frame is found on ring 4 in the quarter the inside of the
    word names and the sign of the row above it is read. A sign ring 4 does not carry gives nothing; a sign it
    carries, but not in that quarter, gives the mark of no copy.
    """

    def unwrap(glyphs: cit.Word) -> list[str]:
        quarter = quarter_of(glyphs)
        out = []
        for sign in cit.frame(glyphs):
            copies = table.get(disk_sign(sign))
            if copies is None:
                continue

            here = [row for stands, row in copies if stands == quarter]
            out.append(here[0] if here else NOTHING)
        return out

    return unwrap


def frame_first_copy(table: dict[str, list[tuple[int, str]]]):
    """
    (d0) The frame read by the disk with no quarter: the first copy of the sign on ring 4 from its start.
    """

    def unwrap(glyphs: cit.Word) -> list[str]:
        return [table[disk_sign(sign)][0][1] for sign in cit.frame(glyphs) if disk_sign(sign) in table]

    return unwrap


def steps_along_row(glyphs: cit.Word) -> list[str]:
    """
    (i) Every sign of the word that the row carries and the book writes (o l d r k m p f t y) is a place of
    the row, and every e right after it a step toward the axis, place 9: the unit is the sign of the row
    standing there. What the row does not carry (q, ch, sh, a, i, n, s) goes away.
    """
    out = []
    for place, glyph in enumerate(glyphs):
        letter = cit.TALL.get(glyph, glyph)
        if letter not in ANCHOR_HOME:
            continue

        after = 0
        while place + 1 + after < len(glyphs) and glyphs[place + 1 + after] == "e":
            after += 1
        home = ANCHOR_HOME[letter]
        there = home + after if home < AXIS else home - after if home > AXIS else AXIS
        out.append(cit.ROW_SIGNS[there - 1] if 1 <= there <= 17 else "?")
    return out


def skeleton(glyphs: cit.Word) -> list[str]:
    """
    (k) What the wheel and the leaf write alike in the three words they share (daiin otey ofchey against
    pdaiin oteedy opchedy): every e goes away, d between e and the last y goes away, p is f.
    """
    kept = list(glyphs)
    if len(kept) >= 3 and kept[-1] == "y" and kept[-2] == "d" and kept[-3] == "e":
        del kept[-2]
    return [{"p": "f", "cph": "cfh"}.get(glyph, glyph) for glyph in kept if glyph != "e"]


def skeleton_merged(glyphs: cit.Word) -> list[str]:
    """
    (k2) The same with the free pairs of the book made one: t as k, sh as ch, a run of i as one i.
    """
    return ["i" if set(glyph) == {"i"} else MERGED.get(glyph, glyph) for glyph in skeleton(glyphs)]


def frame_two(glyphs: cit.Word) -> list[str]:
    """
    (a as two) The frame as two units of two alphabets: the first sign, or nothing, and the end.
    """
    end, before = cit.end_item(glyphs)
    return [f"S:{before[0] if before else NOTHING}", f"E:{end}"]


def tall_two(glyphs: cit.Word) -> list[str]:
    """
    (b as two) The tall sign, or nothing, and the end: two units of two alphabets for every word.
    """
    end, before = cit.end_item(glyphs)
    tall = next((cit.TALL[glyph] for glyph in before if glyph in cit.TALL), NOTHING)
    return [f"T:{tall}", f"E:{end}"]


def end_and_e_two(glyphs: cit.Word) -> list[str]:
    """
    (e as two) The end as the sign of the disk and the count of e as the quarter: two units of two alphabets.
    """
    return [f"E:{cit.end_item(glyphs)[0]}", f"Q:{cit.count_of_e(glyphs)}"]


def end_without_y(glyphs: cit.Word) -> list[str]:
    """
    (c3) The end alone, with every word that ends in y or dy taken as an empty word: it gives nothing.
    """
    end = cit.end_item(glyphs)[0]
    return [] if end in ("y", "dy") else [end]


def end_with_dy_as_y(glyphs: cit.Word) -> list[str]:
    """
    (c4) The end alone with dy read as y: the leaf writes oteedy where the wheel has otey.
    """
    end = cit.end_item(glyphs)[0]
    return ["y" if end == "dy" else end]


def unwrappings() -> dict[str, object]:
    """
    Every unwrapping by its name: the ten of cit and the ones of this file.
    """
    drawn, turned = disk(0), disk(4)
    return {
        **cit.UNWRAPPINGS,
        "d0_ram_kotoucem_prvni_kopie": frame_first_copy(turned),
        "d_ram_kotoucem_o4_ctvrtina_e": frame_through_disk(turned, quarter_of_e),
        "d_ram_kotoucem_o4_ctvrtina_jadro": frame_through_disk(turned, quarter_of_core),
        "d_ram_kotoucem_kresleny_ctvrtina_e": frame_through_disk(drawn, quarter_of_e),
        "c3_konec_bez_y": end_without_y,
        "c4_konec_dy_jako_y": end_with_dy_as_y,
        "i_kroky_po_rade": steps_along_row,
        "k_kostra": skeleton,
        "k2_kostra_slita": skeleton_merged,
        "a2_ram_dve_abecedy": frame_two,
        "b2_vysoky_a_konec_dve_abecedy": tall_two,
        "e4_konec_a_e_dve_abecedy": end_and_e_two,
    }
