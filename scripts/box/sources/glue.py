"""
The manuscript with its glued words cut apart (RemoteFox, 4 Oct 2026): the cutter learned from the words that stand
alone (Cutter, manuscript_cutter, cut_by, fits) and the rate at which words are glued (glue, glue_rates). Taken
verbatim from unglued.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import re
import random
import functools
from lines import GLYPHS
from pathlib import Path
from q_marker import LOCUS
from box.sources.slot_cut import cut
from typing import Iterator
from q_marker import PAGE_VAR
from collections import Counter
from q_marker import INLINE_TAG
from q_marker import RARE_GLYPH
from q_marker import ALTERNATIVE
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from q_marker import INLINE_COMMENT

SOURCE = Path("ZL3b-n.txt")
PIECE_SHARE = 0.001
REST_FLOOR = 2
APART = 0.05
RATE_FLOOR = 20
Word = tuple[str, ...]
Line = list[Word]
Piece = tuple[str, Word]


def glue_rates(lines: list[Line], rule) -> dict[tuple[str, Word], float]:
    """
    How often a piece is written together with its neighbour: cuts of the rule with that piece in front (or as a
    tail) against the places where it stands apart before (or after) a word of the line.
    """
    together, alone = Counter(), Counter()
    for line in lines:
        for word in line:
            parts = rule(word)
            if len(parts) != 2:
                continue

            side = "front" if len(parts[0]) <= len(parts[1]) else "tail"
            together[side, parts[0] if side == "front" else parts[1]] += 1
        for a, b in zip(line, line[1:]):
            alone["front", a] += 1
            alone["tail", b] += 1
    return {key: n / (n + alone[key]) for key, n in together.items() if n + alone[key] >= RATE_FLOOR and alone[key]}


def glue(lines: list[Line], rates: dict[tuple[str, Word], float], rng: random.Random) -> tuple[list[Line], list[list[tuple[Word, ...]]]]:
    """
    The lines with pieces glued to their neighbours, and for every written word the true words it is made of.
    """
    glued, truth = [], []
    for line in lines:
        out: list[tuple[Word, ...]] = []
        joined = False
        for word in line:
            before = out[-1][-1] if out else None
            rate = 0.0
            if before is not None and not joined:
                short_front = len(before) <= len(word)
                rate = rates.get(("front", before), 0.0) if short_front else rates.get(("tail", word), 0.0)
            if rate and rng.random() < rate:
                out[-1] = out[-1] + (word,)
                joined = True
            else:
                out.append((word,))
                joined = False
        truth.append(out)
        glued.append([sum(parts, ()) for parts in out])
    return glued, truth


def fits(word: Word) -> bool:
    return bool(word) and cut(word) is not None


def glyphs(word: str) -> Word:
    return tuple(GLYPHS.findall(word))


def longest(parts: list[Word]) -> Word:
    return max(parts, key=len)


def read_source(path: Path = SOURCE) -> list:
    """
    The transliteration line by line: a Locus for every locus, the raw line for everything else.
    """
    out, hand = [], None
    for raw in path.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H")

        locus = LOCUS.match(raw)
        if not locus:
            out.append(raw)
            continue

        text = locus.group(6)
        words, spaces = separated(text)
        marks = "".join(INLINE_COMMENT.findall(text)) + ("<%>" if "<%>" in text else "")
        out.append(Locus(raw[: locus.start(6)], marks, "<$>" if "<$>" in text else "", words, spaces, locus.group(4), hand))
    return out


def separated(text: str) -> tuple[list[str], list[str]]:
    """
    The words of a locus as q_marker.tokenize gives them, and the space after each word but the last.
    """
    text = INLINE_COMMENT.sub("", text)
    text = text.replace("<->", ".").replace("<~>", ".")
    text = INLINE_TAG.sub("", text)
    text = ALTERNATIVE.sub(r"\1", text)
    text = RARE_GLYPH.sub("?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    parts = re.split(r"([.,])", text)
    words, spaces = [], []
    for word, space in zip(parts[0::2], parts[1::2] + ["."]):
        if not word:
            continue

        words.append(word)
        spaces.append(space)
    return words, spaces[:-1]


def standing_lines(source: list) -> list[Line]:
    return [[glyphs(w) for w in locus.words if "?" not in w] for locus in source if isinstance(locus, Locus)]


@functools.lru_cache
def manuscript_cutter() -> Cutter:
    return Cutter(standing_lines(read_source()))


def cut_by(cutter: Cutter, form: str, word: Word) -> list[Word]:
    if form == "loose":
        return cutter.loose(word)

    parts = cutter.careful(word)
    return [longest(parts)] if form == "rest" else parts


class Cutter:
    """
    The words that stand on their own in one text, the pieces it glues, and the two rules that cut a glued word.
    """

    def __init__(self, lines: list[Line], piece_share: float = PIECE_SHARE, rest_floor: int = REST_FLOOR, apart_share: float = APART, pieces: frozenset[Piece] | None = None) -> None:
        self.counts = Counter(w for line in lines for w in line)
        self.piece_floor = max(2, round(piece_share * sum(self.counts.values())))
        self.rest_floor = rest_floor
        self.cache: dict[Word, list[Word]] = {}
        self.met = self.meetings(lines)
        self.pieces = pieces if pieces is not None else frozenset(key for key, (glued, alone) in self.met.items() if alone / (alone + glued) >= apart_share)

    def meetings(self, lines: list[Line]) -> dict[Piece, tuple[int, int]]:
        """
        For every word common enough to be a piece, on each side: how many written words it could be cut off
        (the rest attested), and how often the same piece and rest stand apart as neighbours.
        """
        neighbours = Counter(pair for line in lines for pair in zip(line, line[1:]))
        glued, alone = Counter(), Counter()
        for word, n in self.counts.items():
            if fits(word):
                continue

            for side, piece, rest, a, b in self.cuts(word):
                if self.counts[piece] >= self.piece_floor and self.counts[rest] >= self.rest_floor:
                    glued[side, piece] += n
                    alone[side, piece] += neighbours[a, b]
        return {key: (n, alone[key]) for key, n in glued.items()}

    def cuts(self, word: Word) -> Iterator[tuple[str, Word, Word, Word, Word]]:
        """
        Every cut in two as (side of the shorter part, shorter part, longer part, first part, second part);
        parts of the same length give both sides.
        """
        for k in range(1, len(word)):
            a, b = word[:k], word[k:]
            if len(a) <= len(b):
                yield "front", a, b, a, b
            if len(b) <= len(a):
                yield "tail", b, a, a, b

    def careful(self, word: Word) -> list[Word]:
        if word not in self.cache:
            self.cache[word] = [word] if fits(word) else self.in_two(word) or self.in_three(word) or [word]
        return self.cache[word]

    def in_two(self, word: Word) -> list[Word] | None:
        found = [(self.counts[a] * self.counts[b], [a, b]) for side, piece, rest, a, b in self.cuts(word) if (side, piece) in self.pieces and self.counts[rest] >= self.rest_floor]
        return max(found)[1] if found else None

    def in_three(self, word: Word) -> list[Word] | None:
        found = []
        for side, piece, rest, _, _ in self.cuts(word):
            if (side, piece) not in self.pieces or fits(rest):
                continue

            inner = self.in_two(rest)
            if inner:
                parts = [piece] + inner if side == "front" else inner + [piece]
                found.append((min(self.counts[p] for p in parts), parts))
        return max(found)[1] if found else None

    def loose(self, word: Word) -> list[Word]:
        if fits(word):
            return [word]

        found = [k for k in range(1, len(word)) if fits(word[:k]) and fits(word[k:])]
        if not found:
            return [word]

        k = min(found, key=lambda k: min(k, len(word) - k))
        return [word[:k], word[k:]]


@dataclass
class Locus:
    tag: str
    marks: str
    close: str
    words: list[str]
    spaces: list[str]
    kind: str
    hand: str | None
