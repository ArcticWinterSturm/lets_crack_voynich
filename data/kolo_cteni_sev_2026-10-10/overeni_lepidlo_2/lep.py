"""
Shared pieces of the check of the proposal 'A rest is a pair of places' (lens 'lepidlo'), written anew from
the text of the proposal and not from the reader's code.

Steps of the proposal
    1. undo the glue: the start of the word (word_parts: qo, o, q, d, y, s when something follows) is taken off
    2. read the rest from the left: head (bench, tall sign, bench), run of e (up to three), tail (a or o,
       strokes, d, closing sign, y); when signs are left a new unit begins
    3. write each unit as place of the head . length of the run . place of the tail
Table of the proposal (free forms merged: t as k, f as p, sh as ch, cth as ckh, cfh as cph, strokes as one)
    heads 0 ch k kch pch; tails air 0 y d ar al dy ain s od l ol os

The parser works on glyphs (the cut of lines.GLYPHS), not on the string, so a closing s is never cut out of
sh. A glyph that goes into no place of the pattern is a unit of its own with the head '?'.
"""

from __future__ import annotations

import re
import math
import corpus
import metrics
import word_parts
import label_pages
from collections import Counter

GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|.")
BENCH = ("ch", "sh")
TALL = ("ckh", "cth", "cph", "cfh", "k", "t", "p", "f")
CLOSING = ("n", "r", "l", "m", "s")
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
MAX_RUN = 3
HEADS = ("", "ch", "k", "kch", "pch")
TAILS = ("air", "", "y", "d", "ar", "al", "dy", "ain", "s", "od", "l", "ol", "os")
RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin"
RING3_FIRST_HALF = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety"
RING3_SECOND_HALF = "[x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"
OUTSIDE = "dairal"
BUILT = ("f66r.51", "ring 3, first half")
UNSEEN = ("f66r.50", "ring 3, second half", "ring 1", "f86v5.7")

Word = tuple[str, ...]
Unit = tuple[str, int, str]


def glyphs(written: str) -> Word:
    return tuple(GLYPHS.findall(written))


def merged(word: Word) -> Word:
    return tuple("i" if glyph[0] == "i" else MERGE.get(glyph, glyph) for glyph in word)


def rest_of(word: Word) -> Word:
    """
    The word with its start taken off, the way word_parts cuts it.
    """
    _, core, ending = word_parts.split(word)
    return core + ending


def units(rest: Word) -> list[Unit]:
    """
    The rest read from the left as units of head, run of e and tail; every place takes what it can.
    """
    found, place = [], 0
    while place < len(rest):
        head, place = taken(rest, place, (BENCH, TALL, BENCH))
        run = 0
        while run < MAX_RUN and place < len(rest) and rest[place] == "e":
            run, place = run + 1, place + 1
        tail, place = taken(rest, place, (("a", "o"), ("i",), ("d",), CLOSING, ("y",)))
        if not head and not run and not tail:
            found.append(("?", 0, rest[place]))
            place += 1
            continue

        found.append((head, run, tail))
    return found or [("", 0, "")]


def taken(rest: Word, place: int, slots: tuple[tuple[str, ...], ...]) -> tuple[str, int]:
    out = ""
    for slot in slots:
        if place < len(rest) and (rest[place] in slot or (slot == ("i",) and rest[place][0] == "i")):
            out += rest[place]
            place += 1
    return out, place


def numbered(found: list[Unit], heads: dict[str, int], tails: dict[str, int]) -> str:
    return "+".join(f"{heads.get(head, '?')}.{run}.{tails.get(tail, '?')}" for head, run, tail in found)


def reads_whole(found: list[Unit], heads, tails) -> bool:
    return all(head in heads and tail in tails for head, _, tail in found)


def ring_words(ring: str) -> list[Word]:
    """
    The words of a ring in order; marks (in square brackets) and single signs are not words.
    """
    return [glyphs(item) for item in ring.split() if not item.startswith("[") and len(glyphs(item)) > 1]


def parts(paragraph_letter_off: bool = True) -> dict[str, list[Word]]:
    """
    The words of the built part, of the unseen parts the proposal names, read from the transcription and
    from the rings as the project reads them. The first word of a paragraph loses its paragraph letter, as
    the proposal does it.
    """
    pages = label_pages.read()
    lines = {line.locus: line.words for name in ("f66r", "f86v5") for line in pages[name].lines}
    out = {"f66r.51": lines["f66r.51"], "ring 3, first half": ring_words(RING3_FIRST_HALF), "ring 3, second half": ring_words(RING3_SECOND_HALF), "ring 1": ring_words(RING1)}
    for locus in ("f66r.50", "f86v5.7"):
        words = list(lines[locus])
        if paragraph_letter_off:
            words[0] = words[0][1:]
        out[locus] = words
    return {name: out[name] for name in BUILT + UNSEEN}


def book_words(hands: str, stack: str = "clean") -> list[tuple[str, Word]]:
    """
    The words of the paragraph text of the hands in one form of the corpus, each with its page; unmerged.
    """
    out = []
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for line in paragraph:
            for token in line:
                out.extend((token.page, word) for word in corpus.words_of(token, metrics.STACKS[stack]))
    return out


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(times / total * math.log2(times / total) for times in seen.values())


def above(seen: Counter, share: float) -> int:
    total = sum(seen.values())
    return sum(times / total >= share for times in seen.values())


def cover(seen: Counter, top: int) -> float:
    return sum(times for _, times in seen.most_common(top)) / sum(seen.values())
