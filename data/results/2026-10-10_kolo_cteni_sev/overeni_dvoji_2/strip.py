"""
The strip table of the reading 'dvoji', written from its words (table and steps of the proposal), not from its code.

Table     place          the letter before the first word of a paragraph (p t k f) is struck
          rule           the start qo o q d y s is struck when something is left (word_parts.split)
          dress strict   a run of e = one e; edy = ey; t = k, cth = ckh; f = p, cfh = cph
          dress loose    sh = ch; aiin = ain = aiiin = air = aiir = ar = one sign N; every dy = y
Levels    raw     the word after the place rule, nothing else
          S       place + start
          strict  place + start + strict dress
          loose   strict + loose dress
Scope     Where the table does not say how far an entry reaches, SCOPE decides: 'end' applies edy = ey and
          dy = y to the end of the word only (what the reader's code does), 'any' applies them wherever the
          glyphs stand (what the words 'edy = ey' and 'every dy = y' say).
Place     PLACE decides what step 1 strikes: 'stated' only the paragraph letters p t k f (column letter of the
          corpus beginning with 'P:'), 'computed' the column stem of the corpus, which the reader's code reads
          and which also strikes the letters y d t s p before the first word of a LINE.
Book      corpus/tokens.tsv, every locus; a word marked as noise breaks a run. Rings 1, 3 and 4 of f57v as the
          project reads them (the task), marks in square brackets: a mark is no word and breaks a run.
"""

from __future__ import annotations

import corpus
import word_parts
from lines import GLYPHS
from dataclasses import dataclass

RINGS = {
    "R1": "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin",
    "R3": "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]",
    "R4": "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]",
}
RING_LOCI = {"2", "4", "5"}
LEVELS = ("raw", "S", "strict", "loose")
PARAGRAPH_LETTERS = "ptkf"

Glyphs = tuple[str, ...]


@dataclass(frozen=True)
class Word:
    text: str
    written: str
    mark: bool = False


@dataclass
class Line:
    page: str
    locus: str
    kind: str
    hand: str
    opens: bool
    words: list[Word | None]

    @property
    def where(self) -> str:
        return f"{self.page}.{self.locus}"

    def texts(self) -> list[str | None]:
        return [None if word is None or word.mark else word.text for word in self.words]


def glyphs(word: str) -> Glyphs:
    return (word,) if any(char.isdigit() for char in word) else tuple(GLYPHS.findall(word))


def start_off(signs: Glyphs) -> Glyphs:
    _, core, ending = word_parts.split(signs)
    return core + ending


def one_e(signs: Glyphs) -> Glyphs:
    return tuple(sign for at, sign in enumerate(signs) if not (sign == "e" and at and signs[at - 1] == "e"))


def edy_as_ey(signs: Glyphs, scope: str) -> Glyphs:
    if scope == "end":
        return signs[:-2] + ("y",) if signs[-3:] == ("e", "d", "y") else signs
    out = []
    for at, sign in enumerate(signs):
        if sign == "d" and at and signs[at - 1] == "e" and signs[at + 1 : at + 2] == ("y",):
            continue
        out.append(sign)
    return tuple(out)


def dy_as_y(signs: Glyphs, scope: str) -> Glyphs:
    if scope == "end":
        return signs[:-2] + ("y",) if len(signs) >= 3 and signs[-2:] == ("d", "y") else signs
    out = []
    for at, sign in enumerate(signs):
        if sign == "d" and at and signs[at + 1 : at + 2] == ("y",):
            continue
        out.append(sign)
    return tuple(out)


def renamed(signs: Glyphs, names: dict[str, str]) -> Glyphs:
    return tuple(names.get(sign, sign) for sign in signs)


def one_sign_n(signs: Glyphs) -> Glyphs:
    """
    aiin, ain, aiiin, air, aiir and ar as the one sign N.
    """
    out, at = [], 0
    while at < len(signs):
        if signs[at] == "a" and at + 2 < len(signs) and set(signs[at + 1]) == {"i"} and signs[at + 2] in ("n", "r"):
            out.append("N")
            at += 3
        elif signs[at] == "a" and signs[at + 1 : at + 2] == ("r",):
            out.append("N")
            at += 2
        else:
            out.append(signs[at])
            at += 1
    return tuple(out)


def rest(word: str, level: str, scope: str = "end") -> str:
    """
    Steps 2 to 4 of the proposal on one word (step 1, the place, is done when the book is read).
    """
    signs = glyphs(word)
    if level == "raw":
        return "".join(signs)

    signs = start_off(signs)
    if level == "S":
        return "".join(signs)

    signs = one_e(signs)
    signs = edy_as_ey(signs, scope)
    if level == "loose":
        signs = dy_as_y(signs, scope)
    signs = renamed(signs, {"t": "k", "cth": "ckh", "f": "p", "cfh": "cph"})
    if level == "loose":
        signs = renamed(signs, {"sh": "ch"})
        signs = one_sign_n(signs)
    return "".join(signs)


def ring_line(name: str) -> Line:
    words = [Word(item.strip("[]"), item.strip("[]"), item.startswith("[")) for item in RINGS[name].split()]
    return Line("f57v", name, "C", "1", False, words)


def book(form: str = "clean", place: str = "computed") -> list[Line]:
    """
    Every locus of the book as a line. form 'clean' reads the word of every row, 'bucket' the units of the
    bucket form. A row marked as noise leaves None (a break).
    """
    lines: dict[tuple[str, str], Line] = {}
    for token in corpus.tokens():
        if token.page == "f57v" and token.locus in RING_LOCI:
            continue

        line = lines.setdefault((token.page, token.locus), Line(token.page, token.locus, token.kind, token.hand, bool(token.opens), []))
        if token.noise != "-":
            line.words.append(None)
            continue

        if form == "bucket":
            line.words.extend(Word(text, token.written) for text in token.bucket_stem.split())
            continue

        struck = place == "computed" or (token.letter.startswith("P:") and token.letter[2:] in PARAGRAPH_LETTERS)
        line.words.append(Word(token.stem if struck else token.written, token.written))
    out = [line for line in lines.values() if any(word is not None for word in line.words)]
    return out + [ring_line(name) for name in RINGS]


def keyed(lines: list[Line], level: str, scope: str = "end") -> list[list[str | None]]:
    cache: dict[str, str] = {}
    out = []
    for line in lines:
        row = []
        for text in line.texts():
            if text is None:
                row.append(None)
                continue

            if text not in cache:
                cache[text] = rest(text, level, scope)
            row.append(cache[text])
        out.append(row)
    return out


def windows(rows: list[list[str | None]], length: int = 3) -> dict[tuple[str, ...], list[tuple[int, int]]]:
    """
    Every run of `length` neighbouring keys inside a line with no break in it, and its places (line, place).
    """
    places: dict[tuple[str, ...], list[tuple[int, int]]] = {}
    for number, row in enumerate(rows):
        for at in range(len(row) - length + 1):
            run = tuple(row[at : at + length])
            if None not in run:
                places.setdefault(run, []).append((number, at))
    return places


def held(places: dict[tuple[str, ...], list[tuple[int, int]]]) -> dict[tuple[str, ...], list[tuple[int, int]]]:
    """
    The runs that stand in at least two different lines.
    """
    return {run: found for run, found in places.items() if len({number for number, _ in found}) > 1}
