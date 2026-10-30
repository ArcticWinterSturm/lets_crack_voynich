"""
The words of the manuscript parsed for their e (e_state_mark): a word as its skeleton and the number of e at every
place (parse, Parsed, Word, words_of, cap), its tokens (token, tokens_all) and the transcription with r and s merged
(rs_merged). Taken verbatim from e_state_mark.py in phase 1b of the refactor.
"""

from __future__ import annotations

from dataclasses import dataclass

from box.language.e_state import Token

HIGH = frozenset("ktpf")
CAP = 4


@dataclass(frozen=True)
class Parsed:
    skeleton: str
    high: bool
    e_high: int
    e_start: int
    e_inner: int
    e_sh: int

    @property
    def total(self) -> int:
        return self.e_high + self.e_start + self.e_inner + self.e_sh

    @property
    def frame(self) -> int:
        return self.e_start + self.e_inner


def parse(written: str) -> Parsed:
    """The word as skeleton letters and e units, the e of every run assigned to the high sign, the start or the inner."""
    units: list[str] = []
    e_sh, i = 0, 0
    while i < len(written):
        if written[i] == "c" and written[i + 1 : i + 2] in HIGH and written[i + 2 : i + 3] == "h":
            units += ["E", written[i + 1], "E"]
            i += 3
        elif written[i : i + 2] == "ch":
            units += ["E", "E"]
            i += 2
        elif written[i : i + 2] == "sh":
            units.append("S")
            e_sh += 2
            i += 2
        elif written[i] in "ech":
            units.append("E")
            i += 1
        else:
            units.append(written[i])
            i += 1

    e_high = e_start = e_inner = 0
    i = 0
    while i < len(units):
        if units[i] != "E":
            i += 1
            continue
        j = i
        while j < len(units) and units[j] == "E":
            j += 1
        before = units[i - 1] if i > 0 else ""
        after = units[j] if j < len(units) else ""
        n = j - i
        if before in HIGH or after in HIGH:
            e_high += n
        elif i == 0:
            e_start += n
        else:
            e_inner += n
        i = j
    skeleton = "".join(u for u in units if u != "E")
    return Parsed(skeleton, any(u in HIGH for u in units), e_high, e_start, e_inner, e_sh)


@dataclass(frozen=True)
class Word:
    page: str
    first_line: bool
    line: tuple
    pos: int
    inner: bool
    parsed: Parsed


def words_of(text) -> list[Word]:
    out = []
    for page in text:
        for p, paragraph in enumerate(page.paragraphs):
            for k, line in enumerate(paragraph):
                for n, w in enumerate(line):
                    if "?" in w.written:
                        continue
                    out.append(Word(page.name, k == 0, (page.name, p, k), n, 0 < n < len(line) - 1, parse(w.written)))
    return out


def cap(n: int) -> int:
    return min(n, CAP)


def token(w: Word, key: object, value: int) -> Token:
    return Token(w.page, key, cap(value), w.first_line, w.line, w.pos, w.inner)


def tokens_all(words: list[Word], skeleton=lambda p: p.skeleton) -> list[Token]:
    return [token(w, skeleton(w.parsed), w.parsed.total) for w in words]


def rs_merged(p: Parsed) -> str:
    return p.skeleton.replace("r", "s")
