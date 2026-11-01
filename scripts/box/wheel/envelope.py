"""
The envelope of the wheel of f57v (RemoteFox, 1 Nov 2026: "pokud bereme text jako ciphertext, tak ty tokeny které
ho tvoří jsou obálka cleartextu ... něco z kola co tvoří obálku. outer layer"): every word decomposed into pieces
that physically stand on the wheel, each piece with every place it stands at. No Latin, no program, no turn: the
lattice of places is the layer a key or a program is searched over later (remotefox/remotefox_analyza_obalka.md).

Pieces    every contiguous run of letters of every reading of every item of rings 1, 2 (the row), 3 and 4, as
          box.sources.wheel.glyphs has them; the centre and dairal are left out. A location keeps the ring and the
          ring's own place (from 0: the coordinate to keep), the item, the run in the item (letters and glyphs),
          whether it is the whole item, whether a piece boundary falls inside an a-family sign of the item, the
          angle in the drawn position and the quarter of the row (box.sources.wheel.geometry: zero at 308.55
          degrees, as images/teorie/f57v_strips_q*.jpg). Angle and quarter are an aid only: rings are not grouped
          into discs (RemoteFox: "ten řez jsme jen zkoušeli na dvě kola, ale můžou to být tři"), the places of a
          ring are what does not change under a turn. A numbered sign (@169;) is one glyph as it is and its item is
          flagged sign; the book never writes one, so it only ever matches itself.
Letters   word and item go through the same function, Alphabet.units of the canon: ch = e e, a bench gallows = e +
          its sign + e in the orders tee / ete / eet, sh = the bench with s, r, d or y (twelve readings), a run of i
          outside the a family one i, g = m and the rest of the canon. The a family (aiin, ain, air, ar, al, am ...)
          is one sign of the canon, spelled here by its glyphs so that a piece may end inside it (RemoteFox: "řez to
          určitě může být, to pravidlo vzniklo předtím než jsem zjistil že je tam třeba "il". to se někde vzít
          musí."); a boundary inside an a-family sign, on the side of the word or of the item, is an a-family cut and
          is counted. k and t, f and p, r and s stay apart: f stands on the wheel only in quarters 1 and 2, p only in
          3 and 4.
Variants  every EVA spelling of a word (his {a|b}, {r|s} ...) times every reading of its units; the same letters with
          the same a-family signs once, under the first spelling that gives them. A glyph ZL could not read (his _,
          EVA ?) is a letter the wheel has not, so such a variant has no decomposition.
Costs     what a decomposition costs a human (RemoteFox: "musíme brát v úvahu že to používali lidi"): pieces;
          cuts = pieces that stand on the wheel only as a cut of an item, never whole; a-family cuts = boundaries of
          the decomposition inside an a-family sign of the word plus pieces that stand only as an a-family cut of an
          item; whole = pieces that stand somewhere as a whole item. Decompositions sort by fewest pieces, then fewest
          cuts, fewest a-family cuts, most whole items.

Nothing is capped: count() says how many decompositions a variant has before decompositions() lists them.
"""

from __future__ import annotations

import functools
import itertools
from dataclasses import field
from dataclasses import dataclass
from collections.abc import Iterator

from canon_alphabet import A_FAMILY
from canon_alphabet import PRIVATE_USE
from box.sources import f66r
from box.sources import wheel
from box.sources import manuscript
from box.sources.wheel import Unit
from box.sources.alphabet import CANON
from box.sources.manuscript import Word
from box.sources.wheel import GlyphItem
from box.sources.provenance import Source

RINGS = (1, 2, 3, 4)
PAGES = ("f49v", "f58r", "f85r1", "f66r")
PAPER_PAGE = "f66r"


@functools.cache
def index() -> Index:
    """Every piece of rings 1 to 4 to the places it stands at (cached)."""
    quarters = wheel.geometry().quarters
    found: dict[tuple[str, ...], dict[tuple[int, int, int, int], Location]] = {}
    for ring in RINGS:
        for item in wheel.glyphs(ring):
            for reading in item_readings(item):
                add_runs(found, item, reading, quarters)

    return Index({piece: tuple(sorted(places.values(), key=Location.order)) for piece, places in found.items()})


def item_readings(item: GlyphItem) -> list[ItemReading]:
    """Every reading of an item as letters, with the arc and the glyphs of every letter."""
    out: dict[tuple[tuple[str, ...], frozenset[int]], ItemReading] = {}
    for combo in itertools.product(*(unit.readings for unit in item.units)):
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


def spell(alternative: tuple[str, ...]) -> tuple[list[str], set[int]]:
    """
    One reading of one unit as letters and the boundaries inside it that cut an a-family sign.

    Raises:
        ValueError: A unit of more than one character that is not an a-family sign.
    """
    letters: list[str] = []
    inner: set[int] = set()
    for sign in alternative:
        if len(sign) > 1:
            if not A_FAMILY.fullmatch(sign):
                raise ValueError(f"{sign!r} is one unit of the canon but not an a-family sign")
            inner |= {len(letters) + at for at in range(1, len(sign))}
        letters += sign

    return letters, inner


def letter_arcs(item: GlyphItem, unit: Unit, letters: list[str]) -> list[tuple[float, float, int, int]]:
    """
    The arc and the glyphs (first, last + 1) of every letter of a unit: a glyph each where the letters are the
    glyphs one to one (ch as e e, an a-family sign, a plain letter), else the arc of the whole unit (a bench gallows
    read k e e, sh, a run of i, a numbered sign).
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


def middle(start: float, end: float) -> float:
    return (start + (end - start) % 360 / 2) % 360


def quarter_of(angle: float, quarters: tuple[float, ...]) -> int:
    """The quarter of the row (1 to 4) an angle lies in; quarters are the angles where each starts."""
    for number, start in enumerate(quarters, 1):
        stop = quarters[number % len(quarters)]
        if (angle - start) % 360 < (stop - start) % 360:
            return number

    raise ValueError(f"angle {angle} lies in no quarter of {quarters}")


def decompose(word: Word) -> Envelope:
    """Every variant of a word of the manuscript with its lattice of pieces."""
    return Envelope(word.locus, word.index, word.written, word.uncertain, decompose_spellings(word.variants))


def decompose_spellings(spellings: tuple[str, ...]) -> tuple[Variant, ...]:
    """Every variant of the EVA spellings of one word (see the module), each with its lattice of pieces."""
    pieces = index()
    out: list[Variant] = []
    seen: set[tuple[tuple[str, ...], frozenset[int]]] = set()
    for spelling in spellings:
        for combo in itertools.product(*CANON.units(spelling)):
            letters, inner = spell(tuple(sign for unit in combo for sign in unit))
            key = (tuple(letters), frozenset(inner))
            if key in seen:
                continue

            seen.add(key)
            out.append(Variant(len(out), spelling, key[0], key[1], lattice(key[0], pieces)))

    return tuple(out)


def lattice(letters: tuple[str, ...], pieces: Index) -> tuple[tuple[int, ...], ...]:
    """For every position of the letters, the ends of the pieces that start there and stand on the wheel."""
    size = len(letters)
    return tuple(
        tuple(end for end in range(start + 1, size + 1) if letters[start:end] in pieces) for start in range(size)
    )


@functools.cache
def catalog(page: str) -> PageEnvelope:
    """
    A page of the catalogue (cached): f49v, f58r, f85r1 in his reading (box.sources.page, the text of paragraphs),
    f66r the lines of text from paper (box.sources.f66r.lines("paper"), the columns left out).

    Raises:
        ValueError: A page outside PAGES.
    """
    if page not in PAGES:
        raise ValueError(f"the envelope catalogue has the pages {', '.join(PAGES)}, not {page}")

    lines = f66r.lines("paper") if page == PAPER_PAGE else manuscript.page(page).lines()
    found = tuple(tuple(decompose(word) for word in line) for line in lines)
    return PageEnvelope(page, lines[0][0].source, found)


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
    piece there.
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
        return f"r{self.ring}:{self.place} {inside}@{self.angle_start:.0f}" + (" ~a" if self.a_cut else "")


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
    its a-family signs, and the lattice: per position the ends of the pieces of the wheel that start there.
    """

    number: int
    spelling: str
    letters: tuple[str, ...]
    inner: frozenset[int]
    edges: tuple[tuple[int, ...], ...]
    pieces_by_span: dict = field(default_factory=dict, compare=False, repr=False)

    @property
    def text(self) -> str:
        return render(self.letters)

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
            found = self.pieces_by_span[start, end] = Piece(letters, start, end, index().locations(letters))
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
    """A page of the catalogue: its name, where its text came from, its lines of words with their envelopes."""

    page: str
    source: Source
    lines: tuple[tuple[Envelope, ...], ...]

    def words(self) -> list[Envelope]:
        return [word for line in self.lines for word in line]
