"""
The material the scripts of this folder share: the wheel of f57v as we read it, the book without f57v in the
forms of the corpus, and the rules that cut a word, learned on the manuscript without f57v.

Wheel   The items of rings 1, 3 and 4 in the order of the ring (f57v_reading.joined over
        f57v_turntable.ring_items), each a word or a mark (f57v_ring_order.is_word: a single sign and the
        four items of f57v_reading.RED are marks), with the quarter its middle lies in (a quarter is one
        repetition of the row of seventeen, f57v_quarters). The words of the eight inscriptions of the centre
        and the word outside the circle are words of the wheel too (f57v_words.words_of_wheel).
Book    Every row of the corpus table (corpus.tokens) but those of f57v, in six forms: as written (without
        the unreadable words), clean (without noise and without the letter before a line), cut carefully,
        cut loosely, cut into standing words, cut into buckets. A unit of a form is one word after its cut.
        The kind of a unit is the kind of its locus: P text of paragraphs, L label, K text in a circle or
        along a ray (C and R together).
Rules   corpus.build() learns the careful cut on every locus of the transliteration, f57v among them
        (unglued.manuscript_cutter). Here the same Cutter is built without the loci of f57v, and the careful
        cut of the book is made again with it. The loose cut does not depend on counts. The pattern cut, the
        words standing alone and the pieces of the bucket layer are learned on the text of paragraphs, which
        f57v does not have; they are built here the way corpus.build() builds them, from the stored table.
        A word of the wheel is cut as a piece of writing of its own (nothing glued to it from its neighbours).
Merged  Every count is taken twice: on the units as transcribed, and with the free variants merged the way
        the corpus merges them (t->k, f->p, cth->ckh, cfh->cph, sh->ch, runs of i -> i).
"""

from __future__ import annotations

import corpus
import unglued
import functools
import f57v_drawing
import f57v_reading
import f57v_quarters
import f57v_turntable
import f66r_wheel_match
from collections import Counter
from dataclasses import dataclass
from f57v_ring_order import is_word

WHEEL = "f57v"
RINGS = {"prstenec1": "1", "prstenec3": "3", "prstenec4": "4"}
ROW_RING = "prstenec2"
CENTRE = "centre"
OUTSIDE = "outside"
FORMS = {
    "written": ("unreadable",),
    "clean": ("noise", "letters"),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
    "standing": ("noise", "letters", "standing"),
    "bucket": ("noise", "letters", "bucket"),
}
KINDS = {"P": "P", "L": "L", "C": "K", "R": "K"}
FEW = 5

Glyphs = tuple[str, ...]


def ring_items() -> dict[str, list[OnWheel]]:
    """
    The items of rings 1, 3 and 4 in the order of the ring, words and marks.
    """
    items = f57v_reading.joined(f57v_turntable.ring_items())
    bounds = quarter_bounds(items)
    out = {}
    for name, ring in RINGS.items():
        out[ring] = [OnWheel(text, ring, place, start, end, f57v_quarters.quarter_at(f66r_wheel_match.middle((text, start, end)), bounds) + 1, is_word(name, (text, start, end))) for place, (text, start, end) in enumerate(items[name])]
    return out


def quarter_bounds(items: dict[str, list[tuple[str, float, float]]]) -> list[float]:
    return [(end + ((start - end) % 360) / 2) % 360 for end, start in f57v_quarters.gaps_between_repetitions(items[ROW_RING])]


def row_of_seventeen() -> list[str]:
    """
    The seventeen signs of the row in their order, as we read the first repetition.
    """
    items = f57v_reading.joined(f57v_turntable.ring_items())
    return [f66r_wheel_match.shown(text) for text, _, _ in items[ROW_RING][: f57v_quarters.ROW]]


def words_beyond_rings() -> list[OnWheel]:
    """
    The words of the inscriptions of the centre and the word outside the circle. An inscription written as a
    ray has the quarter it lies in, one written along the circle lies on a bound and has quarter 0.
    """
    items = f57v_reading.joined(f57v_turntable.ring_items())
    bounds = quarter_bounds(items)
    out = []
    for text, start, end, _ in f57v_drawing.ALONG:
        out += [OnWheel(word, CENTRE, len(out), start, end, 0, True) for word in f57v_reading.CENTRE.get(text, text).split()]

    for text, angle, _, _ in f57v_drawing.RAYS:
        out += [OnWheel(word, CENTRE, len(out), angle, angle, f57v_quarters.quarter_at(angle, bounds) + 1, True) for word in f57v_reading.CENTRE.get(text, text).split()]

    word, angle, _ = f57v_drawing.OUTSIDE
    return out + [OnWheel(word, OUTSIDE, 0, angle, angle, 0, True)]


def wheel_words() -> list[OnWheel]:
    return [item for ring in ring_items().values() for item in ring if item.word] + words_beyond_rings()


def side_by_side(ring: list[OnWheel]) -> list[tuple[OnWheel, OnWheel]]:
    """
    Two words of a ring with nothing between them, round the ring.
    """
    return [(item, after) for item, after in zip(ring, ring[1:] + ring[:1]) if item.word and after.word]


def across_marks(ring: list[OnWheel]) -> list[tuple[OnWheel, tuple[OnWheel, ...], OnWheel]]:
    """
    A word, the marks that follow it and the next word, round the ring.
    """
    out = []
    for place, item in enumerate(ring):
        if not item.word:
            continue

        marks = []
        at = (place + 1) % len(ring)
        while not ring[at].word:
            marks.append(ring[at])
            at = (at + 1) % len(ring)
        if marks:
            out.append((item, tuple(marks), ring[at]))
    return out


def mark_glyphs(marks: tuple[OnWheel, ...]) -> Glyphs:
    """
    The marks of a group as single glyphs: a mark of two glyphs (vs, ar, yf, vo) counts as two, a sign the
    transliteration keeps under a number as one.
    """
    return tuple(glyph for mark in marks for glyph in (corpus.glyphs_of(mark.text, False) if "@" not in mark.text else (f66r_wheel_match.shown(mark.text),)))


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
    if form in ("written", "clean"):
        return [word]

    if form in ("careful", "loose"):
        return ["".join(part) for part in unglued.cut_by(found.cutter, form, unglued.glyphs(word))]

    ended, stood = corpus.cuts_to_the_end(found.pattern, found.alone, word, "-")
    if form == "pieces":
        return ended.split()

    if form == "standing":
        return stood.split()

    return [unit for units in corpus.into_buckets([stood.split()], found.pieces) for unit in units]


@functools.lru_cache
def book_units(form: str) -> tuple[Unit, ...]:
    """
    The units of the book without f57v in a form, as transcribed.
    """
    found = rules()
    out = []
    for token in corpus.tokens():
        if token.page == WHEEL:
            continue

        if form == "careful":
            texts = ["".join(part) for part in unglued.cut_by(found.cutter, form, unglued.glyphs(token.stem))] if token.noise == "-" else []
        else:
            texts = ["".join(word) for word in corpus.words_of(token, FORMS[form])]
        out += [Unit(text, KINDS[token.kind], token.hand, token.page, token.noise) for text in texts]
    return tuple(out)


def spelled(text: str, merged: bool) -> str:
    return "".join(corpus.glyphs_of(text, True)) if merged else text


@functools.lru_cache
def counts(form: str, merged: bool) -> Counter:
    return Counter(spelled(unit.text, merged) for unit in book_units(form))


def stands_elsewhere(word: str, form: str = "written", merged: bool = False) -> int:
    return counts(form, merged)[spelled(word, merged)]


def rarity(count: int) -> str:
    return "only here" if count == 0 else "rare" if count <= FEW else "common"


@dataclass(frozen=True)
class OnWheel:
    text: str
    ring: str
    place: int
    start: float
    end: float
    quarter: int
    word: bool

    @property
    def middle(self) -> float:
        return (self.start + ((self.end - self.start) % 360) / 2) % 360


@dataclass(frozen=True)
class Unit:
    text: str
    kind: str
    hand: str
    page: str
    noise: str


@dataclass(frozen=True)
class Rules:
    cutter: unglued.Cutter
    pattern: corpus.PatternCut
    alone: frozenset[Glyphs]
    pieces: frozenset[Glyphs]
