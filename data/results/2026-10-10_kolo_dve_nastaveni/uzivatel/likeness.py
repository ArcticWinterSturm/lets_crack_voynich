"""
A likeness of a written word to an item of the wheel that knows how self-similar the vocabulary is.

plain(word, item) = 1 - edit distance over glyphs / longer length, free variants merged
(k~t, p~f, ch~sh, cth~ckh~cph~cfh, ain~aiin), the best of the word and the item as written and
without their optional start (qo, o, d, y, s, q).
rarity(word, item) = -log10 of the share of the running words of the book (all pages but f66r and
f57v, 38 480 words) that are at least as like the item as the word is. A word everybody writes
next to daiin weighs little; shofol next to ofol weighs a lot.

The tables per item are cached in rarity_cache.json next to this file.
"""

from __future__ import annotations

import csv
import json
import math
import bisect
from pathlib import Path
from common import glyphs, merged, stripped

HERE = Path(__file__).parent
TOKENS = Path("/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich/data/corpus/tokens.tsv")
CACHE_FILE = HERE / "rarity_cache.json"
LEFT_OUT = {"f66r", "f57v"}


def shape(word: str) -> tuple[str, ...]:
    return tuple(merged(glyph) for glyph in glyphs(word))


def distance(first: tuple[str, ...], second: tuple[str, ...]) -> int:
    previous = list(range(len(second) + 1))
    for at, one in enumerate(first, 1):
        current = [at]
        for to, other in enumerate(second, 1):
            current.append(min(previous[to] + 1, current[to - 1] + 1, previous[to - 1] + (one != other)))
        previous = current
    return previous[-1]


def forms(word: str) -> list[tuple[str, ...]]:
    return list({shape(word), shape(stripped(word))})


PLAIN: dict[tuple[str, str], float] = {}


def plain(word: str, item: str) -> float:
    key = (word, item)
    if key not in PLAIN:
        best = 0.0
        for left in forms(word):
            for right in forms(item):
                best = max(best, 1 - distance(left, right) / max(len(left), len(right)))
        PLAIN[key] = round(best, 6)
    return PLAIN[key]


def book() -> dict[str, int]:
    counts: dict[str, int] = {}
    with TOKENS.open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            if row["page"] in LEFT_OUT or "?" in row["written"] or not row["written"]:
                continue

            counts[row["written"]] = counts.get(row["written"], 0) + 1
    return counts


class Rarity:
    """
    For every item asked: the sorted likenesses of the book's words to it, with running counts.
    """

    def __init__(self) -> None:
        self.tables: dict[str, tuple[list[float], list[int]]] = {}
        self.total = 0
        self.book: dict[str, int] | None = None
        if CACHE_FILE.exists():
            stored = json.loads(CACHE_FILE.read_text())
            self.total = stored["total"]
            self.tables = {item: (table[0], table[1]) for item, table in stored["tables"].items()}

    def table(self, item: str) -> tuple[list[float], list[int]]:
        if item not in self.tables:
            if self.book is None:
                self.book = book()
                self.total = sum(self.book.values())
            by_value: dict[float, int] = {}
            for word, count in self.book.items():
                value = plain(word, item)
                by_value[value] = by_value.get(value, 0) + count
            values = sorted(by_value)
            running = []
            above = 0
            for value in reversed(values):
                above += by_value[value]
                running.append(above)
            self.tables[item] = (values, running[::-1])
        return self.tables[item]

    def save(self) -> None:
        CACHE_FILE.write_text(json.dumps({"total": self.total, "tables": {item: [table[0], table[1]] for item, table in self.tables.items()}}))

    def of(self, word: str, item: str) -> float:
        """
        -log10 of the share of book words at least as like the item as the word is.
        """
        values, running = self.table(item)
        value = plain(word, item)
        at = bisect.bisect_left(values, value - 1e-9)
        count = running[at] if at < len(values) else 0
        return -math.log10((count + 1) / (self.total + 1))
