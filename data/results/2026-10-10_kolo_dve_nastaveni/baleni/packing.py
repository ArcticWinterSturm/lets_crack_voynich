"""
Shared pieces of the cracker 'baleni' (packing) for the wheel of f57v and the leaf f66r.

Claim under test: a written group (one column of a line) carries one or two single signs and the
rest of it is packing; the lines of one block carry the same string, each read through the setting
named by the sign before the line.

A variant is (decoder, rule, merge, bench):
  rule    which part of the group carries the sign (RULES), or two rules at once (RULE_PAIRS);
  decoder how the carried sign and the sign of the line give the plain value (DECODERS):
          SIGN-/SIGN+  position in an alphabet minus/plus the position of the line's sign,
          PAIR-/PAIR+  the shift is the position of the line's sign minus that of the next line's,
          FREE         any constant shift between two lines (the best one is taken),
          G1..G4       the two wheels as buckets: ring4 has 36 cells, the row 68, one turn of ring4
                       by a cell moves 17/9 of a row cell,
          A1..A4       the two wheels by the measured angles of the drawing,
          ZERO         the carried sign is the same in both lines, the setting changes the packing,
          ISO          the two lines repeat their carried signs at the same columns;
  merge   1 = t read as k (variants that carry nothing);
  bench   1 = ch and sh read as the sign c, 2 = e read as the sign c.
Alphabets: ROW (17 places of the row, p = f), R4D (distinct signs of ring4 in their order, 18),
R4P35 / R4P36 (place of the first occurrence on ring4, ring of 35 or 36 cells), R4Q (cell within the
quarter of ring4 cut 9/9/9/8).

Measure: the number of columns in which two lines of a block give the same plain value.
Nulls: (a) the groups of every line but the first shuffled among its columns, (b) the signs dealt
anew among the lines, (c) the items of the wheel dealt anew (the 17 signs among the places of the
row; on ring4 marks among mark places and words among word places).

A column of the transcript with several words is one group (its words joined). Always merged: p with
f (they share a place of the row), ain with aiin, air with ar, a gallows inside a bench with the
plain gallows (ckh = k).
"""

from __future__ import annotations

import re
import json
import numpy as np
from pathlib import Path
from dataclasses import dataclass

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
GLYPH = re.compile(r"169v|170|171|172|195|r\?|c[ktpf]h|ch|sh|i+|.")

DESIGN = ("rary", "qor")
HELD_OUT_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")
TRANSCRIPT_WORDS = tuple(block["column_word"] for block in PACK["leaf_remotefox"])

GALLOWS = {"k": "k", "t": "t", "p": "p", "f": "f", "ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
STARTS = ("o", "d", "y", "s", "q")
UNIT_GLYPHS = {"aiin": ("a", "ii", "n"), "ar": ("a", "r")}
SIGN_ALIASES = {"169": "169v", "air": "ar"}
BAR = "BAR"

RULES = ("first", "second", "last", "penult", "after_start", "gallows", "after_gallows", "before_e", "after_e", "unit_last", "first_in", "last_in", "first_in_after_start")
RULES_BY_MEMBERSHIP = ("first_in", "last_in", "first_in_after_start")
RULE_PAIRS = (("after_start", "last"), ("gallows", "last"), ("first", "last"), ("after_start", "unit_last"), ("gallows", "unit_last"), ("first_in", "last_in"))
SHIFT_ALPHABETS = ("ROW", "R4D", "R4P35", "R4P36", "R4Q")
SHIFT_RULES = ("SIGN-", "SIGN+", "PAIR-", "PAIR+", "FREE")

ROW_CELLS = 68
ROW_PLACES = 17
RING4_CELLS = 36
BINS = 3600
TO_ROW_PLACE = np.array([round(cell * 17 / 9) % ROW_PLACES for cell in range(RING4_CELLS)], dtype=np.int16)
TO_RING4_CELL = np.array([round(cell * 9 / 17) % RING4_CELLS for cell in range(ROW_CELLS)], dtype=np.int16)

Variant = tuple


def glyphs(text: str) -> tuple[str, ...]:
    return tuple(GLYPH.findall(text))


def sign_token(sign: str) -> str:
    return SIGN_ALIASES.get(sign, sign)


def transcript_blocks(names: tuple[str, ...]) -> list[Block]:
    """
    Blocks of RemoteFox's transcript; a column with several words becomes one group.
    """
    blocks = []
    for block in PACK["leaf_remotefox"]:
        if block["column_word"] not in names:
            continue

        lines = tuple(Line(line["sign"], tuple(glyphs("".join(column)) for column in line["columns"])) for line in block["lines"])
        blocks.append(Block(block["column_word"], lines))

    return blocks


def project_only_blocks() -> list[Block]:
    """
    Blocks of the project's reading whose column word is not in the transcript, with two lines or more.
    """
    blocks = []
    for block in PACK["leaf_project"]:
        if block["column_word"] in TRANSCRIPT_WORDS:
            continue

        lines = tuple(Line(line["sign"], tuple(glyphs(word) for word in line["words"])) for line in block["lines"] if line["words"])
        if len(lines) > 1:
            blocks.append(Block(block["column_word"], lines))

    return blocks


def all_variants() -> list[Variant]:
    variants = []
    for decoder in DECODERS:
        family = family_of(decoder)
        for merge in (0, 1):
            for bench in benches_of(family):
                for rule in rules_of(family) + rule_pairs_of(family):
                    variants.append((decoder, rule, merge, bench))

    return variants


def family_of(decoder: tuple) -> str:
    """
    Where the carried sign is looked up: on the row, on ring4, or nowhere.
    """
    if decoder[0] in ("ZERO", "ISO"):
        return "ANY"

    if decoder[0] in SHIFT_RULES:
        return "ROW" if decoder[1] == "ROW" else "R4"

    return "ROW" if decoder[0] in ("G3", "G4", "A3", "A4") else "R4"


def benches_of(family: str) -> tuple[int, ...]:
    return (0,) if family == "ANY" else (0, 1, 2)


def rules_of(family: str) -> tuple:
    if family == "ANY":
        return tuple(rule for rule in RULES if rule not in RULES_BY_MEMBERSHIP)

    return RULES


def rule_pairs_of(family: str) -> tuple:
    if family == "ANY":
        return tuple(pair for pair in RULE_PAIRS if not set(pair) & set(RULES_BY_MEMBERSHIP))

    return RULE_PAIRS


def shuffled_scores(blocks: list[Block], wheel: Wheel, draws: int, rng: np.random.Generator, wanted: set[Variant] | None = None) -> dict[Variant, np.ndarray]:
    """
    Null (a) for every variant at once, on the same shuffles.

    Returns:
        For each variant a vector of 1 + draws totals; entry 0 is the leaf as written, the others
        have the groups of every line but the first of its block shuffled among the columns.
    """
    order = arrangements(blocks, draws, rng)
    layers: dict[tuple, dict] = {}
    scores: dict[Variant, np.ndarray] = {}
    for decoder in DECODERS:
        family = family_of(decoder)
        for merge in (0, 1):
            for bench in benches_of(family):
                needed = [rule for rule in rules_of(family) if wanted is None or needs(wanted, decoder, rule, merge, bench)]
                if not needed:
                    continue

                read = reading(decoder, wheel, merge, bench)
                single = {}
                for rule in needed:
                    key = layer_key(rule, family, bench)
                    if key not in layers:
                        layers[key] = arranged(blocks, rule, family, bench, order)

                    single[rule] = total_hits(read, blocks, layers[key]).astype(np.int16)
                    scores[(decoder, rule, merge, bench)] = single[rule]

                for pair in rule_pairs_of(family):
                    if pair[0] in single and pair[1] in single:
                        scores[(decoder, pair, merge, bench)] = single[pair[0]] + single[pair[1]]

    if wanted is not None:
        scores = {variant: scores[variant] for variant in wanted}

    return scores


def needs(wanted: set[Variant], decoder: tuple, rule: str, merge: int, bench: int) -> bool:
    return any(variant[0] == decoder and variant[2] == merge and variant[3] == bench and (variant[1] == rule or rule in variant[1] and isinstance(variant[1], tuple)) for variant in wanted)


def arrangements(blocks: list[Block], draws: int, rng: np.random.Generator) -> dict[tuple[int, int], np.ndarray]:
    """
    For every line the order of its groups in 1 + draws arrangements: row 0 as written, the rest
    shuffled, except that the first line of a block always stays as written.
    """
    order = {}
    for at, block in enumerate(blocks):
        for number, line in enumerate(block.lines):
            count = len(line.units)
            rows = np.tile(np.arange(count), (1 + draws, 1))
            if number > 0:
                rows[1:] = rng.random((draws, count)).argsort(axis=1)

            order[(at, number)] = rows

    return order


def layer_key(rule: str, family: str, bench: int) -> tuple:
    if rule in RULES_BY_MEMBERSHIP:
        return (rule, family, bench)

    return (rule, "", 0)


def arranged(blocks: list[Block], rule: str, family: str, bench: int, order: dict[tuple[int, int], np.ndarray]) -> dict[tuple[int, int], np.ndarray]:
    member = members(family, bench)
    layer = {}
    for at, block in enumerate(blocks):
        for number, line in enumerate(block.lines):
            layer[(at, number)] = carried_ids(line, rule, member)[order[(at, number)]]

    return layer


def carried_ids(line: Line, rule: str, member: frozenset[str]) -> np.ndarray:
    return np.array([ID.get(carried(unit, rule, member), -1) for unit in line.units], dtype=np.int16)


def members(family: str, bench: int) -> frozenset[str]:
    """
    The single glyphs that count as signs of the alphabet for the rules that look for one.
    """
    if family == "ROW":
        signs = set(REAL.row) | {"p"}
    elif family == "R4":
        signs = {text for text in REAL.ring4 if len(glyphs(text)) == 1} | {"p"}
    else:
        return frozenset()

    if bench == 1:
        signs |= {"ch", "sh"}

    if bench == 2:
        signs |= {"e"}

    return frozenset(signs)


def carried(word: tuple[str, ...], rule: str, member: frozenset[str]) -> str | None:
    """
    The sign a group carries under a rule; a gallows inside a bench counts as the plain gallows.
    """
    token = EXTRACTORS[rule](word, member)
    return GALLOWS.get(token, token)


def first(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return word[0]


def second(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return word[1] if len(word) > 1 else None


def last(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return word[-1]


def penult(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return word[-2] if len(word) > 1 else None


def after_start(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return without_start(word)[0]


def without_start(word: tuple[str, ...]) -> tuple[str, ...]:
    """
    The group without its start (qo, o, d, y, s, a lone q), as long as something is left.
    """
    if len(word) > 2 and word[0] == "q" and word[1] == "o":
        return word[2:]

    if len(word) > 1 and word[0] in STARTS:
        return word[1:]

    return word


def gallows(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return next((glyph for glyph in word if glyph in GALLOWS), None)


def after_gallows(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return next((word[at + 1] for at, glyph in enumerate(word[:-1]) if glyph in GALLOWS), None)


def before_e(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    if "e" not in word or word[0] == "e":
        return None

    return word[word.index("e") - 1]


def after_e(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    if "e" not in word:
        return None

    at = word.index("e")
    while at < len(word) and word[at] == "e":
        at += 1

    return word[at] if at < len(word) else None


def unit_last(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return ending_unit(word)[0]


def ending_unit(word: tuple[str, ...]) -> tuple[str, int]:
    """
    The last sign of a group as ring4 writes signs: aiin and ar are single items there.

    Returns:
        The item (aiin for a + strokes + n, ar for a + r or a + strokes + r, else the last glyph)
        and the number of glyphs it takes.
    """
    if len(word) >= 3 and word[-3] == "a" and word[-2].startswith("i") and word[-1] in ("n", "r"):
        return ("aiin" if word[-1] == "n" else "ar"), 3

    if len(word) >= 2 and word[-2] == "a" and word[-1] == "r":
        return "ar", 2

    return word[-1], 1


def first_in(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return next((GALLOWS.get(glyph, glyph) for glyph in word if GALLOWS.get(glyph, glyph) in member), None)


def last_in(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return first_in(word[::-1], member)


def first_in_after_start(word: tuple[str, ...], member: frozenset[str]) -> str | None:
    return first_in(without_start(word), member)


def total_hits(read: Reading, blocks: list[Block], layer: dict[tuple[int, int], np.ndarray]) -> np.ndarray:
    """
    Columns in which two lines of a block give the same plain value, summed over all pairs of lines.
    """
    total = np.zeros(next(iter(layer.values())).shape[0], dtype=np.int32)
    for at, block in enumerate(blocks):
        setting = settings(read, [ID[sign_token(line.sign)] for line in block.lines])
        for one in range(len(block.lines)):
            for two in range(one + 1, len(block.lines)):
                shared = min(len(block.lines[one].units), len(block.lines[two].units))
                total += hits(read, setting[one], setting[two], layer[(at, one)][:, :shared], layer[(at, two)][:, :shared])

    return total


def settings(read: Reading, signs: list[int]) -> list[int]:
    """
    The row of the decoder's table each line of a block is read through.
    """
    if read.setting == "sign":
        return signs

    if read.setting == "none":
        return [0] * len(signs)

    shifts = []
    for at, sign in enumerate(signs):
        here = read.index[sign]
        there = read.index[signs[(at + 1) % len(signs)]]
        shifts.append(int((here - there) % read.modulus) if here >= 0 and there >= 0 else -1)

    return shifts


def hits(read: Reading, here: int, there: int, one: np.ndarray, two: np.ndarray) -> np.ndarray:
    """
    Agreeing columns of two lines for every arrangement; one and two are (arrangements, columns).
    """
    if read.kind == "table":
        plain = read.table[here][one]
        return ((plain == read.table[there][two]) & (plain >= 0)).sum(axis=1)

    if read.kind == "free":
        return best_constant_shift(read, one, two)

    return matching_repeats(read, one, two)


def best_constant_shift(read: Reading, one: np.ndarray, two: np.ndarray) -> np.ndarray:
    first_index = read.index[one]
    second_index = read.index[two]
    valid = (first_index >= 0) & (second_index >= 0)
    shift = (first_index.astype(np.int64) - second_index) % read.modulus
    rows = np.repeat(np.arange(one.shape[0]), one.shape[1]).reshape(one.shape)
    counts = np.bincount((rows * read.modulus + shift)[valid], minlength=one.shape[0] * read.modulus)
    return counts.reshape(one.shape[0], read.modulus).max(axis=1)


def matching_repeats(read: Reading, one: np.ndarray, two: np.ndarray) -> np.ndarray:
    """
    Pairs of columns that carry the same sign in the first line and the same sign in the second.
    """
    first_sign = read.index[one]
    second_sign = read.index[two]
    valid = (first_sign >= 0) & (second_sign >= 0)
    both = (first_sign[:, :, None] == first_sign[:, None, :]) & (second_sign[:, :, None] == second_sign[:, None, :])
    both &= valid[:, :, None] & valid[:, None, :]
    upper = np.triu(np.ones((one.shape[1], one.shape[1]), dtype=bool), k=1)
    return (both & upper[None, :, :]).sum(axis=(1, 2))


def reading(decoder: tuple, wheel: Wheel, merge: int, bench: int) -> Reading:
    """
    The decoder as a table: row = setting of the line, column = carried sign, cell = plain value.
    """
    kind = decoder[0]
    if kind in SHIFT_RULES:
        return shift_reading(kind, *alphabet(decoder[1], wheel, merge, bench))

    if kind == "ZERO":
        return Reading("table", np.stack([same_signs(merge), np.full(SIZE + 1, -1, dtype=np.int16)]), "none")

    if kind == "ISO":
        return Reading("iso", None, "none", same_signs(merge))

    row = on_row(wheel, merge, bench)
    ring4 = on_ring4(wheel, merge, bench)
    if kind.startswith("G"):
        return Reading("table", bucket_table(kind, decoder[1] if len(decoder) > 1 else 0, row, ring4, wheel), "sign")

    return Reading("table", angle_table(kind, decoder[1], row, ring4, wheel), "sign")


def shift_reading(kind: str, index: np.ndarray, modulus: int) -> Reading:
    direction = 1 if kind.endswith("-") else -1
    if kind == "FREE":
        return Reading("free", None, "none", index, modulus)

    if kind.startswith("SIGN"):
        valid = (index[:, None] >= 0) & (index[None, :] >= 0)
        table = np.where(valid, (index[None, :].astype(np.int64) - direction * index[:, None]) % modulus, -1)
        return Reading("table", table.astype(np.int16), "sign", index, modulus)

    shifts = np.arange(modulus)
    table = np.where(index[None, :] >= 0, (index[None, :].astype(np.int64) - direction * shifts[:, None]) % modulus, -1)
    table = np.vstack([table, np.full((1, SIZE + 1), -1)])
    return Reading("table", table.astype(np.int16), "pairshift", index, modulus)


def alphabet(name: str, wheel: Wheel, merge: int, bench: int) -> tuple[np.ndarray, int]:
    if name == "ROW":
        return on_row(wheel, merge, bench), ROW_PLACES

    if name == "R4D":
        return dense_on_ring4(wheel, merge, bench)

    ring4 = on_ring4(wheel, merge, bench)
    if name == "R4Q":
        return np.where(ring4 >= 0, ring4 % 9, -1).astype(np.int16), 9

    return ring4, int(name[3:])


def on_row(wheel: Wheel, merge: int, bench: int) -> np.ndarray:
    index = np.full(SIZE + 1, -1, dtype=np.int16)
    for place, sign in enumerate(wheel.row):
        index[ID[sign]] = place

    return with_aliases(index, merge, bench)


def on_ring4(wheel: Wheel, merge: int, bench: int) -> np.ndarray:
    """
    The place of the first occurrence of every item of ring4, counted from its start bar.
    """
    index = np.full(SIZE + 1, -1, dtype=np.int16)
    for place in reversed(range(len(wheel.ring4))):
        index[ID[wheel.ring4[place]]] = place

    return with_aliases(index, merge, bench)


def dense_on_ring4(wheel: Wheel, merge: int, bench: int) -> tuple[np.ndarray, int]:
    index = np.full(SIZE + 1, -1, dtype=np.int16)
    rank = 0
    for text in wheel.ring4:
        if text in LONG_WORDS or index[ID[text]] >= 0:
            continue

        index[ID[text]] = rank
        rank += 1

    return with_aliases(index, merge, bench), rank


def with_aliases(index: np.ndarray, merge: int, bench: int) -> np.ndarray:
    index[ID["p"]] = index[ID["f"]]
    if merge:
        index[ID["t"]] = index[ID["k"]]

    if bench == 1:
        index[ID["ch"]] = index[ID["sh"]] = index[ID["c"]]

    if bench == 2:
        index[ID["e"]] = index[ID["c"]]

    return index


def same_signs(merge: int) -> np.ndarray:
    """
    Every glyph as itself; with merge the variants that carry nothing are one sign.
    """
    index = np.arange(SIZE + 1, dtype=np.int16)
    index[SIZE] = -1
    index[ID["f"]] = index[ID["p"]]
    if merge:
        index[ID["t"]] = index[ID["k"]]
        index[ID["sh"]] = index[ID["ch"]]
        for token, number in ID.items():
            if token.startswith("i"):
                index[number] = index[ID["i"]]

    return index


def bucket_table(kind: str, quarter: int, row: np.ndarray, ring4: np.ndarray, wheel: Wheel) -> np.ndarray:
    """
    The two wheels with every quarter holding the same number of cells (ring4 9, the row 17).

    G1: the line's sign on ring4 stands under o of the row; the carried sign is found on ring4 and the
        row place over it is read.
    G2: the line's sign on the row stands over the first cell of ring4; ring4 to row as in G1.
    G3: setting as G1; the carried sign is found on the row, `quarter` quarters on from the index, and
        the item of ring4 under it is read.
    G4: setting as G2; row to ring4 as in G3.
    """
    setting = (ring4 if kind in ("G1", "G3") else row).astype(np.int64)[:, None]
    sign = (ring4 if kind in ("G1", "G2") else row).astype(np.int64)[None, :]
    valid = (setting >= 0) & (sign >= 0)
    if kind == "G1":
        plain = TO_ROW_PLACE[(sign - setting) % RING4_CELLS]
    elif kind == "G2":
        plain = (setting + TO_ROW_PLACE[sign % RING4_CELLS]) % ROW_PLACES
    elif kind == "G3":
        plain = items_of(wheel)[(setting + TO_RING4_CELL[(sign + ROW_PLACES * quarter) % ROW_CELLS]) % RING4_CELLS]
    else:
        plain = items_of(wheel)[TO_RING4_CELL[(sign - setting + ROW_PLACES * quarter) % ROW_CELLS]]

    return np.where(valid, plain, -1).astype(np.int16)


def items_of(wheel: Wheel) -> np.ndarray:
    """
    The items of ring4 cell by cell as numbers; the start bar is the last cell.
    """
    return np.array([ID[text] for text in wheel.ring4] + [ID[BAR]], dtype=np.int16)


def angle_table(kind: str, quarter: int, row: np.ndarray, ring4: np.ndarray, wheel: Wheel) -> np.ndarray:
    """
    The two wheels by the angles of the drawing; the inner wheel is turned so that the index stands.

    A1: the line's sign on ring4 under o of the row in `quarter`; carried sign on ring4, row place read.
    A2: the line's sign on the row in `quarter` over the first o of ring4; ring4 to row.
    A3: setting as A1; carried sign on the row in `quarter`, item of ring4 under it read.
    A4: setting as A2; row to ring4.
    """
    row_angle = ROW_MIDDLE[quarter][np.maximum(row, 0)]
    ring4_angle = RING4_MIDDLE[np.maximum(ring4, 0)]
    row_index = ROW_MIDDLE[quarter][wheel.row.index("o")]
    ring4_index = RING4_MIDDLE[wheel.ring4.index("o")]
    if kind in ("A1", "A3"):
        turn = row_index - ring4_angle[:, None]
        valid = ring4[:, None] >= 0
    else:
        turn = row_angle[:, None] - ring4_index
        valid = row[:, None] >= 0

    if kind in ("A1", "A2"):
        valid = valid & (ring4[None, :] >= 0)
        plain = ROW_CELL_AT[bins_of(ring4_angle[None, :] + turn)] % ROW_PLACES
    else:
        valid = valid & (row[None, :] >= 0)
        plain = items_of(wheel)[RING4_PLACE_AT[bins_of(row_angle[None, :] - turn)]]

    return np.where(valid, plain, -1).astype(np.int16)


def bins_of(angle: np.ndarray) -> np.ndarray:
    return np.floor((angle % 360) * BINS / 360).astype(np.int64) % BINS


def sign_dealt_scores(variant: Variant, blocks: list[Block], wheel: Wheel, draws: int, rng: np.random.Generator) -> np.ndarray | None:
    """
    Null (b): totals with the signs of the lines dealt anew among the lines of these blocks.

    Returns:
        A vector of draws totals, or None where the decoder does not use the sign of the line.
    """
    decoder, rule, merge, bench = variant
    read = reading(decoder, wheel, merge, bench)
    if read.setting == "none":
        return None

    layers = written_layers(blocks, rule, family_of(decoder), bench)
    pool = [ID[sign_token(line.sign)] for block in blocks for line in block.lines]
    totals = np.zeros(draws, dtype=np.int32)
    for draw in range(draws):
        dealt_signs = iter(rng.permutation(pool))
        signs = [[int(next(dealt_signs)) for _ in block.lines] for block in blocks]
        totals[draw] = sum(written_total(read, blocks, layer, signs) for layer in layers)

    return totals


def wheel_dealt_scores(variant: Variant, blocks: list[Block], wheel: Wheel, draws: int, rng: np.random.Generator) -> np.ndarray | None:
    """
    Null (c): totals with the items of the wheel dealt anew among its places.

    Returns:
        A vector of draws totals, or None where the decoder does not use the wheel.
    """
    decoder, rule, merge, bench = variant
    if family_of(decoder) == "ANY":
        return None

    layers = written_layers(blocks, rule, family_of(decoder), bench)
    signs = signs_of(blocks)
    totals = np.zeros(draws, dtype=np.int32)
    for draw in range(draws):
        read = reading(decoder, dealt(wheel, rng), merge, bench)
        totals[draw] = sum(written_total(read, blocks, layer, signs) for layer in layers)

    return totals


def score(variant: Variant, blocks: list[Block], wheel: Wheel) -> int:
    decoder, rule, merge, bench = variant
    read = reading(decoder, wheel, merge, bench)
    return sum(written_total(read, blocks, layer, signs_of(blocks)) for layer in written_layers(blocks, rule, family_of(decoder), bench))


def signs_of(blocks: list[Block]) -> list[list[int]]:
    return [[ID[sign_token(line.sign)] for line in block.lines] for block in blocks]


def written_layers(blocks: list[Block], rule: str | tuple, family: str, bench: int) -> list[dict[tuple[int, int], np.ndarray]]:
    """
    The carried signs of the leaf as written, one layer per rule of the variant.
    """
    member = members(family, bench)
    rules = rule if isinstance(rule, tuple) else (rule,)
    return [{(at, number): carried_ids(line, name, member)[None, :] for at, block in enumerate(blocks) for number, line in enumerate(block.lines)} for name in rules]


def written_total(read: Reading, blocks: list[Block], layer: dict[tuple[int, int], np.ndarray], signs: list[list[int]]) -> int:
    total = 0
    for at, block in enumerate(blocks):
        setting = settings(read, signs[at])
        for one in range(len(block.lines)):
            for two in range(one + 1, len(block.lines)):
                shared = min(len(block.lines[one].units), len(block.lines[two].units))
                total += int(hits(read, setting[one], setting[two], layer[(at, one)][:, :shared], layer[(at, two)][:, :shared])[0])

    return total


def dealt(wheel: Wheel, rng: np.random.Generator) -> Wheel:
    """
    The wheel with its items dealt anew: the 17 signs among the places of the row, on ring4 marks
    among mark places and words among word places.
    """
    ring4 = list(wheel.ring4)
    for kind in ("mark", "word"):
        places = [at for at, known in enumerate(RING4_KINDS) if known == kind]
        for at, source in zip(places, rng.permutation(places)):
            ring4[at] = wheel.ring4[source]

    return Wheel(tuple(wheel.row[at] for at in rng.permutation(ROW_PLACES)), tuple(ring4))


def share(real: float, drawn: np.ndarray) -> float:
    """
    Share of null draws at least as high as the real value, the real value counted among them.
    """
    return float((np.sum(drawn >= real) + 1) / (len(drawn) + 1))


def name_of(variant: Variant) -> str:
    decoder, rule, merge, bench = variant
    rule_name = "+".join(rule) if isinstance(rule, tuple) else rule
    return f"{'/'.join(str(part) for part in decoder)} | {rule_name} | merge {merge} | bench {bench}"


def read_out(variant: Variant, block: Block, wheel: Wheel) -> list[list[list[tuple[str, str]]]]:
    """
    What a variant reads in a block, for showing: for every rule of the variant and every line the
    carried sign and the plain value of each column ('-' where there is none).
    """
    decoder, rule, merge, bench = variant
    read = reading(decoder, wheel, merge, bench)
    member = members(family_of(decoder), bench)
    setting = settings(read, [ID[sign_token(line.sign)] for line in block.lines])
    shown = []
    for name in rule if isinstance(rule, tuple) else (rule,):
        lines = []
        for at, line in enumerate(block.lines):
            columns = []
            for sign in carried_ids(line, name, member):
                if read.kind == "table":
                    value = int(read.table[setting[at]][sign])
                else:
                    value = int(read.index[sign])

                columns.append((TOKENS[sign] if sign >= 0 else "-", value_name(decoder, value, wheel, merge, bench)))

            lines.append(columns)

        shown.append(lines)

    return shown


def value_name(decoder: tuple, value: int, wheel: Wheel, merge: int, bench: int) -> str:
    if value < 0:
        return "-"

    kind = decoder[0]
    if kind in ("G3", "G4", "A3", "A4", "ZERO", "ISO"):
        return TOKENS[value]

    if kind in ("G1", "G2", "A1", "A2") or kind in SHIFT_RULES and decoder[1] == "ROW":
        return f"{wheel.row[value]}@{value}"

    if decoder[1] == "R4D":
        index, _ = dense_on_ring4(wheel, 0, 0)
        return f"{next(TOKENS[number] for number in range(SIZE) if index[number] == value and TOKENS[number] != 'p')}@{value}"

    return f"cell{value}"


def all_tokens() -> list[str]:
    tokens = {BAR, "aiin", "ar", "p", "f", "i", "ii", "iii", "e", "ch", "sh", "c", "k", "t"}
    for leaf in ("leaf_remotefox", "leaf_project"):
        for block in PACK[leaf]:
            for line in block["lines"]:
                tokens.add(sign_token(line["sign"]))
                words = line["words"] if "words" in line else ["".join(column) for column in line["columns"]]
                tokens.update(glyph for word in words for glyph in glyphs(word))

    tokens.update(item["sign"] for item in PACK["row"])
    for ring in ("ring1", "ring3", "ring4"):
        for item in PACK[ring]:
            tokens.add(item["text"])
            tokens.update(glyphs(item["text"]))

    return sorted(tokens)


def cell_lookup(items: list[dict]) -> np.ndarray:
    """
    For every tenth of a degree the item standing there: the one whose span holds the angle, else
    the one with the nearest middle.
    """
    lookup = np.zeros(BINS, dtype=np.int16)
    for at in range(BINS):
        angle = (at + 0.5) * 360 / BINS
        inside = [number for number, item in enumerate(items) if (angle - item["start"]) % 360 <= (item["end"] - item["start"]) % 360]
        if inside:
            lookup[at] = inside[0]
            continue

        lookup[at] = min(range(len(items)), key=lambda number: min((angle - items[number]["middle"]) % 360, (items[number]["middle"] - angle) % 360))

    return lookup


@dataclass(frozen=True)
class Line:
    sign: str
    units: tuple[tuple[str, ...], ...]


@dataclass(frozen=True)
class Block:
    name: str
    lines: tuple[Line, ...]


@dataclass(frozen=True)
class Wheel:
    row: tuple[str, ...]
    ring4: tuple[str, ...]


@dataclass
class Reading:
    kind: str
    table: np.ndarray | None
    setting: str
    index: np.ndarray | None = None
    modulus: int = 0


EXTRACTORS = {
    "first": first,
    "second": second,
    "last": last,
    "penult": penult,
    "after_start": after_start,
    "gallows": gallows,
    "after_gallows": after_gallows,
    "before_e": before_e,
    "after_e": after_e,
    "unit_last": unit_last,
    "first_in": first_in,
    "last_in": last_in,
    "first_in_after_start": first_in_after_start,
}
DECODERS = (
    tuple((rule, name) for name in SHIFT_ALPHABETS for rule in SHIFT_RULES)
    + (("G1",), ("G2",))
    + tuple((kind, quarter) for kind in ("G3", "G4", "A1", "A2", "A3", "A4") for quarter in range(4))
    + (("ZERO",), ("ISO",))
)
TOKENS = all_tokens()
ID = {token: number for number, token in enumerate(TOKENS)}
SIZE = len(TOKENS)
REAL = Wheel(tuple(item["sign"] for item in PACK["row"][:ROW_PLACES]), tuple(item["text"] for item in PACK["ring4"]))
RING4_KINDS = tuple(item["kind"] for item in PACK["ring4"])
LONG_WORDS = frozenset(item["text"] for item in PACK["ring4"] if item["kind"] == "word" and item["text"] != "aiin")
ROW_MIDDLE = np.array([[PACK["row"][quarter * ROW_PLACES + place]["middle"] for place in range(ROW_PLACES)] for quarter in range(4)])
RING4_MIDDLE = np.array([item["middle"] for item in PACK["ring4"]])
ROW_CELL_AT = cell_lookup(PACK["row"])
RING4_PLACE_AT = cell_lookup(PACK["ring4"])
