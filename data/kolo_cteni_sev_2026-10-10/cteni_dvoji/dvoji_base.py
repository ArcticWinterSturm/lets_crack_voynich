"""
Shared pieces of the reading 'dvoji': the same run of words written twice, and what differs between the writings.

Text      corpus/tokens.tsv of the project, every locus (paragraph text, labels, circles, rays). Two forms:
          'clean'  as written, noise dropped, the extra letter before the first word of a line or paragraph taken
                   off (column stem) and kept beside the word (column letter);
          'bucket' the form the seam table was counted on (column bucket_stem).
          A word dropped as noise breaks a run. The rings 1, 3 and 4 of the wheel f57v are not read from the
          transcription but as the project reads them; a group of marks breaks a run, and the last mark is kept
          as 'what stands before' the word after it.
Cut       By the premise a word is start + rest (word_parts: start qo o q d y s or nothing).
Classes   Each sets one kind of difference between two writings aside; they are applied to the rest:
          E   a run of e counts as one e
          D   the d between e and the last y is dropped (edy > ey)
          K   t as k, cth as ckh
          P   f as p, cfh as cph
          B   sh as ch
          A   aiin ain aiiin air aiir ar as one sign N (RemoteFox: one sign written with several strokes)
          Y   every d straight before the last y is dropped (dy > y), when something stands before it
          G   every tall sign as one (k t p f > K, ckh cth cph cfh > cKh)
Levels    raw     the word as written (start kept, nothing merged)
          S       the rest (start off, nothing merged): the premise alone
          strict  S E D K P: the classes named in the task
          loose   strict + B A Y
          dress   E D K P with the start KEPT: the free forms without the premise (to see what S adds)
"""

from __future__ import annotations

import corpus
import word_parts
import label_pages
from lines import GLYPHS
from dataclasses import dataclass

RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin"
RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"
WHEEL = {"R1": RING1, "R3": RING3, "R4": RING4}
WHEEL_LOCI = {"2", "4", "5"}
TALL = {"k": "K", "t": "K", "p": "K", "f": "K", "ckh": "cKh", "cth": "cKh", "cph": "cKh", "cfh": "cKh"}
LEVELS = {
    "raw": ("keep", ""),
    "S": ("off", ""),
    "strict": ("off", "EDKP"),
    "loose": ("off", "EDKPBAY"),
    "dress": ("keep", "EDKP"),
}
BREAK = None

Glyphs = tuple[str, ...]


@dataclass(frozen=True)
class Unit:
    """
    One word of a line in one form of the text, with where it stands.
    """

    text: str
    page: str
    locus: str
    kind: str
    hand: str
    language: str
    quire: str
    sheet: str
    paragraph: int
    line_in_paragraph: int
    place: int
    letter: str
    written: str
    mark: bool = False

    @property
    def where(self) -> str:
        return f"{self.page}.{self.locus}"


Line = list[Unit | None]


def read(form: str) -> list[Line]:
    """
    Every locus of the book as a line of units in the given form ('clean' or 'bucket'); None stands where a word
    was dropped as noise. The rings of f57v come from the project's reading.
    """
    pages = label_pages.read()
    lines: list[Line] = []
    here, paragraph, line_in_paragraph, closing = None, 0, 0, False
    for token in corpus.tokens():
        if token.page == "f57v" and token.locus in WHEEL_LOCI:
            continue

        if (token.page, token.locus) != here:
            starts_new = here is None or token.page != here[0] or closing or token.opens or token.mark in "@*" or token.kind != "P"
            paragraph, line_in_paragraph = (paragraph + 1, 0) if starts_new else (paragraph, line_in_paragraph + 1)
            here, closing = (token.page, token.locus), bool(token.closes)
            lines.append([])

        sheet = pages[token.page].sheet if token.page in pages else "?"
        if token.noise != "-":
            lines[-1].append(BREAK)
            continue

        texts = [token.stem] if form == "clean" else token.bucket_stem.split()
        for text in texts:
            lines[-1].append(Unit(text, token.page, token.locus, token.kind, token.hand, token.language, token.quire, sheet, paragraph, line_in_paragraph, len(lines[-1]), token.letter, token.written))

    sheet = pages["f57v"].sheet
    for ring, written in WHEEL.items():
        paragraph += 1
        line: Line = []
        for item in written.split():
            is_mark = item.startswith("[")
            line.append(Unit(item.strip("[]"), "f57v", ring, "C", "1", "-", "H", sheet, paragraph, 0, len(line), "-", item.strip("[]"), is_mark))
        lines.append(line)
    return [line for line in lines if any(unit is not None for unit in line)]


def glyphs(word: str) -> Glyphs:
    return (word,) if any(char.isdigit() for char in word) else tuple(GLYPHS.findall(word))


def cut(word: str) -> tuple[str, Glyphs]:
    """
    The premise: start and rest of a word.
    """
    start, core, ending = word_parts.split(glyphs(word))
    return "".join(start), core + ending


def key(word: str, level: str) -> str:
    start, classes = LEVELS[level]
    rest = glyphs(word) if start == "keep" else cut(word)[1]
    return "".join(classed(rest, classes))


def classed(rest: Glyphs, classes: str) -> Glyphs:
    if "E" in classes:
        rest = tuple(glyph for at, glyph in enumerate(rest) if not (glyph == "e" and at and rest[at - 1] == "e"))
    if "D" in classes and len(rest) >= 3 and rest[-3:] == ("e", "d", "y"):
        rest = rest[:-2] + ("y",)
    if "Y" in classes and len(rest) >= 3 and rest[-2:] == ("d", "y"):
        rest = rest[:-2] + ("y",)
    if "K" in classes:
        rest = tuple({"t": "k", "cth": "ckh"}.get(glyph, glyph) for glyph in rest)
    if "P" in classes:
        rest = tuple({"f": "p", "cfh": "cph"}.get(glyph, glyph) for glyph in rest)
    if "B" in classes:
        rest = tuple("ch" if glyph == "sh" else glyph for glyph in rest)
    if "A" in classes:
        rest = one_sign(rest)
    if "G" in classes:
        rest = tuple(TALL.get(glyph, glyph) for glyph in rest)
    return rest


def one_sign(rest: Glyphs) -> Glyphs:
    """
    aiin, ain, aiiin, air, aiir and ar written as the one sign N.
    """
    return tuple("N" if isinstance(piece, tuple) else piece for piece in signs_n(rest))


def signs_n(rest: Glyphs) -> list[str | Glyphs]:
    """
    The rest with every aiin, ain, aiiin, air, aiir, ar gathered into one tuple of its glyphs.
    """
    out: list[str | Glyphs] = []
    at = 0
    while at < len(rest):
        if rest[at] == "a" and at + 2 < len(rest) and set(rest[at + 1]) == {"i"} and rest[at + 2] in "nr":
            out.append(rest[at : at + 3])
            at += 3
        elif rest[at] == "a" and at + 1 < len(rest) and rest[at + 1] == "r":
            out.append(rest[at : at + 2])
            at += 2
        else:
            out.append(rest[at])
            at += 1
    return out


def anatomy(word: str) -> dict[str, str]:
    """
    The parts of a written word as values: the start, the runs of e, d before the last y, the tall signs k or t,
    the tall signs p or f, the benches, the forms of the sign N, the ending of word_parts, and the skeleton (the
    rest in the classes of the loose level, which is what is left when all of these are set aside).
    """
    start, rest = cut(word)
    _, _, ending = word_parts.split(glyphs(word))
    runs, run = [], 0
    for glyph in rest + ("",):
        if glyph == "e":
            run += 1
        elif run:
            runs.append(str(run))
            run = 0
    return {
        "start": start or "-",
        "e": ".".join(runs) or "-",
        "d": "dy" if len(rest) >= 3 and rest[-2:] == ("d", "y") else "y" if rest[-1:] == ("y",) else "-",
        "kt": ".".join(glyph for glyph in rest if glyph in ("k", "t", "ckh", "cth")) or "-",
        "pf": ".".join(glyph for glyph in rest if glyph in ("p", "f", "cph", "cfh")) or "-",
        "bench": ".".join(glyph for glyph in rest if glyph in ("ch", "sh")) or "-",
        "n": ".".join("".join(piece) for piece in signs_n(rest) if isinstance(piece, tuple)) or "-",
        "ending": "".join(ending) or "-",
        "skeleton": "".join(classed(rest, LEVELS["loose"][1])),
    }


PARTS = ("start", "e", "d", "kt", "pf", "bench", "n")


def differences(first: str, second: str) -> dict[str, bool]:
    """
    Which parts differ between two written words: one flag for each of PARTS, and 'skeleton' when the two words
    are not the same word in the classes of the loose level.
    """
    one, two = anatomy(first), anatomy(second)
    return {part: one[part] != two[part] for part in PARTS + ("skeleton",)}
