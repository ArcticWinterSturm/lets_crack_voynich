"""
What the opponent's scripts of this folder share: the wheel of f57v as we read it, the book without f57v in the
five forms of the corpus, and the rules that cut a word, learned on the manuscript without f57v.

Wheel    Items of the four rings as f57v_reading.joined(f57v_turntable.ring_items()) gives them. A word is an
         item of two glyphs and more that is not one of the four marks of two glyphs (f57v_reading.RED); the
         words of the wheel are those of rings 1, 3 and 4, of the eight inscriptions of the centre and the
         word outside the circle (f57v_words.words_of_wheel), 65 written, 60 different.
Book     Every row of corpus.tokens() but those of f57v, in five forms: as written (layers (), the words with
         an unreadable glyph left out), cut carefully, cut loosely, cut into standing words, cut into buckets.
         A unit is one word after the cut. Kinds: P text of paragraphs, L label, K text in a circle or along a
         ray (C and R).
Rules    The careful cut is learned on every locus of the transliteration but those of f57v (unglued.Cutter);
         the pattern cut, the words standing alone and the pieces of the bucket layer on the text of paragraphs
         (f57v has none), the way corpus.build() builds them. A word of the wheel is cut as a piece of writing
         of its own: nothing is glued to it from its neighbours on the ring.
Merged   Nothing is merged: units are compared as transcribed, by glyphs (cth ckh cph cfh, ch, sh, a run of
         i, else one sign).
"""

from __future__ import annotations

import re
import corpus
import unglued
import functools
import f57v_words
import f57v_reading
import f57v_turntable
from collections import Counter
from dataclasses import dataclass

WHEEL = "f57v"
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
ROW = "prstenec2"
TEXT_RINGS = ("prstenec1", "prstenec3")
QUARTER = 17
NUMBERED = re.compile(r"@(\d+);")
FORMS = {
    "written": (),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
    "standing": ("noise", "letters", "standing"),
    "bucket": ("noise", "letters", "bucket"),
}
KINDS = {"P": "P", "L": "L", "C": "K", "R": "K"}

Item = tuple[str, float, float]
Glyphs = tuple[str, ...]


def rings() -> dict[str, list[Item]]:
    return f57v_reading.joined(f57v_turntable.ring_items())


def kind_of(name: str, text: str) -> str:
    if NUMBERED.match(text):
        return "numbered sign"

    if (name, text) in f57v_reading.RED:
        return "mark of two"

    return "single sign" if len(glyphs_of(text)) == 1 else "word"


def glyphs_of(text: str) -> Glyphs:
    """
    The glyphs of an item; a sign the transliteration keeps under a number is one glyph named by the number.
    """
    out: list[str] = []
    at = 0
    for found in NUMBERED.finditer(text):
        out += corpus.glyphs_of(text[at : found.start()], False)
        out.append(found.group(1))
        at = found.end()

    return tuple(out) + corpus.glyphs_of(text[at:], False)


def shown(text: str) -> str:
    return NUMBERED.sub(lambda found: found.group(1), text)


def wheel_word_tokens() -> list[str]:
    """
    Every written word of the wheel, in the order of f57v_words.words_of_wheel, a repeated word as many times
    as it stands.
    """
    return [word for word, places in f57v_words.words_of_wheel().items() for _ in places]


def mark_groups(name: str, items: list[Item]) -> list[tuple[str, list[str], str]]:
    """
    Every run of marks of a ring with the word before it and the word after it ('' at an end of the ring).
    """
    groups = []
    texts = [text for text, _, _ in items]
    place = 0

    while place < len(texts):
        if kind_of(name, texts[place]) == "word":
            place += 1
            continue

        last = place
        while last + 1 < len(texts) and kind_of(name, texts[last + 1]) != "word":
            last += 1

        groups.append((texts[place - 1] if place else "", texts[place : last + 1], texts[last + 1] if last + 1 < len(texts) else ""))
        place = last + 1

    return groups


@functools.lru_cache
def rules() -> Rules:
    rows = [token for token in corpus.tokens() if token.page != WHEEL]
    text = [row for row in rows if row.kind == "P" and row.noise == "-"]
    pattern = corpus.PatternCut(Counter(corpus.glyphs_of(part, True) for row in text for part in row.loose_stem.split()))
    alone = corpus.standing_alone([corpus.glyphs_of(row.stem, True) for row in text])
    pieces = corpus.pieces_of(corpus.glued_ahead(corpus.stems_of(corpus.writing(text))))
    source = [locus for locus in unglued.read_source() if not (isinstance(locus, unglued.Locus) and locus.tag.startswith(f"<{WHEEL}."))]

    return Rules(unglued.Cutter(unglued.standing_lines(source)), pattern, alone, pieces)


def cut_in(form: str, word: str) -> list[str]:
    """
    A word that stands by itself cut the way the form cuts the book.
    """
    found = rules()
    if form == "written":
        return [word]

    if form in ("careful", "loose"):
        return ["".join(part) for part in unglued.cut_by(found.cutter, form, unglued.glyphs(word))]

    _, stood = corpus.cuts_to_the_end(found.pattern, found.alone, word, "-")
    if form == "standing":
        return stood.split()

    return [unit for units in corpus.into_buckets([stood.split()], found.pieces) for unit in units]


@functools.lru_cache
def book_units(form: str) -> tuple[Unit, ...]:
    """
    The units of the book without f57v in a form, in the order of the book.
    """
    found = rules()
    out = []
    for token in corpus.tokens():
        if token.page == WHEEL or token.noise == "unreadable":
            continue

        if form == "careful":
            texts = ["".join(part) for part in unglued.cut_by(found.cutter, form, unglued.glyphs(token.stem))] if token.noise == "-" else []
        else:
            texts = ["".join(word) for word in corpus.words_of(token, FORMS[form])]

        out += [Unit(text, KINDS.get(token.kind, token.kind), token.hand, token.page) for text in texts]

    return tuple(out)


@dataclass(frozen=True)
class Unit:
    text: str
    kind: str
    hand: str
    page: str


@dataclass(frozen=True)
class Rules:
    cutter: unglued.Cutter
    pattern: corpus.PatternCut
    alone: frozenset[Glyphs]
    pieces: frozenset[Glyphs]
