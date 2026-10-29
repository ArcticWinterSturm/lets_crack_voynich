"""
Shared pieces of the check of the reading 'veta' (a table of dress D1 to D4 built on the first three words of
ring 3 of f57v against the first three words of f66r.50).

Text: corpus/tokens.tsv, column 'written' (raw EVA as the project reads the transcription, nothing merged).
Glyphs: lines.GLYPHS of the project (benches with a tall sign, ch, sh, a run of i, else one character).
"""

from __future__ import annotations

import re
import csv
from collections import defaultdict
from dataclasses import dataclass

from lines import GLYPHS

RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]".split()
RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin".split()
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]".split()
TALL = "ptkf"


@dataclass(frozen=True)
class TextLine:
    page: str
    locus: str
    kind: str
    hand: str
    language: str
    opens: bool
    words: tuple[str, ...]

    @property
    def key(self) -> str:
        return f"{self.page}.{self.locus}"


def words_of(ring: list[str]) -> list[str]:
    return [item for item in ring if not item.startswith("[")]


def book() -> dict[str, TextLine]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    words = defaultdict(list)
    first = {}
    for row in rows:
        key = (row["page"], row["locus"])
        words[key].append(row["written"])
        first.setdefault(key, row)
    lines = {}
    for key, row in first.items():
        line = TextLine(row["page"], row["locus"], row["kind"], row["hand"], row["language"], row["opens"] == "1", tuple(words[key]))
        lines[line.key] = line
    return lines


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def distance(first: tuple[str, ...], second: tuple[str, ...]) -> int:
    row = list(range(len(second) + 1))
    for at, x in enumerate(first, 1):
        above, row = row, [at] + [0] * len(second)
        for to, y in enumerate(second, 1):
            row[to] = min(above[to] + 1, row[to - 1] + 1, above[to - 1] + (x != y))
    return row[-1]


def common(first: tuple[str, ...], second: tuple[str, ...]) -> int:
    row = [0] * (len(second) + 1)
    for x in first:
        above, row = row, [0] * (len(second) + 1)
        for to, y in enumerate(second, 1):
            row[to] = above[to - 1] + 1 if x == y else max(above[to], row[to - 1])
    return row[-1]


RELATED = frozenset(frozenset(pair) for pair in (("sh", "ch"), ("k", "t"), ("p", "f"), ("n", "r"), ("ii", "i"), ("ckh", "cth"), ("cph", "cfh")))


def edits(first: tuple[str, ...], second: tuple[str, ...]) -> list[str]:
    """
    A smallest set of single-glyph changes that turns first into second, as readable strings. Of the smallest
    sets the one with most swaps of kindred signs (sh/ch, k/t, p/f, n/r, ii/i) and then fewest other swaps.
    """
    size = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    for at in range(len(first) + 1):
        size[at][0] = at
    for to in range(len(second) + 1):
        size[0][to] = to
    for at in range(1, len(first) + 1):
        for to in range(1, len(second) + 1):
            size[at][to] = min(size[at - 1][to] + 1, size[at][to - 1] + 1, size[at - 1][to - 1] + (first[at - 1] != second[to - 1]))
    best: dict[tuple[int, int], tuple[tuple[int, int], tuple[str, ...]]] = {(0, 0): ((0, 0), ())}
    for at in range(len(first) + 1):
        for to in range(len(second) + 1):
            if not at and not to:
                continue
            options = []
            if at and to and size[at][to] == size[at - 1][to - 1] + (first[at - 1] != second[to - 1]):
                (kindred, others), script = best[(at - 1, to - 1)]
                if first[at - 1] == second[to - 1]:
                    options.append(((kindred, others), script))
                else:
                    akin = frozenset((first[at - 1], second[to - 1])) in RELATED
                    options.append(((kindred + akin, others - (not akin)), script + (f"{first[at - 1]}>{second[to - 1]}",)))
            if to and size[at][to] == size[at][to - 1] + 1:
                score, script = best[(at, to - 1)]
                options.append((score, script + (f"+{second[to - 1]}",)))
            if at and size[at][to] == size[at - 1][to] + 1:
                score, script = best[(at - 1, to)]
                options.append((score, script + (f"-{first[at - 1]}",)))
            best[(at, to)] = max(options, key=lambda option: option[0])
    return list(best[(len(first), len(second))][1])


def d1(word: str) -> str:
    return "p" + word


def d2_literal(word: str) -> str:
    return word.replace("te", "tee")


def d2_narrow(word: str) -> str:
    return re.sub(r"te(?!e)", "tee", word)


def d3_literal(word: str) -> str:
    at = word.rfind("y")
    return word if at < 0 else word[:at] + "d" + word[at:]


def d3_narrow(word: str) -> str:
    return re.sub(r"ey$", "edy", word)


def d4(word: str) -> str:
    return word.replace("f", "p")


TABLES = {
    "as worded": (d2_literal, d3_literal, d4),
    "narrowest that still gives the built-on part": (d2_narrow, d3_narrow, d4),
}


def dressed(words: list[str], opens: bool, rules: tuple) -> list[str]:
    """
    The steps of the proposal: D1 on the first word if the line opens a paragraph, then D2, D3, D4 on every word.
    """
    out = []
    for at, word in enumerate(words):
        for rule in rules:
            word = rule(word)
        if at == 0 and opens:
            word = d1(word)
        out.append(word)
    return out


def strict(word: str) -> str:
    """
    The free forms the proposal names and f86v5.7 needs: q before o, the number of e, d before the last y after
    e, k as t, p as f. (The tall sign before the first word is taken off by untall().)
    """
    word = re.sub(r"^qo", "o", word)
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"edy$", "ey", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph")
    return word.replace("t", "k").replace("f", "p")


def loose(word: str) -> str:
    """
    strict() plus what f95v1.8 needs: aiin, ain, air, aiir, ar as one sign and every tall sign as one.
    """
    word = strict(word)
    word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    return word.replace("ckh", "cKh").replace("cph", "cKh").replace("k", "K").replace("p", "K")


def untall(word: str) -> str | None:
    """
    The word without a tall sign written before it, when it has one and something is left.
    """
    return word[1:] if len(word) > 1 and word[0] in TALL and not word.startswith(("cth", "ckh", "cph", "cfh")) else None
