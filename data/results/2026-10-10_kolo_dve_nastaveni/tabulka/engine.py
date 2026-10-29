"""
The wheel as a table of buckets used as a device.

A procedure turns a line (its sign and its columns of words) into one unit per column. The lines of one block
are then compared column by column: a hit is a column where both lines give a unit and it is the same unit.
Pairs of lines whose signs give the same setting are left out (same setting, same text: nothing to test).

Families of procedures
  A  the sign picks the quarter, the word is looked up among the items of that quarter, unit = its cell
  Q  the word is looked up on the whole ring, unit = how many quarters its item stands from the quarter of the sign
  B  the word is looked up on the whole ring, unit = its cell moved back by the cell the sign picks
  C  as A, and the quarter steps by one with every word of the line (forward or backward)
  G  the first or last sign of the word is looked up on ring4 (or on the row), by quarter or by shift
  S  a pointer starts at the cell the sign picks and steps one cell with every word, passing into the next quarter
     after the ring's own number of cells; unit = how many quarters the item of the word stands from the pointer
  I  the sign is an index mark on the ring; unit = how many items the item of the word stands from it
"""

from __future__ import annotations

import random
import tab_common as tc
from typing import NamedTuple

ALIAS = {"169": "169v", "p": "f", "air": "ar"}
DESIGN = ("rary", "qor")
HELD_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")
STARTS = ("qo", "o", "d", "y", "s")


class Line(NamedTuple):
    sign: str
    columns: tuple[tuple[str, ...], ...]


class Block(NamedTuple):
    word: str
    lines: tuple[Line, ...]


class Variant(NamedTuple):
    family: str
    ring: str
    how: str
    rule: str
    turn: int
    step: int
    floor: float
    probe: str

    def name(self) -> str:
        return f"{self.family}/{self.ring}/cut{self.how}/{self.rule}/turn{self.turn}/step{self.step}/floor{self.floor}/{self.probe}"


def transcript_blocks() -> list[Block]:
    return [Block(block["column_word"], tuple(Line(line["sign"], tuple(tuple(column) for column in line["columns"])) for line in block["lines"])) for block in tc.PACK["leaf_remotefox"]]


def project_blocks(only_new: bool = True) -> list[Block]:
    known = {block["column_word"] for block in tc.PACK["leaf_remotefox"]}
    out = []
    for block in tc.PACK["leaf_project"]:
        if only_new and block["column_word"] in known:
            continue
        lines = tuple(Line(line["sign"], tuple((word,) for word in line["words"])) for line in block["lines"] if line["words"])
        out.append(Block(block["column_word"], lines))
    return out


class Tables:
    """
    The three rings cut one way, with the places of every item, for the real wheel or for one dealt anew.
    """

    def __init__(self, how: str, rings: dict[str, list[dict]] | None = None) -> None:
        self.how = how
        self.rings = rings or {name: tc.ring(name) for name in tc.RING_NAMES}
        self.quarters = {name: tc.cut(name, how, items) for name, items in self.rings.items()}
        self.place: dict[str, list[tuple[int, int]]] = {}
        for name, quarters in self.quarters.items():
            places: list[tuple[int, int]] = [(0, 0)] * len(self.rings[name])
            for quarter, cells in enumerate(quarters):
                for cell, item in enumerate(cells):
                    if item is not None:
                        places[item["index"]] = (quarter, cell)
            self.place[name] = places
        self.cache: dict = {}

    def sign_item(self, ring: str, sign: str) -> int | None:
        """
        Index of the first mark of the ring that is the sign or holds it.
        """
        key = ("sign", ring, sign)
        if key not in self.cache:
            sign = ALIAS.get(sign, sign)
            found = None
            for item in self.rings[ring]:
                if item["kind"] == "mark" and (item["text"] == sign or sign in tc.glyphs(item["text"])):
                    found = item["index"]
                    break
            self.cache[key] = found
        return self.cache[key]

    def sign_quarter(self, rule: str, ring: str, sign: str) -> int | None:
        if rule == "row":
            sign = ALIAS.get(sign, sign)
            return tc.ROW_SIGNS.index(sign) * 4 // 17 if sign in tc.ROW_SIGNS else None

        order = {"r4": ("ring4",), "own": (ring,), "any": ("ring4", "ring3", "ring1")}[rule]
        for name in order:
            at = self.sign_item(name, sign)
            if at is not None:
                return self.place[name][at][0]
        return None

    def sign_shift(self, rule: str, ring: str, sign: str) -> int | None:
        size = tc.CELLS[ring]
        if rule == "rowprop":
            sign = ALIAS.get(sign, sign)
            return int((tc.ROW_SIGNS.index(sign) + 0.5) / 17 * size) if sign in tc.ROW_SIGNS else None

        if rule == "rowplace":
            sign = ALIAS.get(sign, sign)
            return tc.ROW_SIGNS.index(sign) if sign in tc.ROW_SIGNS else None

        at = self.sign_item("ring4", sign)
        if at is None:
            return None
        return int((self.place["ring4"][at][1] + 0.5) / 9 * size)

    def sign_pointer(self, rule: str, ring: str, sign: str) -> tuple[int, int, int] | None:
        """
        Where the sign puts a pointer on the ring: (quarter, cell, index of the item).
        """
        size, count = tc.CELLS[ring], len(self.rings[ring])
        if rule == "own":
            at = self.sign_item(ring, sign)
            return None if at is None else (*self.place[ring][at], at)

        if rule == "r4":
            at = self.sign_item("ring4", sign)
            if at is None:
                return None
            quarter, cell = self.place["ring4"][at]
            return quarter, int((cell + 0.5) / 9 * size), int((at + 0.5) / 35 * count)

        sign = ALIAS.get(sign, sign)
        if sign not in tc.ROW_SIGNS:
            return None
        place = tc.ROW_SIGNS.index(sign)
        return 0, int((place + 0.5) / 17 * size), int((place + 0.5) / 68 * count)

    def nearest(self, ring: str, quarter: int | None, word: str, floor: float) -> tuple[int, int, int] | None:
        """
        The item of the ring (of one quarter, or of the whole ring) most like the word; None under the floor.
        Equal likeness: the first in the order of the ring.
        """
        key = ("near", ring, quarter, word, floor)
        if key not in self.cache:
            best, best_value = None, floor - 1e-9
            for item in self.rings[ring]:
                place = self.place[ring][item["index"]]
                if quarter is not None and place[0] != quarter:
                    continue
                value = tc.likeness(word, item["text"])
                if value > best_value + 1e-9:
                    best, best_value = (*place, item["index"]), value
            self.cache[key] = best
        return self.cache[key]

    def glyph_place(self, quarter: int | None, glyph: str) -> tuple[int, int] | None:
        key = ("glyph", quarter, glyph)
        if key not in self.cache:
            found = None
            for item in self.rings["ring4"]:
                place = self.place["ring4"][item["index"]]
                if quarter is not None and place[0] != quarter:
                    continue
                if item["kind"] == "mark" and tc.folded(item["text"]) == tc.folded(glyph) or item["text"] == glyph:
                    found = place
                    break
            self.cache[key] = found
        return self.cache[key]


def probe_sign(word: str, probe: str) -> str:
    """
    The sign of a word that is looked up among single signs: its last sign (aiin and ar as one sign, as ring4 writes them) or its first.
    """
    parts = tc.glyphs(word)
    if probe == "first":
        return parts[0]
    if len(parts) >= 3 and parts[-1] == "n" and parts[-2][0] == "i" and parts[-3] == "a":
        return "aiin"
    if len(parts) >= 2 and parts[-1] == "r" and parts[-2] == "a":
        return "ar"
    return parts[-1]


def setting(variant: Variant, tables: Tables, sign: str):
    """
    What the sign sets for the whole line; None when the sign cannot be found. Two lines with the same setting are not compared.
    """
    if variant.family in ("A", "Q", "C") or variant.family == "G" and variant.rule in ("r4", "any"):
        return tables.sign_quarter(variant.rule, variant.ring, sign)
    if variant.family in ("S", "I"):
        return tables.sign_pointer(variant.rule, variant.ring, sign)
    return tables.sign_shift(variant.rule, variant.ring, sign)


def unit(variant: Variant, tables: Tables, sign: str, word: str, at: int):
    """
    The unit of one word standing as the at-th word of a line with this sign.
    """
    set_to = setting(variant, tables, sign)
    if set_to is None:
        return None

    size = tc.CELLS[variant.ring]
    if variant.family == "A":
        found = tables.nearest(variant.ring, (set_to + variant.turn) % 4, word, variant.floor)
        return None if found is None else found[1]

    if variant.family == "C":
        found = tables.nearest(variant.ring, (set_to + variant.turn + variant.step * at) % 4, word, variant.floor)
        return None if found is None else found[1]

    if variant.family == "Q":
        found = tables.nearest(variant.ring, None, word, variant.floor)
        return None if found is None else (found[0] - set_to) % 4

    if variant.family == "B":
        found = tables.nearest(variant.ring, None, word, variant.floor)
        return None if found is None else (found[1] - variant.step * set_to) % size

    if variant.family == "S":
        found = tables.nearest(variant.ring, None, word, variant.floor)
        if found is None:
            return None
        pointer = (set_to[0] * size + set_to[1] + variant.step * at) // size
        return (found[0] - pointer) % 4

    if variant.family == "I":
        found = tables.nearest(variant.ring, None, word, variant.floor)
        return None if found is None else (found[2] - variant.step * set_to[2]) % len(tables.rings[variant.ring])

    glyph = probe_sign(word, variant.probe)
    if variant.rule in ("r4", "any"):
        found = tables.glyph_place((set_to + variant.turn) % 4, glyph)
        return None if found is None else found[1]

    if variant.rule == "rowplace":
        glyph = ALIAS.get(glyph, glyph)
        return (tc.ROW_SIGNS.index(glyph) - set_to) % 17 if glyph in tc.ROW_SIGNS else None

    found = tables.glyph_place(None, glyph)
    return None if found is None else (found[1] - set_to) % 9


def line_units(variant: Variant, tables: Tables, line: Line, order: list[int] | None = None) -> list:
    """
    One unit per column: the unit of the first word of the column that gives one. 'order' deals the columns anew.
    """
    columns = line.columns if order is None else [line.columns[at] for at in order]
    out = []
    for at, column in enumerate(columns):
        found = None
        for word in column:
            found = unit(variant, tables, line.sign, word, at)
            if found is not None:
                break
        out.append(found)
    return out


def pairs_of(blocks: list[Block]) -> list[tuple[Line, Line]]:
    return [(block.lines[a], block.lines[b]) for block in blocks for a in range(len(block.lines)) for b in range(a + 1, len(block.lines))]


def score(variant: Variant, tables: Tables, pairs: list[tuple[Line, Line]], orders: list[list[int]] | None = None) -> tuple[int, int, int]:
    """
    (hits, columns where both lines give a unit, columns of the pairs that could be compared).
    """
    hits = both = columns = 0
    for at, (first, second) in enumerate(pairs):
        one, two = setting(variant, tables, first.sign), setting(variant, tables, second.sign)
        if one is None or two is None or one == two:
            continue
        left = line_units(variant, tables, first)
        right = line_units(variant, tables, second, None if orders is None else orders[at])
        for a, b in zip(left, right):
            columns += 1
            if a is not None and b is not None:
                both += 1
                hits += a == b
    return hits, both, columns


def variants() -> list[Variant]:
    out = []
    for ring in ("ring1", "ring3"):
        for how in ("N", "B"):
            for rule in ("r4", "own", "row", "any"):
                for floor in (0.6, 0.75):
                    out.append(Variant("Q", ring, how, rule, 0, 0, floor, "word"))
                    for turn in range(4):
                        out.append(Variant("A", ring, how, rule, turn, 0, floor, "word"))
                for turn in range(4):
                    for step in (1, -1):
                        out.append(Variant("C", ring, how, rule, turn, step, 0.6, "word"))
            for rule in ("rowprop", "r4cell"):
                for step in (1, -1):
                    for floor in (0.6, 0.75):
                        out.append(Variant("B", ring, how, rule, 0, step, floor, "word"))
            for rule in ("own", "r4", "rowprop"):
                for step in (1, -1):
                    out.append(Variant("S", ring, how, rule, 0, step, 0.6, "word"))
                    if how == "N":
                        out.append(Variant("I", ring, how, rule, 0, step, 0.6, "word"))
    for how in ("N", "B"):
        for probe in ("last", "first"):
            for rule in ("r4", "any"):
                for turn in range(4):
                    out.append(Variant("G", "ring4", how, rule, turn, 0, 0.0, probe))
            out.append(Variant("G", "ring4", how, "r4cell", 0, 1, 0.0, probe))
    for probe in ("last", "first"):
        out.append(Variant("G", "row", "N", "rowplace", 0, 1, 0.0, probe))
    return out


def null_columns(variant: Variant, tables: Tables, pairs: list[tuple[Line, Line]], draws: int, rng: random.Random) -> list[int]:
    """
    Null (a): the columns of the second line of every pair dealt anew.
    """
    out = []
    for _ in range(draws):
        orders = []
        for _, second in pairs:
            order = list(range(len(second.columns)))
            rng.shuffle(order)
            orders.append(order)
        out.append(score(variant, tables, pairs, orders)[0])
    return out


def null_signs(variant: Variant, tables: Tables, blocks: list[Block], draws: int, rng: random.Random) -> list[int]:
    """
    Null (b): the signs dealt anew among the lines of these blocks.
    """
    signs = [line.sign for block in blocks for line in block.lines]
    out = []
    for _ in range(draws):
        moved = signs[:]
        rng.shuffle(moved)
        at = 0
        dealt = []
        for block in blocks:
            lines = []
            for line in block.lines:
                lines.append(Line(moved[at], line.columns))
                at += 1
            dealt.append(Block(block.word, tuple(lines)))
        out.append(score(variant, tables, pairs_of(dealt))[0])
    return out


def null_rings(variant: Variant, pairs: list[tuple[Line, Line]], draws: int, rng: random.Random) -> list[int]:
    """
    Null (c): the items of every ring dealt anew among its places, words among words and marks among marks.
    """
    out = []
    for _ in range(draws):
        tables = Tables(variant.how, {name: tc.dealt(name, rng) for name in tc.RING_NAMES})
        out.append(score(variant, tables, pairs)[0])
    return out
