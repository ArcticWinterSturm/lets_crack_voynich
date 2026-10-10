"""
The marks of the f57v wheel and of the f66r column read from the pack, the steps of the reading 'znacky', and the
dealing of marks among their places.

Shared by the checking scripts of this directory. A mark is split into its signs ("vs" is v and s, "yf" is y and
f, "vo" is v and o; "ar" is a and r unless told otherwise). A group is a run of neighbouring marks between two
words of a ring. Step 1 of the reading writes r and s as one hook (HOOK); step 2 sorts the groups of two or more
signs by whether they hold o or the hook.

Dealing is done on whole arrays: every row of a dealt array is the same marks in a new order over the same
places. Nothing of the book is merged here; the book is read as raw EVA through label_pages.
"""

from __future__ import annotations

import re
import json
import numpy
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169", "t", "r?", "170", "171", "y", "c", "172"]
PLACE = {sign: at + 1 for at, sign in enumerate(ROW)} | {"p": 9}
SIGN = re.compile(r"169|170|171|172|195|sh|ch|r\?|.")
HOOK = {"r": "R", "s": "R"}
RINGS_OF_MARKS = ("ring3", "ring1")


def signs_of(mark: str, spread_ar: bool = True) -> list[str]:
    if mark == "ar" and not spread_ar:
        return ["ar"]

    return SIGN.findall(mark)


def mark_groups(ring: str, spread_ar: bool = True) -> list[list[str]]:
    """
    The runs of neighbouring marks of one ring, every mark split into its signs.

    Args:
        ring: "ring1", "ring3" or "ring4" of the pack.
        spread_ar: Write the mark "ar" as the two signs a and r.
    """
    groups: list[list[str]] = []
    after_mark = False
    for item in PACK[ring]:
        if item["kind"] != "mark":
            after_mark = False
            continue

        if after_mark:
            groups[-1] += signs_of(item["text"], spread_ar)
        else:
            groups.append(signs_of(item["text"], spread_ar))

        after_mark = True

    return groups


def loop_groups(spread_ar: bool = True) -> list[list[str]]:
    return [group for ring in RINGS_OF_MARKS for group in mark_groups(ring, spread_ar)]


def column_groups() -> list[tuple[str, list[str]]]:
    return [(block["column_word"], [line["sign"] for line in block["lines"]]) for block in PACK["leaf_project"]]


def renamed(groups: list[list[str]], names: dict[str, str]) -> list[list[str]]:
    return [[names.get(sign, sign) for sign in group] for group in groups]


def sorted_by_hubs(groups: list[list[str]], first: str, second: str) -> dict[str, list[list[str]]]:
    """
    Step 2 of the reading: the groups of two or more signs by which of the two hub signs they hold.
    """
    sorts: dict[str, list[list[str]]] = {"first": [], "second": [], "both": [], "neither": []}
    names = {(True, False): "first", (False, True): "second", (True, True): "both", (False, False): "neither"}
    for group in groups:
        if len(group) >= 2:
            sorts[names[(first in group, second in group)]].append(group)

    return sorts


def commonest(groups: list[list[str]], many: int = 4) -> list[tuple[str, int]]:
    return Counter(sign for group in groups for sign in group).most_common(many)


def show(groups: list[list[str]]) -> str:
    return " | ".join(" ".join(group) for group in groups)


def share(found: numpy.ndarray) -> float:
    return float(numpy.mean(found))


class Places:
    """
    The places of some groups of marks as one row, so that the marks can be dealt anew among them.
    """

    def __init__(self, groups: list[list[str]]) -> None:
        self.groups = groups
        self.signs = sorted({sign for group in groups for sign in group})
        self.code = {sign: at for at, sign in enumerate(self.signs)}
        self.sizes = numpy.array([len(group) for group in groups])
        self.starts = numpy.concatenate([[0], numpy.cumsum(self.sizes)[:-1]])
        self.written = numpy.array([self.code[sign] for group in groups for sign in group])
        self.group_of_place = numpy.repeat(numpy.arange(len(groups)), self.sizes)
        self.many = self.sizes >= 2

    def dealt(self, deals: int, rng: numpy.random.Generator, blocks: list[numpy.ndarray] | None = None) -> numpy.ndarray:
        """
        The written marks dealt anew, one deal per row.

        Args:
            deals: Number of deals.
            rng: Source of randomness.
            blocks: Sets of places inside which the marks are dealt; places in no block keep their mark. Without
                blocks all places are one block.
        """
        rows = numpy.tile(self.written, (deals, 1))
        for block in blocks if blocks is not None else [numpy.arange(len(self.written))]:
            rows[:, block] = rng.permuted(rows[:, block], axis=1)

        return rows

    def as_written(self) -> numpy.ndarray:
        return self.written[None, :]

    def places_of_groups(self, wanted: numpy.ndarray) -> numpy.ndarray:
        return numpy.flatnonzero(wanted[self.group_of_place])

    def holds(self, rows: numpy.ndarray, signs: list[str]) -> numpy.ndarray:
        """
        For every row and every group of two or more places: does the group hold one of the signs?
        """
        codes = [self.code[sign] for sign in signs if sign in self.code]
        inside = numpy.isin(rows, codes).astype(numpy.int16)
        held = numpy.add.reduceat(inside, self.starts, axis=1) > 0

        return held[:, self.many]

    def carried(self, rows: numpy.ndarray, first: str, second: str) -> tuple[numpy.ndarray, numpy.ndarray]:
        """
        The groups of two or more that hold the first or the second sign, and whether no group holds both.
        """
        with_first = self.holds(rows, [first])
        with_second = self.holds(rows, [second])

        return (with_first | with_second).sum(axis=1), ~(with_first & with_second).any(axis=1)

    def best_pair(self, rows: numpy.ndarray) -> numpy.ndarray:
        """
        The most groups of two or more that any two signs carry together, for every row.
        """
        held = [self.holds(rows, [sign]) for sign in self.signs]
        best = numpy.zeros(len(rows), dtype=int)
        for at, first in enumerate(held):
            for second in held[at + 1 :]:
                best = numpy.maximum(best, (first | second).sum(axis=1))

        return best

    def without_doubles(self, rows: numpy.ndarray) -> numpy.ndarray:
        """
        The rows in which no group holds the same sign twice.
        """
        clean = numpy.ones(len(rows), dtype=bool)
        for start, size in zip(self.starts, self.sizes):
            for first in range(start, start + size):
                for second in range(first + 1, start + size):
                    clean &= rows[:, first] != rows[:, second]

        return rows[clean]
