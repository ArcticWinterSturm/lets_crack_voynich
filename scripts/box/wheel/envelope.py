"""
The envelope of the wheel of f57v (RemoteFox, 1 Nov 2026: "pokud bereme text jako ciphertext, tak ty tokeny které
ho tvoří jsou obálka cleartextu ... něco z kola co tvoří obálku. outer layer"): every word decomposed into pieces
that physically stand on the wheel, each piece with every place it stands at. No Latin, no program, no turn: the
lattice of places is the layer a key or a program is searched over later (remotefox/remotefox_analyza_obalka.md).

Pieces    every contiguous run of letters of every reading of every item of the output rings (rings 1, 2 = the row,
          3 and 4 by default; `rings` leaves some out, RemoteFox 1 Nov 2026: "myslím že kolo 2 je vstup, ale
          samozřejmě si tím jistý nejsem. a nikde to neříká že nemůže být použito i jako výstup"), as
          box.sources.wheel.glyphs has them; the centre and dairal are left out. A location keeps the ring and the
          ring's own place (from 0: the coordinate to keep), the item, the run in the item (letters and glyphs),
          whether it is the whole item, whether a piece boundary falls inside an a-family sign of the item, the
          angle in the drawn position and the quarter of the row (box.sources.wheel.geometry: zero at 308.55
          degrees, as images/teorie/f57v_strips_q*.jpg). Angle and quarter are an aid only: rings are not grouped
          into discs (RemoteFox: "ten řez jsme jen zkoušeli na dvě kola, ale můžou to být tři"), the places of a
          ring are what does not change under a turn. A numbered sign (@169;) is one glyph as it is and its item is
          flagged sign; the book never writes one, so it only ever matches itself.
Modes     word and item go through the same function (unit_options), in one of MODES:
          wheel  (the default; RemoteFox 1 Nov 2026: "na kole jsou tak je řešit nebudeme a nebudou to ee"; 9 Nov:
                 "nechci cth nadále rozkládat na ete a tak podobně") the canon of box.sources (CANON.units): sh and ch
                 one letter each, matched as they stand on the wheel (sh: r1:17, r3:22, inside shes, sher, shkeal,
                 sheky, dshdy; ch inside pchchy, ofchey, soefchees, chedaiin, chety, tchor); a bench gallows (ckh,
                 cth, cph, cfh) and a bare c before a gallows (ct ...) one letter each as written. No output ring
                 holds one (the centre's ocfhor holds cfh), so a word with one is not decomposed: off_wheel() names
                 the sign, nothing stands in for it.
          wheel_before_9nov  the wheel mode before 9 Nov (box.sources.BENCH_BEFORE_9NOV), kept to reproduce its
                 runs: a bench gallows has three readings, each flagged on the variant:
                   canon     e + X + e in the orders tee / ete / eet, as the canon read it before 9 Nov;
                   opener    OPENER + X: the c of the bench is the sign of row place 16 (the data read it e; on
                             images/teorie/f57v_strips_q1.jpg at 34 degrees an open c with a stroke, a started
                             bench), X from anywhere, the closing half of the bench no piece of the wheel. Ring 4
                             place 8 (8 degrees, read e, the same open c with a stroke) is an opener too, flagged a
                             variant while ring 2 is an output ring and the opener when it is not;
                   ligature  X written over ch or e e that stand next to it inside one item (okees, okeey, okeeod,
                             lkeeol: k + e e; oteeody: t + e e; tchor: t + ch; pchchy: p + ch; soefchees, ofchey:
                             f + ch): the bench letters X e e, X ch (X first) or e e X, ch X (X last) must lie
                             inside one piece, which may be a cut and may run on into the word.
                 A bare c of the book (I111, a started bench) reads as the canon or as the opener; before a gallows
                 c X, as the canon (e X and the bench orders) or OPENER + X.
          bench  the reading before 7 Nov (box.sources.BENCH_BEFORE_7NOV, the words and the wheel's items both):
                 ch = e e, a bench gallows = e + X + e in the orders, sh = the bench with s, r, d or y (twelve
                 readings).
          In all, the a family (aiin, ain, air, ar, al, am ...) is one sign spelled by its glyphs so that a piece
          may end inside it (RemoteFox: "řez to určitě může být, to pravidlo vzniklo předtím než jsem zjistil že
          je tam třeba "il". to se někde vzít musí."); a boundary inside an a-family sign, on the side of the word
          or of the item, is an a-family cut and is counted. k and t, f and p, r and s stay apart: f stands on the
          wheel only in quarters 1 and 2, p only in 3 and 4. A run of i outside the a family is one i, g = m and
          the rest of the canon.
Variants  every EVA spelling of a word (his {a|b}, {r|s} ...) times every reading of its units; the same letters with
          the same a-family signs and the same joined spans once, under the first spelling that gives them. A glyph
          ZL could not read (his _, EVA ?) or a bench gallows is a letter the wheel has not, so such a variant has no
          decomposition; Variant.off_wheel() and Envelope.off_wheel name such letters.
Costs     what a decomposition costs a human (RemoteFox: "musíme brát v úvahu že to používali lidi"): pieces;
          cuts = pieces that stand on the wheel only as a cut of an item, never whole; a-family cuts = boundaries of
          the decomposition inside an a-family sign of the word plus pieces that stand only as an a-family cut of an
          item; whole = pieces that stand somewhere as a whole item. Decompositions sort by fewest pieces, then fewest
          cuts, fewest a-family cuts, most whole items.

Nothing is capped: count() says how many decompositions a variant has before decompositions() lists them.
"""

from __future__ import annotations

import re
import functools
import itertools
from dataclasses import field
from dataclasses import dataclass
from collections.abc import Iterator

from canon_alphabet import UNIT
from canon_alphabet import GALLOWS
from canon_alphabet import A_FAMILY
from canon_alphabet import PRIVATE_USE
from canon_alphabet import BENCH_GALLOWS
from box.sources import f66r
from box.sources import wheel
from box.sources import manuscript
from box.sources.wheel import Unit
from box.sources.alphabet import CANON
from box.sources.manuscript import Word
from box.sources.wheel import GlyphItem
from box.sources.alphabet import Alphabet
from box.sources.provenance import Source
from box.sources.alphabet import BENCH_BEFORE_7NOV
from box.sources.alphabet import BENCH_BEFORE_9NOV

RINGS = (1, 2, 3, 4)
ALL_RINGS = (1, 2, 3, 4, wheel.CENTRE_RING, wheel.OUTSIDE_RING)
PAGES = ("f49v", "f58r", "f85r1", "f66r")
PAPER_PAGE = "f66r"
MODES = ("wheel", "wheel_before_9nov", "bench")
MODE = "wheel"
SPLIT_MODE = "wheel_before_9nov"
ALPHABETS: dict[str, Alphabet] = {"wheel": CANON, SPLIT_MODE: BENCH_BEFORE_9NOV, "bench": BENCH_BEFORE_7NOV}
WHEEL_SIGNS = ("sh", "ch")
BENCH_UNIT = re.compile(r"c[ktpf]h?")
OPENER = "c"
OPENER_ROW_PLACE = 16
OPENER_RING_4 = (4, 8)
CANON_READING = "canon"
OPENER_READING = "opener"
LIGATURE_FIRST = "ligature X-first"
LIGATURE_LAST = "ligature X-last"
READINGS = (CANON_READING, OPENER_READING, LIGATURE_FIRST, LIGATURE_LAST)
ROW_OPENER = "row place 16"
RING_4_OPENER = "ring 4 place 8"


@dataclass(frozen=True, slots=True)
class Option:
    """
    One reading of one unit: its signs (an a-family sign one string, spelled into letters by spell()), the bench
    reading it is (READINGS, with the order for the canon: "canon tee"; "" for a unit that is no bench) and whether
    its letters must lie inside one piece (a ligature).
    """

    signs: tuple[str, ...]
    reading: str = ""
    joined: bool = False


def unit_options(eva: str, mode: str = MODE) -> tuple[tuple[Option, ...], ...]:
    """
    A word or an item as written (EVA) cut into units, every unit with its readings in `mode` (see the module).

    Raises:
        ValueError: An unknown mode.
    """
    if mode not in MODES:
        raise ValueError(f"mode is one of {MODES}, not {mode!r}")

    canon = ALPHABETS[mode].units(eva)
    if mode != SPLIT_MODE:
        return tuple(tuple(Option(reading) for reading in unit) for unit in canon)

    units = UNIT.findall(eva)
    out: list[tuple[Option, ...]] = []
    i = 0
    for readings in canon:
        unit = units[i]
        if unit == "c" and i + 1 < len(units) and units[i + 1] in GALLOWS:
            out.append(canon_options(readings, units[i + 1]) + (Option((OPENER, units[i + 1]), OPENER_READING),))
            i += 2
            continue
        if unit in BENCH_GALLOWS:
            sign = unit[1]
            out.append(
                canon_options(readings, sign) + (Option((OPENER, sign), OPENER_READING),) + ligature_options(sign)
            )
        elif unit == "c":
            out.append(tuple(Option(reading) for reading in readings) + (Option((OPENER,), OPENER_READING),))
        else:
            out.append(tuple(Option(reading) for reading in readings))
        i += 1

    if i != len(units):
        raise ValueError(f"{eva!r}: the walk over its units does not match the canon's cut")
    return tuple(out)


def canon_options(readings: tuple[tuple[str, ...], ...], sign: str) -> tuple[Option, ...]:
    """The canon's readings of a bench as options, each named by its order (canon tee, canon ete, canon et ...)."""
    return tuple(
        Option(reading, f"{CANON_READING} {''.join('t' if letter == sign else 'e' for letter in reading)}")
        for reading in readings
    )


def ligature_options(sign: str) -> tuple[Option, ...]:
    return (
        Option((sign, "e", "e"), LIGATURE_FIRST, True),
        Option((sign, "ch"), LIGATURE_FIRST, True),
        Option(("e", "e", sign), LIGATURE_LAST, True),
        Option(("ch", sign), LIGATURE_LAST, True),
    )


def reading_class(reading: str) -> str:
    """The reading without the order of the canon: canon tee -> canon."""
    return CANON_READING if reading.startswith(CANON_READING) else reading


@functools.cache
def index(mode: str = MODE, rings: tuple[int, ...] = RINGS) -> Index:
    """
    Every piece of the output rings to the places it stands at (cached); in SPLIT_MODE also the opener. The
    centre (wheel.CENTRE_RING) and dairal (wheel.OUTSIDE_RING) may be asked for too (ALL_RINGS; the thread used them
    in I290: arkaldy, dair), the catalogue leaves them out.

    Raises:
        ValueError: An unknown mode or ring.
    """
    if mode not in MODES:
        raise ValueError(f"mode is one of {MODES}, not {mode!r}")
    if not set(rings) <= set(ALL_RINGS):
        raise ValueError(f"rings are some of {ALL_RINGS}, not {rings}")

    quarters = wheel.geometry().quarters
    found: dict[tuple[str, ...], dict[tuple[int, int, int, int], Location]] = {}
    for ring in sorted(rings):
        for item in wheel.glyphs(ring, ALPHABETS[mode]):
            for reading in item_readings(item, mode):
                add_runs(found, item, reading, quarters)
    if mode == SPLIT_MODE:
        add_openers(found, rings, quarters)

    return Index({piece: tuple(sorted(places.values(), key=Location.order)) for piece, places in found.items()})


def item_readings(item: GlyphItem, mode: str = MODE) -> list[ItemReading]:
    """
    Every reading of an item as letters, with the arc and the glyphs of every letter.

    Raises:
        ValueError: A unit of the wheel that the wheel mode does not cut as one unit.
    """
    out: dict[tuple[tuple[str, ...], frozenset[int]], ItemReading] = {}
    for combo in itertools.product(*(unit_readings(unit, mode) for unit in item.units)):
        letters: list[str] = []
        inner: set[int] = set()
        arcs: list[tuple[float, float, int, int]] = []
        for unit, alternative in zip(item.units, combo, strict=True):
            spelled, spelled_inner = spell(alternative)
            inner |= {len(letters) + at for at in spelled_inner}
            letters += spelled
            arcs += letter_arcs(item, unit, spelled)
        key = (tuple(letters), frozenset(inner))
        out.setdefault(key, ItemReading(key[0], key[1], tuple(arcs)))

    return list(out.values())


def unit_readings(unit: Unit, mode: str) -> tuple[tuple[str, ...], ...]:
    """
    The readings of one unit of an item: as box.sources has them in the bench mode (the item read in
    BENCH_BEFORE_7NOV), or the wheel mode's.

    Raises:
        ValueError: A unit the wheel mode cuts into more units than one.
    """
    if mode == "bench":
        return unit.readings

    found = unit_options(unit.eva, mode)
    if len(found) != 1:
        raise ValueError(f"the unit {unit.eva!r} of the wheel is {len(found)} units in the wheel mode")
    return tuple(option.signs for option in found[0])


def spell(alternative: tuple[str, ...]) -> tuple[list[str], set[int]]:
    """
    One reading of one unit as letters and the boundaries inside it that cut an a-family sign; sh, ch and a bench
    gallows read as a unit (cth, ct) are one letter each.

    Raises:
        ValueError: A unit of more than one character that is not an a-family sign or a sign of the wheel.
    """
    letters: list[str] = []
    inner: set[int] = set()
    for sign in alternative:
        if sign in WHEEL_SIGNS or BENCH_UNIT.fullmatch(sign):
            letters.append(sign)
            continue
        if len(sign) > 1:
            if not A_FAMILY.fullmatch(sign):
                raise ValueError(f"{sign!r} is one unit of the canon but not an a-family sign")
            inner |= {len(letters) + at for at in range(1, len(sign))}
        letters += sign

    return letters, inner


def letter_arcs(item: GlyphItem, unit: Unit, letters: list[str]) -> list[tuple[float, float, int, int]]:
    """
    The arc and the glyphs (first, last + 1) of every letter of a unit: a glyph each where the letters are the
    glyphs one to one (ch as e e, an a-family sign, a plain letter), else the arc of the whole unit (a bench gallows,
    read k e e or as one letter, sh, ch as one letter, a run of i, a numbered sign).
    """
    first, last = unit.glyphs
    covered = item.glyphs[first:last]
    one_to_one = len(covered) == len(letters) and (unit.eva == "ch" or [glyph.text for glyph in covered] == letters)
    if one_to_one:
        return [(glyph.start, glyph.end, first + k, first + k + 1) for k, glyph in enumerate(covered)]

    return [(unit.start, unit.end, first, last)] * len(letters)


def add_runs(found: dict, item: GlyphItem, reading: ItemReading, quarters: tuple[float, ...]) -> None:
    size = len(reading.letters)
    for start in range(size):
        for end in range(start + 1, size + 1):
            piece = reading.letters[start:end]
            glyph_start, glyph_end = reading.arcs[start][2], reading.arcs[end - 1][3]
            places = found.setdefault(piece, {})
            key = (item.ring, item.place, glyph_start, glyph_end)
            if key in places:
                places[key].item_readings.append(reading.text)
                continue

            angle_start, angle_end = reading.arcs[start][0], reading.arcs[end - 1][1]
            places[key] = Location(
                ring=item.ring,
                place=item.place,
                item=item.text,
                start=start,
                end=end,
                glyph_start=glyph_start,
                glyph_end=glyph_end,
                whole=start == 0 and end == size,
                a_cut=start in reading.inner or end in reading.inner,
                sign=item.kind == "sign",
                angle_start=angle_start,
                angle_end=angle_end,
                quarter=quarter_of(middle(angle_start, angle_end), quarters),
                item_letters=reading.letters,
                item_readings=[reading.text],
            )


def opener_places(rings: tuple[int, ...] = RINGS) -> list[tuple[int, int, str]]:
    """
    The places of the opener among the output rings, (ring, place from 0, flag): row place 16 four times round
    ring 2, and ring 4 place 8, flagged a variant while ring 2 is an output ring.

    Raises:
        ValueError: An opener place where the wheel does not read e.
    """
    out = []
    if wheel.ROW_RING in rings:
        out += [
            (wheel.ROW_RING, place, ROW_OPENER)
            for place in range(wheel.ROW_ITEMS)
            if place % wheel.ROW_PLACES == OPENER_ROW_PLACE - 1
        ]
    if OPENER_RING_4[0] in rings:
        flag = f"{RING_4_OPENER}, variant" if wheel.ROW_RING in rings else RING_4_OPENER
        out.append((*OPENER_RING_4, flag))
    for ring, place, _ in out:
        text = wheel.glyphs(ring)[place].text
        if text != "e":
            raise ValueError(f"the opener at ring {ring} place {place} reads {text!r}, not e")
    return out


def add_openers(found: dict, rings: tuple[int, ...], quarters: tuple[float, ...]) -> None:
    places = found.setdefault((OPENER,), {})
    for ring, place, flag in opener_places(rings):
        item = wheel.glyphs(ring)[place]
        glyph = item.glyphs[0]
        places[(ring, place, 0, 1)] = Location(
            ring=ring,
            place=place,
            item=item.text,
            start=0,
            end=1,
            glyph_start=0,
            glyph_end=1,
            whole=True,
            a_cut=False,
            sign=False,
            angle_start=glyph.start,
            angle_end=glyph.end,
            quarter=quarter_of(middle(glyph.start, glyph.end), quarters),
            item_letters=(OPENER,),
            item_readings=[OPENER],
            opener=flag,
        )


def middle(start: float, end: float) -> float:
    return (start + (end - start) % 360 / 2) % 360


def quarter_of(angle: float, quarters: tuple[float, ...]) -> int:
    """The quarter of the row (1 to 4) an angle lies in; quarters are the angles where each starts."""
    for number, start in enumerate(quarters, 1):
        stop = quarters[number % len(quarters)]
        if (angle - start) % 360 < (stop - start) % 360:
            return number

    raise ValueError(f"angle {angle} lies in no quarter of {quarters}")


def decompose(word: Word, mode: str = MODE, rings: tuple[int, ...] = RINGS) -> Envelope:
    """Every variant of a word of the manuscript with its lattice of pieces."""
    return Envelope(
        word.locus, word.index, word.written, word.uncertain, decompose_spellings(word.variants, mode, rings)
    )


def decompose_spellings(
    spellings: tuple[str, ...], mode: str = MODE, rings: tuple[int, ...] = RINGS
) -> tuple[Variant, ...]:
    """Every variant of the EVA spellings of one word (see the module), each with its lattice of pieces."""
    pieces = index(mode, rings)
    out: list[Variant] = []
    seen: set[tuple[tuple[str, ...], frozenset[int], frozenset[tuple[int, int]]]] = set()
    for spelling in spellings:
        for combo in itertools.product(*unit_options(spelling, mode)):
            letters: list[str] = []
            inner: set[int] = set()
            joined: set[tuple[int, int]] = set()
            for option in combo:
                spelled, spelled_inner = spell(option.signs)
                inner |= {len(letters) + at for at in spelled_inner}
                if option.joined:
                    joined.add((len(letters), len(letters) + len(spelled)))
                letters += spelled
            key = (tuple(letters), frozenset(inner), frozenset(joined))
            if key in seen:
                continue

            seen.add(key)
            readings = tuple(option.reading for option in combo if option.reading)
            edges = lattice(key[0], pieces, key[2])
            out.append(Variant(len(out), spelling, key[0], key[1], edges, readings, key[2], mode, rings))

    return tuple(out)


def lattice(
    letters: tuple[str, ...], pieces: Index, joined: frozenset[tuple[int, int]] = frozenset()
) -> tuple[tuple[int, ...], ...]:
    """
    For every position of the letters, the ends of the pieces that start there and stand on the wheel; no boundary
    falls strictly inside a joined span (a ligature lies inside one piece).
    """
    size = len(letters)
    inside = {at for start, end in joined for at in range(start + 1, end)}
    if inside:
        return tuple(
            (
                ()
                if start in inside
                else tuple(
                    end for end in range(start + 1, size + 1) if end not in inside and letters[start:end] in pieces
                )
            )
            for start in range(size)
        )
    return tuple(
        tuple(end for end in range(start + 1, size + 1) if letters[start:end] in pieces) for start in range(size)
    )


@functools.cache
def catalog(page: str, mode: str = MODE, rings: tuple[int, ...] = RINGS) -> PageEnvelope:
    """
    A page of the catalogue (cached): f49v, f58r, f85r1 in his reading (box.sources.page, the text of paragraphs),
    f66r the lines of text from paper (box.sources.f66r.lines("paper"), the columns left out).

    Raises:
        ValueError: A page outside PAGES.
    """
    if page not in PAGES:
        raise ValueError(f"the envelope catalogue has the pages {', '.join(PAGES)}, not {page}")

    lines = f66r.lines("paper") if page == PAPER_PAGE else manuscript.page(page).lines()
    found = tuple(tuple(decompose(word, mode, rings) for word in line) for line in lines)
    return PageEnvelope(page, lines[0][0].source, found, mode, rings)


def off_wheel(variants: tuple[Variant, ...]) -> tuple[str, ...]:
    """
    The letters no output ring holds when every variant holds one, the variants' in turn (the word is not written
    because of them: a sign off the wheel); () when some variant has none (it is written, or not for another reason).
    """
    found = [variant.off_wheel() for variant in variants]
    if not found or not all(found):
        return ()
    return tuple(dict.fromkeys(letter for letters in found for letter in letters))


def render(letters: tuple[str, ...] | str) -> str:
    """Letters as text, a numbered sign as (169) the way his readings write it."""
    return "".join(
        f"({ord(letter) - PRIVATE_USE})" if len(letter) == 1 and ord(letter) >= PRIVATE_USE else letter
        for letter in letters
    )


@dataclass(frozen=True, slots=True)
class ItemReading:
    """One reading of an item: its letters, the boundaries inside its a-family signs, (start, end, first glyph, last glyph + 1) per letter."""

    letters: tuple[str, ...]
    inner: frozenset[int]
    arcs: tuple[tuple[float, float, int, int], ...]

    @property
    def text(self) -> str:
        return render(self.letters)


@dataclass(slots=True)
class Location:
    """
    One place a piece stands at: ring, the ring's own place (from 0), the item, letters [start:end] of its first
    reading that gives the piece (item_letters) and glyphs [glyph_start:glyph_end], whole item or a cut, a-family
    cut, numbered sign, the arc in the drawn position and its quarter, every reading of the item that gives the
    piece there; opener: the opener this place is (ROW_OPENER, RING_4_OPENER, flagged a variant), "" for a piece.
    """

    ring: int
    place: int
    item: str
    start: int
    end: int
    glyph_start: int
    glyph_end: int
    whole: bool
    a_cut: bool
    sign: bool
    angle_start: float
    angle_end: float
    quarter: int
    item_letters: tuple[str, ...]
    item_readings: list[str]
    opener: str = ""

    def order(self) -> tuple[int, int, int]:
        return (self.ring, self.place, self.glyph_start)

    @property
    def reading(self) -> str:
        return self.item_readings[0]

    def shown(self) -> str:
        """The item in its reading with the piece in brackets: r1:21 [yt]y@90; ~a an a-family cut."""
        letters = self.item_letters
        inside = (
            render(letters[: self.start])
            + "["
            + render(letters[self.start : self.end])
            + "]"
            + render(letters[self.end :])
        )
        return (
            f"r{self.ring}:{self.place} {inside}@{self.angle_start:.0f}" + (" ~a" if self.a_cut else "") + self.mark()
        )

    def mark(self) -> str:
        return f" ({self.opener})" if self.opener else ""


class Index(dict):
    """Piece (a tuple of letters) to the locations it stands at, by ring and place."""

    def locations(self, piece: tuple[str, ...]) -> tuple[Location, ...]:
        return self.get(piece, ())

    def singles(self) -> dict[str, tuple[Location, ...]]:
        return {piece[0]: found for piece, found in sorted(self.items()) if len(piece) == 1}


@dataclass(frozen=True, slots=True)
class Piece:
    """One piece of a decomposition: its letters, where it lies in the variant, every location it stands at."""

    letters: tuple[str, ...]
    start: int
    end: int
    locations: tuple[Location, ...]

    @property
    def text(self) -> str:
        return render(self.letters)

    @property
    def whole(self) -> bool:
        return any(location.whole for location in self.locations)

    @property
    def a_cut(self) -> bool:
        """The piece stands on the wheel only as an a-family cut of an item."""
        return all(location.a_cut for location in self.locations)

    @property
    def kind(self) -> str:
        """w: stands as a whole item somewhere; a: only as an a-family cut; c: only as a cut."""
        return "w" if self.whole else "a" if self.a_cut else "c"


@dataclass(frozen=True, slots=True)
class Decomposition:
    """One decomposition of a variant: the boundaries (0, ..., len) and its pieces, with the costs to a human."""

    bounds: tuple[int, ...]
    pieces: tuple[Piece, ...]
    word_a_cuts: tuple[int, ...]

    @property
    def size(self) -> int:
        return len(self.pieces)

    @property
    def cuts(self) -> int:
        return sum(not piece.whole for piece in self.pieces)

    @property
    def a_cuts(self) -> int:
        return len(self.word_a_cuts) + sum(piece.a_cut for piece in self.pieces)

    @property
    def wholes(self) -> int:
        return sum(piece.whole for piece in self.pieces)

    @property
    def cost(self) -> tuple[int, int, int, int]:
        return (self.size, self.cuts, self.a_cuts, -self.wholes)

    @property
    def text(self) -> str:
        return "+".join(piece.text for piece in self.pieces)

    @property
    def kinds(self) -> str:
        return "+".join(piece.kind for piece in self.pieces)

    def places(self) -> tuple[frozenset[tuple[int, int, int, int]], ...]:
        """What the scribe takes, reading aside: per piece the set of (ring, place, first glyph, last glyph + 1)."""
        return tuple(
            frozenset((loc.ring, loc.place, loc.glyph_start, loc.glyph_end) for loc in piece.locations)
            for piece in self.pieces
        )


@dataclass(frozen=True, slots=True)
class Variant:
    """
    One variant of a word: its number in the word, the EVA spelling it came from, its letters, the boundaries inside
    its a-family signs, and the lattice: per position the ends of the pieces of the wheel that start there. readings:
    the reading of every bench of the variant in order (READINGS; the canon with its order); joined: the spans that
    lie inside one piece (ligatures); mode and rings: the index the lattice stands on.
    """

    number: int
    spelling: str
    letters: tuple[str, ...]
    inner: frozenset[int]
    edges: tuple[tuple[int, ...], ...]
    readings: tuple[str, ...] = ()
    joined: frozenset[tuple[int, int]] = frozenset()
    mode: str = MODE
    rings: tuple[int, ...] = RINGS
    pieces_by_span: dict = field(default_factory=dict, compare=False, repr=False)

    @property
    def text(self) -> str:
        return render(self.letters)

    @property
    def reading(self) -> str:
        """The bench readings of the variant joined by ', ' ("" without a bench)."""
        return ", ".join(self.readings)

    def off_wheel(self) -> tuple[str, ...]:
        """The letters of the variant no output ring holds (a bench gallows, an unread glyph): no decomposition then."""
        pieces = index(self.mode, self.rings)
        return tuple(dict.fromkeys(letter for letter in self.letters if not pieces.locations((letter,))))

    def count(self) -> int:
        """The number of decompositions, without listing them."""
        size = len(self.letters)
        ways = [0] * (size + 1)
        ways[size] = 1
        for start in range(size - 1, -1, -1):
            ways[start] = sum(ways[end] for end in self.edges[start])
        return ways[0]

    def fewest(self) -> int | None:
        """The fewest pieces of a decomposition, None when there is none."""
        size = len(self.letters)
        least: list[int | None] = [None] * (size + 1)
        least[size] = 0
        for start in range(size - 1, -1, -1):
            options = [least[end] + 1 for end in self.edges[start] if least[end] is not None]
            least[start] = min(options) if options else None
        return least[0]

    def decompositions(self) -> list[Decomposition]:
        """Every decomposition, the cheapest to a human first (see the module)."""
        found = [self.decomposition(bounds) for bounds in self.walk(0, (0,))]
        return sorted(found, key=lambda decomposition: (decomposition.cost, decomposition.bounds))

    def walk(self, start: int, bounds: tuple[int, ...]) -> Iterator[tuple[int, ...]]:
        if start == len(self.letters):
            yield bounds
            return

        for end in self.edges[start]:
            yield from self.walk(end, bounds + (end,))

    def decomposition(self, bounds: tuple[int, ...]) -> Decomposition:
        pieces = tuple(self.piece(start, end) for start, end in itertools.pairwise(bounds))
        if tuple(letter for piece in pieces for letter in piece.letters) != self.letters:
            raise ValueError(f"the pieces {[piece.text for piece in pieces]} do not spell {self.text}")

        return Decomposition(bounds, pieces, tuple(bound for bound in bounds[1:-1] if bound in self.inner))

    def piece(self, start: int, end: int) -> Piece:
        found = self.pieces_by_span.get((start, end))
        if found is None:
            letters = self.letters[start:end]
            locations = index(self.mode, self.rings).locations(letters)
            found = self.pieces_by_span[start, end] = Piece(letters, start, end, locations)
        return found


@dataclass(frozen=True, slots=True)
class Envelope:
    """One word of the manuscript where it stands, as written (main EVA), his ? and every variant with its lattice."""

    locus: str
    index: int
    written: str
    uncertain: bool
    variants: tuple[Variant, ...]

    @property
    def decomposable(self) -> bool:
        return any(variant.fewest() is not None for variant in self.variants)

    @property
    def off_wheel(self) -> tuple[str, ...]:
        """The letters off the wheel that keep the word from being written (off_wheel of its variants)."""
        return off_wheel(self.variants)

    def fewest(self) -> int | None:
        found = [least for variant in self.variants if (least := variant.fewest()) is not None]
        return min(found) if found else None

    def count(self) -> int:
        return sum(variant.count() for variant in self.variants)

    def decompositions(self) -> list[tuple[Variant, Decomposition]]:
        """Every decomposition of every variant, the cheapest to a human first."""
        found = [(variant, decomposition) for variant in self.variants for decomposition in variant.decompositions()]
        return sorted(found, key=lambda pair: (pair[1].cost, pair[0].number, pair[1].bounds))


@dataclass(frozen=True, slots=True)
class PageEnvelope:
    """A page of the catalogue: its name, where its text came from, its lines of words with their envelopes, the index."""

    page: str
    source: Source
    lines: tuple[tuple[Envelope, ...], ...]
    mode: str = MODE
    rings: tuple[int, ...] = RINGS

    def words(self) -> list[Envelope]:
        return [word for line in self.lines for word in line]
