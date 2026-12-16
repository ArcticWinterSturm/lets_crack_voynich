"""Wheel inventory and stroke constraints. Positions are zero based internally."""

from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from box import sources

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-16_opposed"))
from opposed import discs, save

N = 68
ALL = (1 << N) - 1


def bits(mask: int):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def rotate(mask: int, n: int) -> int:
    n = int(n) % N
    return ((mask << n) | (mask >> (N - n))) & ALL


def places(mask: int) -> str:
    return " ".join(str(i + 1) for i in bits(mask)) or "-"


def fragments(hit, skip: bool) -> tuple:
    if hit is None:
        return ((), ())
    direct, omit = set(), set()
    for start in range(len(hit.signs)):
        for end in range(start + 1, len(hit.signs) + 1):
            segment = hit.signs[start:end]
            direct.add("".join(segment))
            if skip:
                for k in range(1, len(segment) - 1):
                    if segment[k] == "o":
                        omit.add("".join(segment[:k] + segment[k + 1 :]))
    return tuple(sorted(direct)), tuple(sorted(omit - direct))


@lru_cache(None)
def tables(skip: bool) -> tuple:
    standing = discs("unit").standing(0)
    left, right = defaultdict(int), defaultdict(int)
    for i in range(N):
        for r, hit in standing.on_spoke(i).items():
            lookup = left if r == 1 else right
            for flag, words in enumerate(fragments(hit, skip)):
                for w in words:
                    lookup[w, flag] |= 1 << i
    return dict(left), dict(right)


class Reader:
    def __init__(self, skip=True, outer=True):
        self.skip = skip
        self.outer = outer
        self.head, self.tail = tables(skip)

    def cuts(self, word: str, silent: bool = False):
        for split in range(0 if silent else 1, len(word) + (1 if silent else 0)):
            left, right = word[:split], word[split:]
            for a, b in ([(0, 0), (0, 1), (1, 0)] if self.skip else [(0, 0)]):
                x = self.head.get((left, a), 0) if left else (0 if a else ALL)
                y = self.tail.get((right, b), 0) if right else (0 if b else ALL)
                if x and y:
                    yield (x, y) if self.outer else (y, x)

    @lru_cache(None)
    def states(self, word: str, silent: bool = False) -> tuple:
        """For each ending position j, list all p minus j in a bit mask."""
        groups = defaultdict(int)
        for selected, finish in self.cuts(word, silent):
            for j in bits(finish):
                groups[j] |= rotate(selected, -j)
        return tuple(sorted(groups.items()))

    @lru_cache(None)
    def signature(self, word: str) -> tuple:
        finish = diff = 0
        for j, d in self.states(word):
            finish |= 1 << j
            diff |= d
        return finish, diff

    def pair(self, a: str, b: str) -> int:
        return sums(self.signature(a)[0], self.signature(b)[1])

    def triple(self, a: str, b: str, c: str) -> int:
        starts = self.signature(a)[0]
        ends = self.signature(c)[1]
        possible = 0
        for j, d in self.states(b):
            possible |= sums(starts, d) & rotate(ends, j)
        return possible


@lru_cache(None)
def sums(a: int, b: int) -> int:
    if a.bit_count() > b.bit_count():
        a, b = b, a
    result = 0
    for i in bits(a):
        result |= rotate(b, i)
    return result


def corpus(name: str) -> dict:
    book = sources.pages(name)
    print(sources.banner(book))
    result = {}
    for line in book.lines():
        w = line[0]
        if w.page in ("f57v", "f66r"):
            continue
        fold = 0 if w.page == "fRos" else int(re.match(r"f(\d+)", w.page).group(1)) % 5
        result[w.locus] = [
            dict(
                locus=w.locus,
                position=i + 1,
                page=w.page,
                fold=fold,
                clean=not x.uncertain and "?" not in x.written,
                space=x.before == " ",
                word=x.written,
            )
            for i, x in enumerate(line)
        ]
    return result


def runs(data: dict, reader: Reader, other: dict | None = None) -> list:
    result = []
    for locus, line in data.items():
        run = []
        second = other.get(locus, []) if other is not None else []
        for i, row in enumerate(line):
            ok = row["clean"] and bool(reader.states(row["word"]))
            space = row["space"]
            if other is not None:
                ok = ok and i < len(second) and second[i]["word"] == row["word"] and second[i]["clean"]
                space = space and i < len(second) and second[i]["space"]
            if not (ok and space):
                if len(run) > 1:
                    result.append(run)
                run = []
            if ok:
                run.append(row)
        if len(run) > 1:
            result.append(run)
    return result


def read(root: Path, file: str) -> list:
    with (root / file).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))
