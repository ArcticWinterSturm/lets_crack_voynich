"""
Shared pieces of the cracker 'zdroj': ring 3 (and ring 1) of the wheel of f57v taken as the text that the
lines of the leaf f66r render.

Lines     Loci f66r.50 to f66r.81. The first 13 lines (f66r.50 to f66r.62) are taken from the transcript of
          RemoteFox (his columns kept, a column of several words flattened in order); the rest from the
          project reading. Design lines are the blocks rary and qor (f66r.50, 51, 54, 55, 56).
Glyphs    c[ktpf]h | ch | sh | i+ | any sign; 169v 169 170 171 172 195 r? are single signs.
Forms     raw: glyphs as written. L1: t as k, f as p, sh as ch, cth as ckh, cfh as cph, a run of i as i, a
          run of e as e, final edy as ey. L2: L1 with p as k and cph as ckh (all gallows one sign).
Likeness  A cell of a ring (a word of three glyphs or more) against a word of the leaf: the fewest changes
          that make the cell a run of glyphs of the word (the word may have more at both ends).
          strict: length - 1.5 * changes when changes <= length // 4, else 0.
          graded: max(0, length - 2 * changes).
Run       Words of a line in order against the words of a ring in order (marks are free to skip), clockwise
          or anticlockwise, the ring a circle; a skipped word of either costs SKIP. Local: the best run.
Null (c)  The words of the ring dealt anew among its word places.
"""

from __future__ import annotations

import re
import json
import functools
import numpy as np
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
RARE = {"169v", "169", "170", "171", "172", "195", "r?"}
MERGED = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
GALLOWS_AS_ONE = {"p": "k", "cph": "ckh"}
DESIGN_BLOCKS = ("rary", "qor")
TRANSCRIPT_LOCI = 13
SKIP = 0.75


def leaf_lines() -> list[Line]:
    """
    The 32 written lines of the leaf, the first 13 from the transcript of RemoteFox.
    """
    lines: list[Line] = []
    his = [(block["column_word"], line) for block in PACK["leaf_remotefox"] for line in block["lines"]]
    project = [(block["column_word"], line) for block in PACK["leaf_project"] for line in block["lines"] if line["locus"]]
    for at, (project_block, line) in enumerate(project):
        if at < TRANSCRIPT_LOCI:
            block, mine = his[at]
            columns = mine["columns"]
            lines.append(Line(line["locus"], mine["sign"], block, [word for column in columns for word in column], columns, "transcript", project_block, line["sign"]))
            continue

        lines.append(Line(line["locus"], line["sign"], project_block, list(line["words"]), [[word] for word in line["words"]], "project", project_block, line["sign"]))
    return lines


def glyphs(text: str) -> tuple[str, ...]:
    if text in RARE:
        return (text,)

    return tuple(GLYPH.findall(text))


def norm(text: str, form: str) -> tuple[str, ...]:
    signs = glyphs(text)
    if form == "raw":
        return signs

    merged: list[str] = []
    for sign in signs:
        sign = MERGED.get(sign, sign)
        if sign[0] == "i":
            sign = "i"
        if form == "L2":
            sign = GALLOWS_AS_ONE.get(sign, sign)
        if sign == "e" and merged and merged[-1] == "e":
            continue

        merged.append(sign)

    if merged[-3:] == ["e", "d", "y"]:
        merged[-3:] = ["e", "y"]
    return tuple(merged)


def ring_items(name: str) -> list[dict]:
    return PACK[name]


def is_word(item: dict) -> bool:
    return item["kind"] == "word"


def ring_words(name: str) -> list[dict]:
    return [item for item in ring_items(name) if is_word(item)]


def lying_in(cell: tuple[str, ...], word: tuple[str, ...]) -> int:
    """
    The fewest changes that make the cell a run of glyphs of the word.
    """
    row = [0] * (len(word) + 1)
    for place, glyph in enumerate(cell, 1):
        above = row
        row = [place] + [0] * len(word)
        for at, other in enumerate(word, 1):
            row[at] = min(above[at] + 1, row[at - 1] + 1, above[at - 1] + (glyph != other))
    return min(row)


def likeness(cell: tuple[str, ...], word: tuple[str, ...], weighing: str) -> float:
    if len(cell) < 3:
        return 0.0

    changes = lying_in(cell, word)
    if weighing == "strict":
        return len(cell) - 1.5 * changes if changes <= len(cell) // 4 else 0.0

    return max(0.0, len(cell) - 2.0 * changes)


@functools.lru_cache(maxsize=None)
def text_likeness(cell: str, word: str, form: str, weighing: str) -> float:
    return likeness(norm(cell, form), norm(word, form), weighing)


def gains(cells: list[str], words: list[str], form: str, weighing: str) -> np.ndarray:
    """
    What every cell (rows) weighs in every word of a line (columns).
    """
    return np.array([[text_likeness(cell, word, form, weighing) for word in words] for cell in cells]).reshape(len(cells), len(words))


def dealt_tables(table: np.ndarray, draws: int, seed: int) -> np.ndarray:
    """
    Null (c): the rows of the table (the words of the ring) dealt anew; table 0 is the real one.
    """
    generator = np.random.default_rng(seed)
    orders = np.array([np.arange(len(table))] + [generator.permutation(len(table)) for _ in range(draws)])
    return table[orders]


def shuffled_tables(table: np.ndarray, draws: int, seed: int) -> np.ndarray:
    """
    Null (a): the columns of the table (the words of the line) shuffled; table 0 is the real one.
    """
    generator = np.random.default_rng(seed)
    orders = np.array([np.arange(table.shape[1])] + [generator.permutation(table.shape[1]) for _ in range(draws)])
    return np.transpose(table[:, orders], (1, 0, 2))


def run_scores(tables: np.ndarray, directions: tuple[int, ...] = (1, -1), skip: float = SKIP, circular: bool = True) -> np.ndarray:
    """
    The best local run of the words of a line along the ring, for every table of gains.

    Args:
        tables: Gains by draw, ring word (in ring order) and line word.
        directions: 1 clockwise, -1 anticlockwise.
        skip: The cost of a skipped word of the ring or of the line.
        circular: The ring words are a circle (a window of a ring is not).

    Returns:
        The best run for every draw.
    """
    draws, count, words = tables.shape
    best = np.zeros(draws)
    for direction in directions:
        around = tables if direction == 1 else tables[:, ::-1, :]
        above = np.zeros((draws, words + 1))
        for place in list(range(count)) * (2 if circular else 1):
            gain = around[:, place, :]
            row = np.zeros((draws, words + 1))
            for word in range(1, words + 1):
                value = np.maximum(above[:, word], row[:, word - 1]) - skip
                value = np.maximum(value, np.where(gain[:, word - 1] > 0, above[:, word - 1] + gain[:, word - 1], 0.0))
                row[:, word] = np.maximum(value, 0.0)
            best = np.maximum(best, row.max(axis=1))
            above = row
    return best


def run_pairs(table: np.ndarray, directions: tuple[int, ...] = (1, -1), skip: float = SKIP) -> tuple[float, int, list[tuple[int, int]]]:
    """
    The best run on the ring as it stands with its path: (score, direction, pairs of ring word and line word).
    """
    count, words = table.shape
    found: tuple[float, int, list[tuple[int, int]]] = (0.0, 1, [])
    for direction in directions:
        places = list(range(count))[::direction] * 2
        above: list[tuple[float, list[tuple[int, int]]]] = [(0.0, [])] * (words + 1)
        for place in places:
            row: list[tuple[float, list[tuple[int, int]]]] = [(0.0, [])] * (words + 1)
            for word in range(1, words + 1):
                options = [(0.0, []), (above[word][0] - skip, above[word][1]), (row[word - 1][0] - skip, row[word - 1][1])]
                if table[place, word - 1] > 0:
                    options.append((above[word - 1][0] + table[place, word - 1], above[word - 1][1] + [(place, word - 1)]))
                row[word] = max(options, key=lambda option: option[0])
                if row[word][0] > found[0]:
                    found = (row[word][0], direction, row[word][1])
            above = row
    return found


def share_at_least(null: np.ndarray, real: float) -> float:
    return float((null >= real - 1e-9).mean())


@dataclass
class Line:
    locus: str
    sign: str
    block: str
    words: list[str]
    columns: list[list[str]]
    reading: str
    project_block: str
    project_sign: str
    design: bool = field(init=False)

    def __post_init__(self) -> None:
        self.design = self.block in DESIGN_BLOCKS and self.reading == "transcript"


ROW_PLACE = {"o": 0, "l": 1, "d": 2, "r": 3, "v": 4, "x": 5, "k": 6, "m": 7, "f": 8, "p": 8, "169v": 9, "169": 9, "t": 10, "r?": 11, "170": 12, "171": 13, "y": 14, "c": 15, "172": 16, "195": 16}


def row_windows(place: int, name: str = "ring3") -> list[list[int]]:
    """
    The four windows of a row place on a ring as drawn: for every quarter the word places of the ring (indices
    into its word list, clockwise) whose middle lies between this place of the row and the same place of the
    next quarter.
    """
    words = ring_words(name)
    windows = []
    for quarter in range(4):
        start = PACK["row"][quarter * 17 + place]["middle"]
        width = (PACK["row"][((quarter + 1) % 4) * 17 + place]["middle"] - start) % 360
        inside = [(( item["middle"] - start) % 360, at) for at, item in enumerate(words) if (item["middle"] - start) % 360 < width]
        windows.append([at for _, at in sorted(inside)])
    return windows
