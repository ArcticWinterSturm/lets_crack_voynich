"""
Literal ways of working with the two wheels, as functions from a line (sign + words) to one unit per word.

Every way: set the wheel for the word, take one sign of the word, find it on one wheel, read what
stands against it on the other wheel. Two lines of one block are compared unit by unit, column by column.

Ways (the setting):
  A  the first o of ring 4 under the sign of the line in the row (first quarter), for the whole line
  B  'yo / oy': the row sign of this line over the ring-4 sign of the next line of its block (the last
     line takes the first); in a block of two lines that is y over o for the first and o over y for the second
  C  chain: for the first word as A; for every next word the o of ring 4 goes under the row sign that
     ended the word just read (kept when that sign is not in the row)
  F  as A, and after every three words the inner wheel goes on by one place of the row
  R  no ring 4: the row against itself, unit = place of the word's sign minus place of the line's sign
  G  RemoteFox's hand: setting as A, the word is looked up on ring 3 (the most alike word, likeness
     at least 0.6) and the row sign over it is read
Sign of the word:  last (ending; aiin/ain/air/aiir count as the item aiin, -ar as the item ar),
                   first (first sign after the optional start qo o d y s), gallows (k t f; p read as f).
Direction: out = the sign is found on ring 4 (first one clockwise from the start bar), the row sign over
           it is read; in = the sign is found in the row (first quarter), the ring-4 item under it is read.
Geometry: angle (as drawn) or count (buckets, see wheel.py).
Occurrence: first = the reading above; all = the sign may be any of its occurrences (ring 4 writes l five
           times, y and s three times; the row writes every sign four times), the unit is the set of
           everything it can stand against, and two lines agree when their sets share a member.
"""

from __future__ import annotations

import re
import math
from common import glyphs, stripped, GALLOWS
from wheel import Wheel, PLACE, KIND
from likeness import plain

MAPS: dict[tuple[str, float], list] = {}
UNIVERSE = {"out": 17, "in": 23}
SLIPS = 0.28
FAMILY = re.compile(r"ai+[nr]$")
WHOLE_FAMILY = re.compile(r"ai+[nr]")
GALLOWS_AS = {"k": "k", "t": "t", "p": "f", "f": "f", "ckh": "k", "cth": "t", "cph": "f", "cfh": "f"}
ON_RING4 = {"air": "aiin", "p": "f"}


def word_sign(word: str, which: str, direction: str) -> str | None:
    signs = glyphs(word)
    if which == "last":
        if direction == "out":
            if FAMILY.search(word):
                return "aiin"
            if word.endswith("ar"):
                return "ar"
        sign = signs[-1]
    elif which == "first":
        rest = stripped(word)
        if direction == "out" and WHOLE_FAMILY.fullmatch(rest):
            return "aiin"
        sign = glyphs(rest)[0]
    else:
        found = [sign for sign in signs if sign in GALLOWS]
        if not found:
            return None
        sign = GALLOWS_AS[found[0]]
    return "f" if sign == "p" else sign


def read(wheel: Wheel, geometry: str, direction: str, sign: str | None, turn: float | None, occurrence: str = "first"):
    """
    One reading through the wheel at a turn; None when the sign is not there.
    """
    if sign is None or turn is None:
        return None
    if occurrence == "all":
        if direction == "out":
            cells = wheel.every("ring4", sign)
            if not cells:
                return None
            key = (geometry, turn)
            if key not in MAPS:
                if len(MAPS) > 200000:
                    MAPS.clear()
                MAPS[key] = [wheel.under_row(geometry, "ring4", cell, turn) for cell in range(68)]
            under = MAPS[key]
            found = frozenset(cell % 17 for cell in range(68) if under[cell] in cells)
        elif sign in PLACE:
            under = [wheel.under_row(geometry, "ring4", quarter * 17 + PLACE[sign], turn) for quarter in range(4)]
            found = frozenset(wheel.text("ring4", item) for item in under if item is not None)
        else:
            found = frozenset()
        return found or None
    if direction == "out":
        item = wheel.first("ring4", sign)
        if item is None:
            return None
        return wheel.row_over(geometry, "ring4", item, turn) % 17

    if sign not in PLACE:
        return None
    item = wheel.under_row(geometry, "ring4", PLACE[sign], turn)
    return None if item is None else wheel.text("ring4", item)


def turn_for(wheel: Wheel, geometry: str, row_sign: str | None, inner_sign: str = "o") -> float | None:
    if row_sign is None or row_sign not in PLACE:
        return None
    item = wheel.first("ring4", ON_RING4.get(inner_sign, inner_sign))
    if item is None:
        return None
    return wheel.turn(geometry, PLACE[row_sign], "ring4", item)


def units(wheel: Wheel, variant: dict, sign: str, words: list[tuple[int, str]], other_sign: str | None = None) -> list:
    """
    words: (column, word) in the order of the line. Returns one unit per word.
    """
    way, which, direction, geometry = variant["way"], variant["sign"], variant["direction"], variant["geometry"]
    out = []
    if way == "R":
        places = variant.get("places", PLACE)
        for _, word in words:
            mark = word_sign(word, which, "in")
            out.append(None if mark not in places or sign not in places else (places[mark] - places[sign]) % 17)
        return out

    if way == "G":
        turn = turn_for(wheel, geometry, sign)
        ring = [{"index": at, "kind": kind, "text": wheel.text("ring3", at)} for at, kind in enumerate(KIND["ring3"])]
        for _, word in words:
            best, value = None, 0.6 - 1e-9
            for item in ring:
                if item["kind"] != "word":
                    continue
                like = plain(word, item["text"])
                if like > value:
                    best, value = item["index"], like
            out.append(None if best is None or turn is None else wheel.row_over(geometry, "ring3", best, turn) % 17)
        return out

    if way == "B":
        base = turn_for(wheel, geometry, sign, other_sign) if other_sign is not None else None
    else:
        base = turn_for(wheel, geometry, sign)

    turn = base
    previous = None
    for column, word in words:
        if way == "C" and previous is not None:
            key = glyphs(previous)[-1]
            key = "f" if key == "p" else key
            if key in PLACE:
                turn = turn_for(wheel, geometry, key)
        if way == "F" and base is not None:
            turn = base + (column // 3) * wheel.step(geometry)
        out.append(read(wheel, geometry, direction, word_sign(word, which, direction), turn, variant.get("occurrence", "first")))
        previous = word
    return out


def variants(occurrences: tuple[str, ...] = ("first",)) -> list[dict]:
    listed = []
    for occurrence in occurrences:
        for way in ("A", "B", "C", "F"):
            for which in ("last", "first", "gallows"):
                for direction in ("out", "in"):
                    for geometry in ("angle", "count"):
                        listed.append({"way": way, "sign": which, "direction": direction, "geometry": geometry, "occurrence": occurrence})
    if "first" not in occurrences:
        return listed
    for which in ("last", "first", "gallows"):
        listed.append({"way": "R", "sign": which, "direction": "-", "geometry": "-"})
    for geometry in ("angle", "count"):
        listed.append({"way": "G", "sign": "word", "direction": "out", "geometry": geometry})
    return listed


def name(variant: dict) -> str:
    tail = "/all" if variant.get("occurrence") == "all" else ""
    return f"{variant['way']}/{variant['sign']}/{variant['direction']}/{variant['geometry']}{tail}"


def same(one, other) -> bool:
    if isinstance(one, frozenset):
        return bool(one & other)
    return one == other


def line_words(line: dict) -> list[tuple[int, str]]:
    return [(column, word) for column, cell in enumerate(line["columns"]) for word in cell]


def paired(first: dict, second: dict) -> list[tuple[int, int]]:
    """
    Which word of the first line stands against which word of the second: column by column; a column
    that holds the same number of words in both lines is paired word by word, otherwise by its first words.
    """
    pairs = []
    at_first = at_second = 0
    for cell_first, cell_second in zip(first["columns"], second["columns"]):
        if len(cell_first) == len(cell_second):
            pairs.extend((at_first + step, at_second + step) for step in range(len(cell_first)))
        elif cell_first and cell_second:
            pairs.append((at_first, at_second))
        at_first += len(cell_first)
        at_second += len(cell_second)
    return pairs


def block_pairs(blocks: list[dict]) -> list[tuple[dict, int, int]]:
    return [(block, one, other) for block in blocks for one in range(len(block["lines"])) for other in range(one + 1, len(block["lines"]))]


def decoded(wheel: Wheel, variant: dict, blocks: list[dict], signs: dict | None = None) -> list[tuple[list, list]]:
    """
    For every pair of lines of every block: the units of the paired words of both lines.
    signs: optional replacement {(block word, line index): sign} (null b).
    """
    out = []
    read_lines: dict[tuple[str, int], list] = {}
    for block in blocks:
        count = len(block["lines"])
        for at, line in enumerate(block["lines"]):
            own = signs[(block["word"], at)] if signs else line["sign"]
            after = (at + 1) % count
            following = (signs[(block["word"], after)] if signs else block["lines"][after]["sign"]) if count > 1 else None
            read_lines[(block["word"], at)] = units(wheel, variant, own, line_words(line), following)
    for block, one, other in block_pairs(blocks):
        first, second = block["lines"][one], block["lines"][other]
        units_first, units_second = read_lines[(block["word"], one)], read_lines[(block["word"], other)]
        pairs = paired(first, second)
        out.append(([units_first[left] for left, _ in pairs], [units_second[right] for _, right in pairs]))
    return out


CHANCE: dict[tuple[int, int, int], float] = {}


def chance(first: int, second: int, universe: int) -> float:
    """
    How often two random sets of these sizes share a member.
    """
    key = (first, second, universe)
    if key not in CHANCE:
        apart = 1.0
        for step in range(second):
            apart *= max(0, universe - first - step) / (universe - step)
        CHANCE[key] = min(1.0, max(1e-6, 1 - apart))
    return CHANCE[key]


def weighed(pairs: list[tuple[list, list]], universe: int) -> float:
    """
    Agreements weighed by how unlikely they are for sets of that size, misses taken off: the log of
    'same text with slips' against 'two unrelated lines', summed over the columns where both lines gave a unit.
    """
    total = 0.0
    for left, right in pairs:
        for one, other in zip(left, right):
            if one is None or other is None:
                continue

            if not isinstance(one, frozenset):
                one, other = frozenset([one]), frozenset([other])
            by_chance = chance(len(one), len(other), universe)
            if one & other:
                total += math.log((1 - SLIPS + SLIPS * by_chance) / by_chance)
            else:
                total += math.log(SLIPS)
    return total


def score(pairs: list[tuple[list, list]], variant: dict) -> float:
    """
    The number the nulls are compared on: the count of agreeing columns for the first-occurrence
    readings, the weighed sum for the all-occurrences readings.
    """
    if variant.get("occurrence") == "all":
        return weighed(pairs, UNIVERSE.get(variant["direction"], 17))
    return float(agreements(pairs)[0])


def agreements(pairs: list[tuple[list, list]]) -> tuple[int, int]:
    """
    Agreeing units and the columns where both lines gave a unit.
    """
    agree = usable = 0
    for left, right in pairs:
        for one, other in zip(left, right):
            if one is None or other is None:
                continue

            usable += 1
            agree += same(one, other)
    return agree, usable
