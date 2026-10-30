"""
The seam table in the alphabet of the wheel (I90 again): the text read in units (Reader, Text), the groups of marks
of rings 1 and 3 (ring_items, groups), the fit of a table of the last unit of a word against the first of the next
(fit, FLOOR) and its printout (show). Taken verbatim from seam_table_canon.py in phase 1b of the refactor; the
reader in an Alphabet of box.sources and over every spelling of a word since the battery (phase 3a).
"""

from __future__ import annotations

import csv
import math
import random
import itertools
import word_parts
import numpy as np
import canon_alphabet as canon
import f57v_reading as reading
from pathlib import Path
from collections import Counter
from collections.abc import Iterable
from box.sources.alphabet import Alphabet

RINGS = Path("f57v_prstence.tsv")
MOST = 4096
FLOOR = 150
SHOWN = {"start": 7, "first": 13, "ending": 9}
STRONG_MIN = 20.0
FLOOR_I90 = 5
ENDINGS = sorted([("e", "e", "d", "y"), ("e", "d", "y"), ("e", "e", "y"), ("d", "y"), ("e", "y"), ("y",), ("o", "l"), ("o", "r"), ("l",), ("r",), ("n",)], key=len, reverse=True)
FEATURES = ("last", "first", "start", "ending")
NOTHING = "nic"
Word = tuple[str, ...]
Spellings = tuple[str, ...]


class Reader:
    """
    The distributions of a word's features over its readings in the alphabet (every spelling of the word an equal
    share, every reading of a spelling an equal share of that), cached by the spellings.
    """

    def __init__(self, alphabet: Alphabet) -> None:
        self.alphabet = alphabet
        self.cache: dict[tuple[str, ...], dict] = {}
        self.capped: set[str] = set()

    @property
    def rs_hook(self) -> bool:
        return self.alphabet.rs_hook

    def features(self, *variants: str) -> dict:
        if variants not in self.cache:
            self.cache[variants] = self.compute(variants)
        return self.cache[variants]

    def compute(self, variants: tuple[str, ...]) -> dict:
        out = {name: Counter() for name in (*FEATURES, "shape")}
        for written in variants:
            units = self.alphabet.units(written)
            if math.prod(len(u) for u in units) > MOST:
                self.capped.add(written)
            combos = list(itertools.islice(itertools.product(*units), MOST))
            weight = 1 / len(combos) / len(variants)
            for combo in combos:
                symbols = tuple(s for part in combo for s in part)
                prefix, rest, ending = split(symbols)
                out["last"][symbols[-1]] += weight
                out["first"][symbols[0]] += weight
                out["start"]["".join(prefix) or "-"] += weight
                out["ending"]["".join(ending) or "-"] += weight
                out["shape"]["".join(prefix) or NOTHING, (rest + ending)[0] if rest + ending else "-"] += weight
        return out


def split(symbols: Word) -> tuple[Word, Word, Word]:
    """Beginning, core and ending of a word in the wheel's units; an a-family unit at the end is an ending."""
    prefix = next((p for p in word_parts.PREFIXES if symbols[: len(p)] == p and len(symbols) > len(p)), ())
    rest = symbols[len(prefix) :]
    if rest and canon.A_FAMILY.fullmatch(rest[-1]):
        return prefix, rest[:-1], rest[-1:]
    ending = next((e for e in ENDINGS if rest[-len(e) :] == e and len(rest) >= len(e)), ())
    return prefix, rest[: len(rest) - len(ending)], ending


def corpus_lines(paragraphs: list) -> list[list[Spellings]]:
    """The lines of corpus.paragraphs as words of one spelling each (ZL)."""
    return [[("".join(word),) for word in line] for paragraph in paragraphs for line in paragraph]


def text_lines(text: Iterable) -> list[list[Spellings]]:
    """The lines of a box.sources Text as the spellings of every word (his {a|b} all, the main first)."""
    return [[word.variants for word in line] for page in text for line in page.lines()]


class Text:
    """
    The lines of one stack and hands as type ids, and the weighted tables of the seam on them. A word is the tuple
    of its spellings (corpus_lines, text_lines); the pairs keep the words of more than one glyph as written (the
    main spelling).
    """

    def __init__(self, lines_of_words: list[list[Spellings]], reader: Reader) -> None:
        self.reader = reader
        written, lines, valid = [], [], []
        for key, line in enumerate(lines_of_words):
            for word in line:
                written.append(word)
                lines.append(key)
                valid.append(len(canon.GLYPHS.findall(word[0])) > 1)
        self.types = list(dict.fromkeys(written))
        index = {w: i for i, w in enumerate(self.types)}
        self.ids = np.array([index[w] for w in written], dtype=np.int64)
        self.lines = np.array(lines, dtype=np.int64)
        self.valid = np.array(valid, dtype=bool)
        self.values = {name: list(dict.fromkeys(v for w in self.types for v in reader.features(*w)[name])) for name in FEATURES}
        self.matrices = {name: self.matrix(name) for name in FEATURES}
        self.pairs = float(self.pair_ids(self.ids, self.valid)[0].size)

    def matrix(self, name: str) -> np.ndarray:
        column = {v: i for i, v in enumerate(self.values[name])}
        m = np.zeros((len(self.types), len(column)))
        for t, w in enumerate(self.types):
            for v, weight in self.reader.features(*w)[name].items():
                m[t, column[v]] = weight
        return m

    def pair_ids(self, ids: np.ndarray, valid: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        keep = (self.lines[:-1] == self.lines[1:]) & valid[:-1] & valid[1:]
        return ids[:-1][keep], ids[1:][keep]

    def counts(self, name: str, ids: np.ndarray, valid: np.ndarray) -> np.ndarray:
        a, b = self.pair_ids(ids, valid)
        return self.matrices["last"][a].T @ self.matrices[name][b]

    def table(self, name: str, deals: int, rng: random.Random) -> Table:
        observed = self.counts(name, self.ids, self.valid)
        generator = np.random.default_rng(rng.randrange(2**32))
        null = []
        for _ in range(deals):
            order = np.lexsort((generator.random(self.ids.size), self.lines))
            null.append(self.counts(name, self.ids[order], self.valid[order]))
        return Table(self.values["last"], self.values[name], observed, np.array(null), SHOWN[name])

    def starts(self) -> dict[tuple[str, str], Counter]:
        """Weighted starts of the second word by (last unit of the first word, first unit of the rest of the second)."""
        a, b = self.pair_ids(self.ids, self.valid)
        pairs = Counter(zip(a.tolist(), b.tolist()))
        out: dict[tuple[str, str], Counter] = {}
        for (x, y), times in pairs.items():
            ends = self.reader.features(*self.types[x])["last"]
            shapes = self.reader.features(*self.types[y])["shape"]
            for end, we in ends.items():
                for (start, first), ws in shapes.items():
                    out.setdefault((end, first), Counter())[start] += times * we * ws
        return out


class Table:
    def __init__(self, rows: list[str], columns: list[str], observed: np.ndarray, null: np.ndarray, shown: int) -> None:
        self.rows, self.columns, self.observed, self.width = rows, columns, observed, shown
        with np.errstate(divide="ignore", invalid="ignore"):
            self.lift = lifts(observed)
            dealt = np.array([lifts(n) for n in null])
            mean, sd = np.nanmean(dealt, axis=0), np.nanstd(dealt, axis=0, ddof=1)
            self.z = np.where(sd > 0, (self.lift - mean) / sd, np.nan)
        self.bits = bits(observed)
        self.null_bits = float(np.mean([bits(n) for n in null]))

    def shown(self) -> tuple[list[int], list[int]]:
        row_sums, column_sums = self.observed.sum(axis=1), self.observed.sum(axis=0)
        rows = [i for i in np.argsort(-row_sums) if row_sums[i] >= FLOOR]
        return rows, list(np.argsort(-column_sums)[: self.width])

    def print(self) -> None:
        rows, columns = self.shown()
        print("          " + "".join(f"{show(self.columns[c]):>13}" for c in columns) + "      pairs")
        for r in rows:
            cells = "".join(f"{self.lift[r, c]:6.2f} ({self.z[r, c]:4.0f})" for c in columns)
            print(f"    -{show(self.rows[r]):5}" + cells + f"{self.observed[r].sum():9.0f}")

    def strongest(self) -> list[tuple[str, str, float, float, float]]:
        row_sums = self.observed.sum(axis=1)
        cells = [(self.rows[r], self.columns[c], float(self.lift[r, c]), float(self.z[r, c]), float(self.observed[r, c])) for r in range(len(self.rows)) for c in range(len(self.columns)) if self.observed[r, c] >= STRONG_MIN and row_sums[r] >= FLOOR]
        return sorted(cells, key=lambda cell: -cell[2])

    def cell(self, row: str, column: str) -> tuple[float, float, float] | None:
        if row not in self.rows or column not in self.columns:
            return None
        r, c = self.rows.index(row), self.columns.index(column)
        return float(self.lift[r, c]), float(self.z[r, c]), float(self.observed[r, c])


def lifts(table: np.ndarray) -> np.ndarray:
    """Observed / expected under independence of row and column, cell by cell."""
    return table * table.sum() / np.outer(table.sum(axis=1), table.sum(axis=0))


def bits(table: np.ndarray) -> float:
    total = table.sum()
    expected = np.outer(table.sum(axis=1), table.sum(axis=0)) / total
    nonzero = table > 0
    return float((table[nonzero] / total * np.log2(table[nonzero] / expected[nonzero])).sum())


def ring_items() -> dict[str, list[tuple[str, float, float]]]:
    """The items of the rings as f57v_turntable.ring_items reads them (that module needs quickjs)."""
    with RINGS.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    return {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}


def groups(ring: str, items: list[str]) -> list[tuple[list[str], str, str]]:
    """Runs of marks with the word before and the word after (the ring read as a circle)."""
    marked = [len(canon.GLYPHS.findall(item)) == 1 or (ring, item) in reading.RED for item in items]
    begin = marked.index(False)
    items, marked = items[begin:] + items[:begin], marked[begin:] + marked[:begin]
    out, run = [], []
    for place, (item, mark) in enumerate(zip(items, marked)):
        if mark:
            run.append(item)
            if place + 1 == len(items) or not marked[place + 1]:
                out.append((run, items[place - len(run)], items[(place + 1) % len(items)]))
                run = []
    return out


def fit(starts: dict, reader: Reader, mark: str, word: str) -> tuple[float | None, str]:
    ends = reader.features(mark)["last"]
    shapes = reader.features(word)["shape"]
    hit = weight = 0.0
    shown = ""
    for end, we in ends.items():
        for (start, first), ws in shapes.items():
            found = starts.get((end, first), Counter())
            total = sum(found.values())
            if not shown:
                shown = f"after -{show(end)} before {show(first)}: wheel {show(start)}, text ({total:.0f}): " + (", ".join(f"{show(s)} {t / total:.0%}" for s, t in found.most_common(3)) if total else "-")
            if total < FLOOR_I90:
                continue
            weight += we * ws
            hit += we * ws * (found.most_common(1)[0][0] == start)
    return (hit / weight if weight else None), shown


def show(value: str) -> str:
    return "".join(f"‹{ord(ch) - canon.PRIVATE_USE}›" if ord(ch) >= canon.PRIVATE_USE else ch for ch in value)
