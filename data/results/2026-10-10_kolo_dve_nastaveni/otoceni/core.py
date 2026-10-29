"""
Shared machinery of the cracker 'otoceni': the row of f57v (outer wheel) and ring4 (inner wheel)
as two alphabets, and the lines of one block of f66r as one text read through two settings.

Question: do the lines of one block decode to the same units when each is read through the
setting its sign names? Measure: agreeing units, column by column. Nulls and the planted control
live in the scripts that import this module.

Merged everywhere: p = f (one place of the row), 169 = 169v, a run of i = one glyph. Nothing
else is merged; k and t stand on two places of the row.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <script of this directory>
"""

from __future__ import annotations

import re
import json
import math
import zlib
import numpy
from pathlib import Path
from dataclasses import replace
from dataclasses import dataclass

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
GLYPH = re.compile(r"169v|170|171|172|195|r\?|c[ktpf]h|ch|sh|i+|.")
DESIGN = ("rary", "qor")
HELD_OUT_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")
HELD_OUT_PROJECT = ("salf", "qotesy", "ykaly", "saiin", "qokal", "qolsa")
HELD_OUT = HELD_OUT_TRANSCRIPT + HELD_OUT_PROJECT
PLACES = 17
ROW_CELLS = 68
STARTS = ("o", "d", "y", "s")
GALLOWS = {"k": "k", "t": "t", "f": "f", "p": "f", "ckh": "k", "cth": "t", "cfh": "f", "cph": "f"}
SAME = ("same-A-S1", "same-A-S2", "same-B-S1", "same-B-S2", "same-X-S1", "same-X-S2", "same-Y-S1", "same-Y-S2")
DIRECTIONS = {"A": ("A", "A"), "B": ("B", "B"), "X": ("B", "A"), "Y": ("A", "B")}
THROUGH = ("thru-A-S1", "thru-A-S2", "thru-B-S1", "thru-B-S2")
PUSH_RING = ("push-ring+", "push-ring-")
PUSH_ROW = ("push-row+", "push-row-")
GEOMETRIES = ("angle", "cells", "bar", "first17")
TOKENS = ("item", "glyph")
SETTINGS = ("first", "nearest", "both")
COPIES = ("first", "nearest", "any")
UNITS = ("all", "ends", "gallows")
STEPS = ("step+", "step-", "ring+", "ring-")
VARIANCE_FLOOR = 16.0
FILLERS = (("e", 179), ("a", 92), ("ch", 71), ("sh", 67), ("q", 43), ("I", 31), ("n", 17))


@dataclass(frozen=True)
class Variant:
    """
    One reading of the wheel as a cipher.

    reading:  same-D-S: both lines are decoded and compared. D = A: a unit is found on ring4 and
              the row over it is read; B: found on the row, ring4 under it is read; X: upper line
              by B, lower by A; Y: the reverse. S1: the setting of a line is its own sign on the
              row over the sign of the next line (cyclic) on ring4; S2: the two signs swap wheels.
              thru-D-S: the upper line is read through the wheel at its setting and must give
              the lower line as written.
              push-ring / push-row: the lower line is the upper line moved along one alphabet by
              the distance from the sign of the upper line to the sign of the lower (+) or back (-).
    geometry: angle (as drawn), cells (ring4 as n equal cells against 68), bar (the start bar of
              ring4 as one more cell), first17 (the first 17 cells against the 17 places).
    tokens:   item (aiin, ar and the words of ring4 are one sign), glyph (every glyph).
    setting:  which copies of the two signs are brought together: the first of each, the pair
              that needs the smallest turn, or the pair at which 'a over b' and 'b over a' hold
              (nearly) at once.
    copy:     which copy of a unit of the text is read: the first, the one nearest to the sign of
              the setting, or any (then a cell of ring4 answers to every row sign above its span).
    unit:     all signs of the word, the first sign after the start and the last sign, or the gallows.
    state:    none; autokey (the last unit of the word before takes the place of the partner
              sign); step (one cell of the row per column); ring (one cell of ring4 per column).
    """

    reading: str
    geometry: str
    tokens: str
    setting: str
    copy: str
    unit: str
    state: str

    def label(self) -> str:
        return f"{self.reading}|{self.geometry}|{self.tokens}|{self.setting}|{self.copy}|{self.unit}|{self.state}"


def all_variants() -> list[Variant]:
    variants = []
    for reading in SAME:
        variants += [Variant(reading, geometry, tokens, setting, copy, unit, state) for geometry in GEOMETRIES for tokens in TOKENS for setting in SETTINGS for copy in COPIES for unit in UNITS for state in ("none", "autokey")]

    for reading in THROUGH:
        variants += [Variant(reading, geometry, tokens, setting, copy, unit, state) for geometry in GEOMETRIES for tokens in TOKENS for setting in SETTINGS for copy in COPIES for unit in UNITS for state in ("none", "autokey") + STEPS]

    for reading in PUSH_RING:
        variants += [Variant(reading, geometry, tokens, "-", copy, unit, state) for geometry in GEOMETRIES for tokens in TOKENS for copy in ("first", "any") for unit in UNITS for state in ("none", "step+", "step-", "autokey")]

    for reading in PUSH_ROW:
        variants += [Variant(reading, "places", tokens, "-", "first", unit, state) for tokens in TOKENS for unit in UNITS for state in ("none", "step+", "step-", "autokey")]

    return variants


def leaf(reading: str = "transcript first") -> list[Block]:
    """
    The leaf as it is measured: the six blocks of the transcript of RemoteFox with his columns,
    then the blocks of the project reading that the transcript does not reach, one word a column.
    Reading 'project': every block as the project reads it.
    """
    blocks = []
    if reading == "transcript first":
        blocks = [Block(block["column_word"], tuple(Line(merged(line["sign"]), tuple(tuple(column) for column in line["columns"])) for line in block["lines"]), "transcript") for block in PACK["leaf_remotefox"]]

    known = {block.name for block in blocks}
    for block in PACK["leaf_project"]:
        if block["column_word"] in known:
            continue

        blocks.append(Block(block["column_word"], tuple(Line(merged(line["sign"]), tuple((word,) for word in line["words"])) for line in block["lines"]), "project"))

    return blocks


def pairs_of(blocks: list[Block], names: tuple[str, ...]) -> list[tuple[Block, int]]:
    """
    Neighbouring lines of one block that both carry text.
    """
    return [(block, at) for block in blocks if block.name in names for at in range(len(block.lines) - 1) if block.lines[at].cells and block.lines[at + 1].cells]


def merged(sign: str) -> str:
    return {"p": "f", "169": "169v"}.get(sign, sign)


def glyphs_of(text: str) -> tuple[str, ...]:
    return tuple("I" if glyph[0] == "i" else merged(glyph) for glyph in GLYPH.findall(text))


def word_tokens(word: str, mode: str, word_cells: frozenset[str]) -> tuple[str, ...]:
    """
    The units of one word. Mode 'glyph': every glyph. Mode 'item': a word that stands whole on
    ring4 is one unit, and 'aiin' (any run of i) and 'ar' are one unit each.
    """
    key = (word, mode, word_cells)
    if key in TOKEN_CACHE:
        return TOKEN_CACHE[key]

    glyphs = list(glyphs_of(word))
    if mode == "glyph":
        tokens = tuple(glyphs)
    elif word in word_cells:
        tokens = (word,)
    else:
        joined = []
        at = 0
        while at < len(glyphs):
            if glyphs[at : at + 3] == ["a", "I", "n"]:
                joined.append("aiin")
                at += 3
            elif glyphs[at : at + 2] == ["a", "r"]:
                joined.append("ar")
                at += 2
            else:
                joined.append(glyphs[at])
                at += 1

        tokens = tuple(joined)

    TOKEN_CACHE[key] = tokens
    return tokens


def start_length(tokens: tuple[str, ...]) -> int:
    if len(tokens) >= 3 and tokens[0] == "q" and tokens[1] == "o":
        return 2

    if len(tokens) >= 2 and tokens[0] in STARTS:
        return 1

    return 0


def ends_of(tokens: tuple[str, ...]) -> list[int]:
    """
    The places of the first unit after the start and of the last unit of one word.
    """
    start = start_length(tokens)
    return [start, len(tokens) - 1] if start < len(tokens) - 1 else [len(tokens) - 1]


def units_of(cell: tuple[str, ...], mode: str, unit: str, word_cells: frozenset[str]) -> tuple[tuple[str, int, str], ...]:
    """
    The units of one column cell as (role, word in the cell, token).
    """
    key = (cell, mode, unit, word_cells)
    if key in UNIT_CACHE:
        return UNIT_CACHE[key]

    words = [word_tokens(word, mode, word_cells) for word in cell]
    if unit == "all":
        found = [("any", at, token) for at, tokens in enumerate(words) for token in tokens]
    elif unit == "gallows":
        high = [("any", at, GALLOWS[glyph]) for at, word in enumerate(cell) for glyph in glyphs_of(word) if glyph in GALLOWS]
        found = high[:1]
    else:
        found = []
        first = words[0]
        last = words[-1]
        if len(words) > 1 or start_length(first) < len(first) - 1:
            found.append(("first", 0, first[start_length(first)]))

        found.append(("last", len(words) - 1, last[-1]))

    UNIT_CACHE[key] = tuple(found)
    return UNIT_CACHE[key]


def circular(difference: float, period: float) -> float:
    """
    The difference folded into (-period/2, period/2].
    """
    folded = difference % period
    return folded - period if folded > period / 2 else folded


def weight(first: frozenset, second: frozenset, size: int) -> float:
    """
    What the agreement of two decoded units is worth, in bits: how much likelier the two sets
    share a sign because they stand for one sign than by chance. Two single equal signs of an
    alphabet of 17 weigh 4.1 bits, two sets of four that share one sign weigh 0.1.
    """
    common = len(first & second)
    return max(0.0, math.log2(size * common / (len(first) * len(second)))) if common else 0.0


def longest_common(first: list[frozenset], second: list[frozenset], size: int) -> float:
    """
    The heaviest common subsequence of two rows of decoded units.
    """
    if not first or not second:
        return 0.0

    previous = [0.0] * (len(second) + 1)
    for mine in first:
        current = [0.0]
        for at, other in enumerate(second):
            current.append(max(previous[at] + weight(mine, other, size), previous[at + 1], current[at]))

        previous = current

    return previous[-1]


def agreement(unit: str, first: list[tuple[str, frozenset]], second: list[tuple[str, frozenset]], size: int) -> float:
    if unit == "all":
        return longest_common([values for _, values in first if values], [values for _, values in second if values], size)

    total = 0.0
    for role, values in first:
        for other_role, other in second:
            if role == other_role and values and other:
                total += weight(values, other, size)

    return total


def agreeing_units(unit: str, first: list[tuple[str, frozenset]], second: list[tuple[str, frozenset]]) -> int:
    """
    The plain count behind the weighted score: units of the two cells whose decoded sets share a sign.
    """
    if unit == "all":
        above = [values for _, values in first if values]
        below = [values for _, values in second if values]
        previous = [0] * (len(below) + 1)
        for mine in above:
            current = [0]
            for at, other in enumerate(below):
                current.append(previous[at] + 1 if not mine.isdisjoint(other) else max(previous[at + 1], current[at]))

            previous = current

        return previous[-1]

    return sum(1 for role, values in first for other_role, other in second if role == other_role and values and other and not values.isdisjoint(other))


class Wheel:
    """
    The two alphabets: the row (68 cells, 17 places four times) and ring4 (its items, or their glyphs).
    """

    def __init__(self, row: list[dict], items: list[dict]) -> None:
        self.row_names = [merged(cell["sign"]) for cell in row]
        self.row_middle = [cell["middle"] for cell in row]
        self.items = items
        self.word_cells = frozenset(item["text"] for item in items if len(glyphs_of(item["text"])) > 1)
        self.place_of = {name: at for at, name in reversed(list(enumerate(self.row_names[:PLACES])))}
        self.row_cells: dict[str, list[int]] = {}
        for at, name in enumerate(self.row_names):
            self.row_cells.setdefault(name, []).append(at)

        self.rings = {"item": self.ring_cells("item"), "glyph": self.ring_cells("glyph")}

    def ring_cells(self, mode: str) -> list[RingCell]:
        cells = []
        for item in self.items:
            names = (item["text"],) if mode == "item" else glyphs_of(item["text"])
            width = (item["end"] - item["start"]) % 360
            for at, name in enumerate(names):
                start = item["start"] + width * at / len(names)
                end = item["start"] + width * (at + 1) / len(names)
                cells.append(RingCell(merged(name), start % 360, (start + end) / 2 % 360, end % 360))

        return cells


class Geometry:
    """
    How a cell of ring4 stands against the cells of the row at a setting.

    angle: as drawn, the setting is the turn of the inner wheel in degrees clockwise.
    cells: ring4 as n equal cells against the 68 equal cells of the row; the setting is counted in row cells.
    bar: the same with the start bar of ring4 as one more cell.
    first17: the first 17 cells of ring4 against the 17 places of the row.
    """

    def __init__(self, wheel: Wheel, kind: str, mode: str) -> None:
        self.wheel = wheel
        self.kind = kind
        self.ring = wheel.rings[mode]
        self.count = len(self.ring)
        self.period = {"angle": 360.0, "cells": float(ROW_CELLS), "bar": float(ROW_CELLS), "first17": float(PLACES)}[kind]
        self.step = 360.0 / ROW_CELLS if kind == "angle" else 1.0
        self.ring_step = {"angle": 360.0 / self.count, "cells": ROW_CELLS / self.count, "bar": ROW_CELLS / (self.count + 1), "first17": 1.0}[kind]
        self.ring_period = {"angle": 360.0, "cells": self.count, "bar": self.count + 1, "first17": PLACES}[kind]
        self.row_range = range(PLACES) if kind == "first17" else range(ROW_CELLS)
        self.named: dict[str, list[int]] = {}
        for at, cell in enumerate(self.ring):
            if kind != "first17" or at < PLACES:
                self.named.setdefault(cell.name, []).append(at)

        self.over_cache: dict[tuple[int, float], int] = {}
        self.under_cache: dict[tuple[int, float], int | None] = {}
        self.above_cache: dict[float, dict[int, list[int]]] = {}

    def row_copies(self, name: str) -> list[int]:
        copies = self.wheel.row_cells.get(name, [])
        return copies[:1] if self.kind == "first17" else copies

    def centre(self, cell: int) -> float:
        if self.kind == "cells":
            return (cell + 0.5) * ROW_CELLS / self.count

        return (cell + 1.5) * ROW_CELLS / (self.count + 1)

    def setting(self, row_cell: int, cell: int) -> float:
        if self.kind == "angle":
            return (self.wheel.row_middle[row_cell] - self.ring[cell].middle) % 360

        if self.kind == "first17":
            return float((row_cell % PLACES - cell) % PLACES)

        return (row_cell + 0.5 - self.centre(cell)) % ROW_CELLS

    def over(self, cell: int, setting: float) -> int:
        """
        The cell of the row that stands over the middle of a cell of ring4.
        """
        key = (cell, setting)
        if key in self.over_cache:
            return self.over_cache[key]

        if self.kind == "angle":
            target = self.ring[cell].middle + setting
            found = min(range(ROW_CELLS), key=lambda at: abs(circular(self.wheel.row_middle[at] - target, 360)))
        elif self.kind == "first17":
            found = int(round(cell + setting)) % PLACES
        else:
            found = math.floor((self.centre(cell) + setting) % ROW_CELLS + 1e-9) % ROW_CELLS

        self.over_cache[key] = found
        return found

    def under(self, row_cell: int, setting: float) -> int | None:
        """
        The cell of ring4 that stands under the middle of a cell of the row; None under the start bar.
        """
        key = (row_cell, setting)
        if key in self.under_cache:
            return self.under_cache[key]

        if self.kind == "angle":
            found = self.ring_cell_at(self.wheel.row_middle[row_cell] - setting)
        elif self.kind == "first17":
            found = int(round(row_cell % PLACES - setting)) % PLACES
        elif self.kind == "cells":
            found = math.floor(((row_cell + 0.5 - setting) % ROW_CELLS) * self.count / ROW_CELLS + 1e-9) % self.count
        else:
            at = math.floor(((row_cell + 0.5 - setting) % ROW_CELLS) * (self.count + 1) / ROW_CELLS + 1e-9) % (self.count + 1)
            found = at - 1 if at else None

        self.under_cache[key] = found
        return found

    def above(self, setting: float) -> dict[int, list[int]]:
        """
        For every cell of ring4 all the cells of the row it stands under: the inverse of 'under'.
        """
        if setting not in self.above_cache:
            found: dict[int, list[int]] = {}
            for row_cell in self.row_range:
                cell = self.under(row_cell, setting)
                if cell is not None:
                    found.setdefault(cell, []).append(row_cell)

            self.above_cache[setting] = found

        return self.above_cache[setting]

    def ring_cell_at(self, angle: float) -> int:
        best = 0
        nearest = 1e9
        for at, cell in enumerate(self.ring):
            width = (cell.end - cell.start) % 360
            offset = (angle - cell.start) % 360
            distance = 0.0 if offset <= width else min(offset - width, 360 - offset)
            if distance < nearest:
                best = at
                nearest = distance

        return best

    def ring_position(self, cell: int) -> float:
        if self.kind == "angle":
            return self.ring[cell].middle

        return cell + 1 if self.kind == "bar" else cell

    def ring_distance(self, first: int, second: int) -> float:
        return abs(circular(self.ring_position(first) - self.ring_position(second), self.ring_period))

    def row_distance(self, first: int, second: int) -> float:
        if self.kind == "angle":
            return abs(circular(self.wheel.row_middle[first] - self.wheel.row_middle[second], 360))

        return abs(circular(first - second, ROW_CELLS))


class Engine:
    """
    Scores variants on pairs of lines; keeps the geometries and the decoded units of one wheel.
    """

    def __init__(self, wheel: Wheel) -> None:
        self.wheel = wheel
        self.geometries: dict[tuple[str, str], Geometry] = {}
        self.settings_cache: dict[tuple, tuple] = {}
        self.decode_cache: dict[tuple, frozenset] = {}

    def geometry(self, kind: str, mode: str) -> Geometry:
        key = (kind, mode)
        if key not in self.geometries:
            self.geometries[key] = Geometry(self.wheel, kind, mode)

        return self.geometries[key]

    def table(self, variant: Variant, block: Block, at: int) -> numpy.ndarray:
        """
        Agreement of column c of the upper line with cell j of the lower line, when the cell before
        j in the lower line is x (index x + 1; 0 = none). Shape (columns, cells, cells + 1).
        """
        upper = block.lines[at]
        lower = block.lines[at + 1]
        columns = min(len(upper.cells), len(lower.cells))
        cells = len(lower.cells)
        scores = numpy.zeros((columns, cells, cells + 1))
        readers = self.readers(variant, block, at)
        if readers is None:
            return scores

        upper_of, lower_of, size = readers
        lasts = [None] * (cells + 1)
        if variant.state == "autokey":
            lasts = [None] + [self.last_token(cell, variant) for cell in lower.cells]

        whole = variant.unit == "all"
        for last in dict.fromkeys(lasts):
            places = [place for place, other in enumerate(lasts) if other == last]
            above = [upper_of(column, last) for column in range(columns)]
            below = [lower_of(cell, last) for cell in range(cells)]
            if whole:
                above = [[values for _, values in found if values] for found in above]
                below = [[values for _, values in found if values] for found in below]

            for column in range(columns):
                for cell in range(cells):
                    value = longest_common(above[column], below[cell], size) if whole else agreement(variant.unit, above[column], below[cell], size)
                    if value:
                        scores[column, cell, places] = value

        return scores

    def readers(self, variant: Variant, block: Block, at: int):
        """
        Two functions and the size of the alphabet the units are compared in, or None when the
        signs of the two lines give no setting on this wheel:
        (column of the upper line, last unit before the cell of the lower line) -> values of its units,
        (cell of the lower line, last unit before it) -> values of its units.
        The last unit is None without the state autokey and for the first cell of a line.
        """
        upper = block.lines[at]
        lower = block.lines[at + 1]
        signs = [line.sign for line in block.lines]
        chained = variant.state == "autokey"

        def last_before(column: int) -> str | None:
            return self.last_token(upper.cells[column - 1], variant) if chained and column else None

        if variant.reading in SAME:
            geometry = self.geometry(variant.geometry, variant.tokens)
            direction_upper, direction_lower = DIRECTIONS[variant.reading[5]]
            order = variant.reading[7:]
            partner_upper = signs[(at + 1) % len(signs)]
            partner_lower = signs[(at + 2) % len(signs)]
            if not self.settings(geometry, order, variant.setting, upper.sign, partner_upper) or not self.settings(geometry, order, variant.setting, lower.sign, partner_lower):
                return None

            return (
                lambda column, last: self.decoded_cell(geometry, variant, direction_upper, order, upper.sign, partner_upper, upper.cells[column], last_before(column), 0),
                lambda cell, last: self.decoded_cell(geometry, variant, direction_lower, order, lower.sign, partner_lower, lower.cells[cell], last, 0),
                len(geometry.named) if variant.reading[5] == "B" else PLACES,
            )

        if variant.reading in THROUGH:
            geometry = self.geometry(variant.geometry, variant.tokens)
            direction = variant.reading[5]
            order = variant.reading[7:]
            if not self.settings(geometry, order, variant.setting, upper.sign, lower.sign):
                return None

            return (
                lambda column, last: self.decoded_cell(geometry, variant, direction, order, upper.sign, lower.sign, upper.cells[column], last_before(column), column),
                lambda cell, last: [(role, self.written_value(direction, token)) for role, _, token in units_of(lower.cells[cell], variant.tokens, variant.unit, self.wheel.word_cells)],
                len(geometry.named) if direction == "B" else PLACES,
            )

        base = self.moves(variant, upper.sign, lower.sign)
        if not base:
            return None

        return (
            lambda column, last: self.pushed_cell(variant, upper.cells[column], self.moves(variant, last_before(column), last) or base if last_before(column) and last else base, column),
            lambda cell, last: self.standing_cell(variant, lower.cells[cell]),
            self.push_size(variant),
        )

    def push_size(self, variant: Variant) -> int:
        geometry, period = self.push_alphabet(variant)
        return len(geometry.named) if geometry is not None and geometry.kind == "angle" else int(period)

    def push_alphabet(self, variant: Variant) -> tuple[Geometry | None, float]:
        if variant.reading in PUSH_ROW:
            return None, float(PLACES)

        geometry = self.geometry(variant.geometry, variant.tokens)
        return geometry, float(geometry.ring_period)

    def positions(self, variant: Variant, token: str) -> list[float]:
        """
        Where a token stands on the one alphabet of a push reading: its place of the row, or its
        cells of ring4 (their number, or their angle).
        """
        geometry, _ = self.push_alphabet(variant)
        if geometry is None:
            return [float(self.wheel.place_of[token])] if token in self.wheel.place_of else []

        copies = geometry.named.get(token, [])
        return [float(geometry.ring_position(copy)) for copy in (copies[:1] if variant.copy == "first" else copies)]

    def moves(self, variant: Variant, first: str, second: str) -> list[float]:
        """
        The distances along the alphabet from the first sign to the second.
        """
        _, period = self.push_alphabet(variant)
        sign = 1 if variant.reading.endswith("+") else -1
        return sorted({sign * (there - here) % period for here in self.positions(variant, first) for there in self.positions(variant, second)})

    def pushed_cell(self, variant: Variant, words: tuple[str, ...], shifts: list[float], column: int) -> list[tuple[str, frozenset]]:
        """
        The units of a cell of the upper line moved along the alphabet: as numbers of cells, or
        by angle as the names of the cells that stand there.
        """
        geometry, period = self.push_alphabet(variant)
        angle = geometry is not None and geometry.kind == "angle"
        step = {"step+": 1, "step-": -1}.get(variant.state, 0) * (360.0 / geometry.count if angle else 1) * column
        found = []
        for role, _, token in units_of(words, variant.tokens, variant.unit, self.wheel.word_cells):
            targets = {(position + shift + step) % period for position in self.positions(variant, token) for shift in shifts}
            if angle:
                found.append((role, frozenset(geometry.ring[geometry.ring_cell_at(target)].name for target in targets)))
            else:
                found.append((role, frozenset(round(target, 6) % period for target in targets)))

        return found

    def standing_cell(self, variant: Variant, words: tuple[str, ...]) -> list[tuple[str, frozenset]]:
        geometry, _ = self.push_alphabet(variant)
        angle = geometry is not None and geometry.kind == "angle"
        found = []
        for role, _, token in units_of(words, variant.tokens, variant.unit, self.wheel.word_cells):
            positions = self.positions(variant, token)
            found.append((role, frozenset((token,) if positions else ()) if angle else frozenset(round(position, 6) for position in positions)))

        return found

    def last_token(self, cell: tuple[str, ...], variant: Variant) -> str:
        return word_tokens(cell[-1], variant.tokens, self.wheel.word_cells)[-1]

    def settings(self, geometry: Geometry, order: str, rule: str, own: str, partner: str) -> tuple[tuple[float, int, int], ...]:
        """
        The setting one pair of signs names: S1 = own sign on the row over the partner on ring4,
        S2 = the partner on the row over the own sign on ring4. As ((setting, row cell, ring cell),)
        or () when one of the signs does not stand on its wheel.
        """
        key = (id(geometry), order, rule, own, partner)
        if key in self.settings_cache:
            return self.settings_cache[key]

        above, below = (own, partner) if order == "S1" else (partner, own)
        candidates = [(row_cell, cell) for row_cell in geometry.row_copies(above) for cell in geometry.named.get(below, [])]
        if candidates and rule == "first":
            candidates = candidates[:1]
        elif candidates and rule == "nearest":
            candidates = [min(candidates, key=lambda pair: (abs(circular(geometry.setting(*pair), geometry.period)), pair))]
        elif candidates:
            back = [geometry.setting(row_cell, cell) for row_cell in geometry.row_copies(below) for cell in geometry.named.get(above, [])]
            candidates = [min(candidates, key=lambda pair: (min(abs(circular(geometry.setting(*pair) - other, geometry.period)) for other in back), pair))] if back else []

        found = tuple((geometry.setting(row_cell, cell), row_cell, cell) for row_cell, cell in candidates)
        self.settings_cache[key] = found
        return found

    def decoded_cell(self, geometry: Geometry, variant: Variant, direction: str, order: str, sign: str, partner: str, words: tuple[str, ...], last: str | None, column: int) -> list[tuple[str, frozenset]]:
        """
        The units of one cell read through the wheel: by the setting of the line, moved one step a
        column (state step), or set anew by the last unit of the word before (state autokey).
        """
        found = []
        for role, word, token in units_of(words, variant.tokens, variant.unit, self.wheel.word_cells):
            before = last if word == 0 else word_tokens(words[word - 1], variant.tokens, self.wheel.word_cells)[-1]
            found.append((role, self.decoded(geometry, direction, variant.copy, token, self.word_settings(geometry, variant, order, sign, partner, before, column))))

        return found

    def word_settings(self, geometry: Geometry, variant: Variant, order: str, sign: str, partner: str, last: str | None, column: int) -> tuple[tuple[float, int, int], ...]:
        """
        The setting one word is read through.
        """
        current = self.settings(geometry, order, variant.setting, sign, partner)
        if variant.state == "autokey" and last is not None:
            current = self.settings(geometry, order, variant.setting, sign, last) or current

        step = {"step+": geometry.step, "step-": -geometry.step, "ring+": geometry.ring_step, "ring-": -geometry.ring_step}.get(variant.state, 0.0) * column
        if step:
            current = tuple(((setting + step) % geometry.period, row_cell, ring_cell) for setting, row_cell, ring_cell in current)

        return current

    def decoded(self, geometry: Geometry, direction: str, copy: str, token: str, settings: tuple[tuple[float, int, int], ...]) -> frozenset:
        """
        Direction A: the token is found on ring4 and the sign of the row over it is read (copy
        'any': every sign of the row that stands over any cell of that name).
        Direction B: the token is found on the row and the cell of ring4 under it is read.
        """
        key = (id(geometry), direction, copy, token, settings)
        if key in self.decode_cache:
            return self.decode_cache[key]

        values = set()
        stands = geometry.named.get(token, []) if direction == "A" else geometry.row_copies(token)
        for setting, row_cell, ring_cell in settings if stands else ():
            if direction == "A" and copy == "any":
                above = geometry.above(setting)
                values.update(self.wheel.row_names[over] for cell in stands for over in above.get(cell, ()))
                continue

            chosen = stands
            if copy == "first":
                chosen = stands[:1]
            elif copy == "nearest" and direction == "A":
                chosen = [min(stands, key=lambda cell: (geometry.ring_distance(cell, ring_cell), cell))]
            elif copy == "nearest":
                chosen = [min(stands, key=lambda cell: (geometry.row_distance(cell, row_cell), cell))]

            for cell in chosen:
                if direction == "A":
                    values.add(self.wheel.row_names[geometry.over(cell, setting)])
                    continue

                under = geometry.under(cell, setting)
                if under is not None:
                    values.add(geometry.ring[under].name)

        self.decode_cache[key] = frozenset(values)
        return self.decode_cache[key]

    def written_value(self, direction: str, token: str) -> frozenset:
        """
        What a unit of the lower line is, in the alphabet the upper line was read into.
        """
        if direction == "B" or token in self.wheel.place_of:
            return frozenset((token,))

        return frozenset()


def planted(engine: Engine, variant: Variant, blocks: list[Block], error: float, scope: str, rng: numpy.random.Generator) -> list[Block]:
    """
    A synthetic leaf written by one variant on this wheel, with the line lengths of the real leaf.

    Readings 'same': an open text is enciphered into every line of a block through the setting of
    that line. The open text has the repetitions of the real first line: every sign of it that
    stands on the wheel becomes one open sign of those that all lines of the block can write.
    Readings 'thru' and 'push': the first line stands as it is, every further line is written
    from the line above it.

    Scope 'all': every unit after the start of a word that stands on the wheel is written through
    the wheel; the start is that of the real word of the written line, and where the model word
    has a sign that does not stand on the wheel, the written line gets a filler drawn for it
    alone (e, a, ch, sh, q, i, n by their numbers on the leaf), so that two lines share nothing
    but what went through the wheel. Scope 'ends': the real word keeps its body and gets the
    first unit after the start and the last unit through the wheel. A written unit is replaced
    by a random sign of the alphabet with the given probability. Blocks whose signs give no
    setting stay as they are.
    """
    writer = enciphered_lines if variant.reading in SAME else pushed_lines
    return [Block(block.name, tuple(writer(engine, variant, block, error, scope, rng)), "planted") for block in blocks]


def enciphered_lines(engine: Engine, variant: Variant, block: Block, error: float, scope: str, rng: numpy.random.Generator) -> list[Line]:
    signs = [line.sign for line in block.lines]
    word_cells = engine.wheel.word_cells
    geometry = engine.geometry(variant.geometry, variant.tokens)
    direction = variant.reading[5]
    order = variant.reading[7:]
    with_text = [at for at, line in enumerate(block.lines) if line.cells]
    partners = {at: signs[(at + 1) % len(signs)] for at in with_text}
    if direction not in ("A", "B") or len(with_text) < 2 or any(not engine.settings(geometry, order, variant.setting, signs[at], partners[at]) for at in with_text):
        return list(block.lines)

    alphabet = set(geometry.named) if direction == "A" else set(engine.wheel.place_of)
    names = sorted(name for name in alphabet if embeddable(name))
    template = block.lines[with_text[0]]
    longest = block.lines[max(with_text, key=lambda at: len(block.lines[at].cells))]
    written: dict[int, list[tuple[str, ...]]] = {at: [] for at in with_text}
    for column in range(len(longest.cells)):
        shape = template.cells[column] if column < len(template.cells) else longest.cells[column]
        writing = [at for at in with_text if column < len(block.lines[at].cells)]
        words: dict[int, list[str]] = {at: [] for at in writing}
        for number, word in enumerate(shape):
            tables = {}
            for at in writing:
                last = None
                if words[at]:
                    last = word_tokens(words[at][-1], variant.tokens, word_cells)[-1]
                elif written[at]:
                    last = engine.last_token(written[at][-1], variant)

                through = engine.word_settings(geometry, variant, order, signs[at], partners[at], last, 0)
                tables[at] = {name: engine.decoded(geometry, direction, variant.copy, name, through) for name in names}

            open_signs = sorted(set.intersection(*[set().union(*tables[at].values()) for at in writing]))
            tokens = word_tokens(word, variant.tokens, word_cells)

            def cipher(model: str, at: int) -> str:
                fitting = []
                if open_signs:
                    open_sign = open_signs[zlib.crc32(model.encode()) % len(open_signs)]
                    fitting = [name for name in names if open_sign in tables[at][name]]

                return str(rng.choice(fitting)) if fitting and rng.random() >= error else str(rng.choice(names))

            for at in writing:
                real = block.lines[at].cells[column]
                own = word_tokens(real[min(number, len(real) - 1)], variant.tokens, word_cells)
                if scope == "all":
                    source = list(own[: start_length(own)]) + [cipher(model, at) if model in alphabet else filler(alphabet, rng) for model in tokens[start_length(tokens) :]]
                else:
                    source = list(own)
                    for place in ends_of(own):
                        source[place] = cipher(tokens[-1] if place == len(own) - 1 else tokens[min(start_length(tokens), len(tokens) - 1)], at)

                words[at].append(spelled(source))

        for at in writing:
            written[at].append(tuple(words[at]))

    return [Line(line.sign, tuple(written[at])) if at in written else line for at, line in enumerate(block.lines)]


def pushed_lines(engine: Engine, variant: Variant, block: Block, error: float, scope: str, rng: numpy.random.Generator) -> list[Line]:
    lines = [block.lines[0]]
    signs = [line.sign for line in block.lines]
    for at in range(1, len(block.lines)):
        real = block.lines[at]
        upper = lines[at - 1]
        images = images_of(engine, variant, signs, at - 1)
        if images is None or not real.cells or not upper.cells:
            lines.append(real)
            continue

        cells: list[tuple[str, ...]] = []
        for column, real_cell in enumerate(real.cells):
            if column >= len(upper.cells):
                cells.append(real_cell)
                continue

            last_upper = engine.last_token(upper.cells[column - 1], variant) if column else None
            last_lower = engine.last_token(cells[column - 1], variant) if column else None
            cells.append(pushed_words(engine, variant, images, upper.cells[column], real_cell, column, last_upper, last_lower, error, scope, rng))

        lines.append(Line(real.sign, tuple(cells)))

    return lines


def pushed_words(engine: Engine, variant: Variant, images, upper: tuple[str, ...], real: tuple[str, ...], column: int, last_upper: str | None, last_lower: str | None, error: float, scope: str, rng: numpy.random.Generator) -> tuple[str, ...]:
    word_cells = engine.wheel.word_cells
    alphabet = [name for name in images("alphabet", column, None, None) if embeddable(name)]

    def image(token: str, before_upper: str | None, before_lower: str | None, alone: bool) -> str | None:
        found = [name for name in images(token, column, before_upper, before_lower) if alone or embeddable(name)]
        if not found:
            return None

        return str(rng.choice(alphabet)) if rng.random() < error else str(rng.choice(found))

    if scope == "all":
        words: list[str] = []
        outside = set(images("alphabet", column, None, None))
        for at, word in enumerate(upper):
            tokens = word_tokens(word, variant.tokens, word_cells)
            own = word_tokens(real[min(at, len(real) - 1)], variant.tokens, word_cells)
            before_upper = last_upper if at == 0 else word_tokens(upper[at - 1], variant.tokens, word_cells)[-1]
            before_lower = last_lower if at == 0 else word_tokens(words[at - 1], variant.tokens, word_cells)[-1]
            words.append(spelled(list(own[: start_length(own)]) + [image(token, before_upper, before_lower, len(tokens) == 1) or filler(outside, rng) for token in tokens[start_length(tokens) :]]))

        return tuple(words)

    bodies = [list(word_tokens(word, variant.tokens, word_cells)) for word in real]
    targets = {"first": (0, start_length(tuple(bodies[0]))), "last": (len(bodies) - 1, len(bodies[-1]) - 1)}
    kept = {role for role, _, _ in units_of(real, variant.tokens, "ends", word_cells)}
    for role, _, token in units_of(upper, variant.tokens, "ends", word_cells):
        if role not in kept:
            continue

        word, place = targets[role]
        bodies[word][place] = image(token, last_upper, last_lower, False) or bodies[word][place]

    return tuple(spelled(tokens) for tokens in bodies)


def images_of(engine: Engine, variant: Variant, signs: list[str], at: int):
    """
    For writing a line from the line above it: a function (token of the upper line, column, last
    unit before the word in the upper line, last unit before the word in the lower line) -> the
    signs the variant accepts at that place of the lower line. The token 'alphabet' gives all
    signs the lower line can be written in. None when the signs give no setting.
    """
    upper = signs[at]
    lower = signs[at + 1]
    if variant.reading in THROUGH:
        geometry = engine.geometry(variant.geometry, variant.tokens)
        direction = variant.reading[5]
        order = variant.reading[7:]
        if not engine.settings(geometry, order, variant.setting, upper, lower):
            return None

        names = sorted(engine.wheel.place_of) if direction == "A" else sorted(geometry.named)

        def through_wheel(token: str, column: int, before_upper: str | None, before_lower: str | None) -> list[str]:
            if token == "alphabet":
                return names

            return sorted(engine.decoded(geometry, direction, variant.copy, token, engine.word_settings(geometry, variant, order, upper, lower, before_upper, column)))

        return through_wheel

    base = engine.moves(variant, upper, lower)
    if not base:
        return None

    geometry, _ = engine.push_alphabet(variant)
    names = sorted(engine.wheel.place_of) if geometry is None else sorted(geometry.named)
    offset = 1 if geometry is not None and geometry.kind == "bar" else 0

    def pushed(token: str, column: int, before_upper: str | None, before_lower: str | None) -> list[str]:
        if token == "alphabet":
            return names

        shifts = base
        if variant.state == "autokey" and before_upper and before_lower:
            shifts = engine.moves(variant, before_upper, before_lower) or base

        found = set()
        for _, values in engine.pushed_cell(replace(variant, unit="all"), (token,), shifts, column):
            for value in values:
                if isinstance(value, str):
                    found.add(value)
                elif geometry is None:
                    found.add(engine.wheel.row_names[int(value)])
                elif 0 <= int(value) - offset < geometry.count and (geometry.kind != "first17" or int(value) < PLACES):
                    found.add(geometry.ring[int(value) - offset].name)

        return sorted(found)

    return pushed


def filler(alphabet: set[str], rng: numpy.random.Generator) -> str:
    """
    A sign that does not stand in the alphabet the line is written in, drawn by its number on the leaf.
    """
    pool = [(glyph, count) for glyph, count in FILLERS if glyph not in alphabet] or [("ch", 1)]
    total = sum(count for _, count in pool)
    return str(rng.choice([glyph for glyph, _ in pool], p=[count / total for _, count in pool]))


def embeddable(name: str) -> bool:
    return len(glyphs_of(name)) == 1 or name in ("aiin", "ar")


def spelled(tokens: list[str]) -> str:
    return "".join("ii" if token == "I" else token for token in tokens)


def evaluate(engine: Engine, variants: list[Variant], pairs: list[tuple[Block, int]], orders: list[numpy.ndarray]) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    Every variant on the pairs: its score on the leaf as it stands, and its score in every draw
    of null (a), the cells of the lower line dealt anew among its places. All variants see the
    same draws, so the best of variants can be taken draw by draw.
    """
    draws = orders[0].shape[0]
    real = numpy.zeros(len(variants))
    null = numpy.zeros((draws, len(variants)))
    for number, variant in enumerate(variants):
        for (block, at), order in zip(pairs, orders):
            scores = engine.table(variant, block, at)
            if not scores.any():
                continue

            real[number] += real_score(scores)
            null[:, number] += shuffled_scores(scores, order)

    return real, null


def excesses(real: numpy.ndarray, null: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    The excess of every variant on the real leaf, and the excess of every variant in every draw
    taken as if the draw were the leaf.
    """
    spread = numpy.sqrt(null.var(axis=0) + VARIANCE_FLOOR)
    return (real - null.mean(axis=0)) / spread, (null - null.mean(axis=0)) / spread


def orders_for(pairs: list[tuple[Block, int]], draws: int, rng: numpy.random.Generator) -> list[numpy.ndarray]:
    return [permutations(len(block.lines[at + 1].cells), draws, rng) for block, at in pairs]


def permutations(count: int, draws: int, rng: numpy.random.Generator) -> numpy.ndarray:
    return numpy.argsort(rng.random((draws, count)), axis=1)


def real_score(scores: numpy.ndarray) -> float:
    columns = scores.shape[0]
    return float(sum(scores[column, column, column] for column in range(columns)))


def shuffled_scores(scores: numpy.ndarray, orders: numpy.ndarray) -> numpy.ndarray:
    """
    The score of every draw: the cells of the lower line dealt anew among its places.
    """
    columns = scores.shape[0]
    total = numpy.zeros(orders.shape[0])
    for column in range(columns):
        before = orders[:, column - 1] + 1 if column else numpy.zeros(orders.shape[0], dtype=numpy.int64)
        total += scores[column, orders[:, column], before]

    return total


def excess(real: float, null: numpy.ndarray) -> float:
    """
    Bits of agreement above the shuffled mean, in units of the shuffled spread with a floor of
    one exact agreement (4 bits), so that a variant with two comparable units cannot look strong.
    """
    return float((real - null.mean()) / math.sqrt(null.var() + VARIANCE_FLOOR))


@dataclass(frozen=True)
class RingCell:
    name: str
    start: float
    middle: float
    end: float


@dataclass(frozen=True)
class Line:
    sign: str
    cells: tuple[tuple[str, ...], ...]


@dataclass(frozen=True)
class Block:
    name: str
    lines: tuple[Line, ...]
    source: str


TOKEN_CACHE: dict[tuple, tuple[str, ...]] = {}
UNIT_CACHE: dict[tuple, tuple] = {}
