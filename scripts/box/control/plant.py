"""
The planted text in the manuscript's mode (skill voynich, the scribe is a man without compute): a period text of
box.sources.corpora laid on the lines, paragraphs and pages of a hand, written word by word by an encoder (the
family's generator, or the fixed substitution of plant W), a start of the seam table in front of a share phi of the
words, local scribal errors, optionally foreign units between the cipher's.

Plant W (core_vocabulary, word_order_operations, page_colour_core_echo.base_text; the base of the night runs of 25
and 26 Oct 2026): every letter of the text one of the manuscript's 30 commonest units (a random bijection per text);
the seam start fixed per last unit of the word before (the plant's last units take the book's rows by rank), drawn
in a share phi of the words; ERRORS of the words one local error.

Errors   only "local" (canon: never a slipped state; RemoteFox 22 Oct 2026): one unit of the word miswritten (another
         unit of the book), one unit left out (a copying slip inside the word; the stream goes on, the next word's
         start is read off what was written), or the start drawn wrong; a third each. Anything else is an error.
Foreign  a share F of the units written are units of the book as they fall ("any": RemoteFox's manuscript has no
         reason to avoid the table; I199: "avoid" and a slipped click made the hruba checks pass by construction).
         "avoid" is not offered.

The port of word_order_operations (lay_out, write_cipher, with_errors, Cipher, BookWords) draws the same random
numbers in the same order, so plant W here is plant W there bit for bit (tests/box/test_control_examples.py).
"""

from __future__ import annotations

import random
import dataclasses
import core_vocabulary as cv
from collections import Counter
from dataclasses import dataclass
from collections.abc import Callable
from collections.abc import Iterator

from box import sources
from box.control.text import SIZE
from box.control.text import Slot
from box.control.text import Units
from box.control.text import Written
from box.control.text import lay_out

ERRORS = 0.04
PHI = 0.5
READ_LIMIT = 30000
UNITS = 30
SHIFTS = 17
START = cv.START
SEAM_FLOOR = cv.SEAM_FLOOR
ERROR_KINDS = ("local",)
FOREIGN_DRAWS = ("any",)

Encoder = Callable[[tuple[str, ...], "Place"], Units]


@dataclass(frozen=True)
class PlantSpec:
    """
    How the plant is made. language: the prefix of the period texts (latin, italianmed, oldczech ...); shape: the
    hand whose lines, paragraphs and pages the text takes; size: words of a text written; read_limit: words read
    (the cipher's alphabet and its line ends come from them); min_words: texts with fewer words are left out; phi:
    the share of words with a seam start in front; errors: the share of words with one local error; foreign: the
    share of written units that are foreign; stride: every k-th text.

    Raises:
        ValueError: An error kind other than local, a foreign draw other than any, a share out of [0, 1).
    """

    language: str = "latin"
    shape: str = "hand 2"
    size: int = SIZE
    read_limit: int = READ_LIMIT
    min_words: int = 0
    phi: float = PHI
    errors: float = ERRORS
    error_kind: str = "local"
    foreign: float = 0.0
    foreign_draw: str = "any"
    stride: int = 1

    def __post_init__(self) -> None:
        if self.error_kind not in ERROR_KINDS:
            raise ValueError(f"error kind {self.error_kind!r}: only local errors (a wrong unit, a copying slip, a wrong start); a slipped state makes false hits (canon, the scribe)")
        if self.foreign_draw not in FOREIGN_DRAWS:
            raise ValueError(f"foreign draw {self.foreign_draw!r}: only 'any' (I199: 'avoid' made the check pass by construction)")
        for name in ("errors", "foreign"):
            if not 0 <= getattr(self, name) < 1:
                raise ValueError(f"{name} {getattr(self, name)} out of [0, 1)")
        if not 0 <= self.phi <= 1:
            raise ValueError(f"phi {self.phi} out of [0, 1]")

    def as_dict(self) -> dict:
        return dataclasses.asdict(self)


@dataclass(frozen=True)
class Place:
    """Where the encoder writes: the last unit written before in the line (START at its start), page, paragraph, place in the line."""

    previous: str
    page: str
    paragraph: str
    index: int


@dataclass
class Book:
    """
    What a plant takes from the manuscript: the seam table P(start | last unit) and the commonest units of the
    hands pooled, the words by the last unit of the word before (book words), the units dealt anew (a null), the
    unit bigram (bigram words).
    """

    seam: cv.SeamTable
    units: list[str]
    weights: list[int]
    rows: dict[str, tuple[list[Units], list[int]]]
    overall: tuple[list[Units], list[int]]
    dealt: list[Units]
    follow: dict[str, tuple[list[str], list[int]]]

    @classmethod
    def of(cls, hands: dict[str, Written], rng: random.Random, units: int = UNITS) -> Book:
        """The book of the hands pooled in their order (word_order_operations.BookWords draws the same numbers)."""
        lines = [line for hand in hands.values() for line in hand.lines]
        pooled = cv.Lines(", ".join(hands), lines, [p for hand in hands.values() for p in hand.pages])
        seam = cv.SeamTable.of(pooled)
        counts = Counter(u for w in pooled.tokens() for u in w).most_common(units)
        after: dict[str, Counter] = {}
        for line in lines:
            previous = START
            for w in line:
                after.setdefault(previous, Counter())[w] += 1
                previous = w[-1]
        rows = {last: (list(c), list(c.values())) for last, c in after.items() if sum(c.values()) >= SEAM_FLOOR}
        overall = Counter(pooled.tokens())
        dealt = cv.units_shuffled(pooled, rng).tokens()
        follow: dict[str, Counter] = {}
        for w in pooled.tokens():
            marked = (START, *w, ">")
            for a, b in zip(marked, marked[1:]):
                follow.setdefault(a, Counter())[b] += 1
        return cls(seam, [u for u, _ in counts], [n for _, n in counts], rows, (list(overall), list(overall.values())), dealt, {a: (list(c), list(c.values())) for a, c in follow.items()})

    def draw_after(self, last: str, rng: random.Random) -> Units:
        words, weights = self.rows.get(last, self.overall)
        return rng.choices(words, weights)[0]


class Cipher:
    """
    The fixed parts of one plant W (word_order_operations.Cipher): the substitution letter -> unit, the seam start
    per last unit, and two state tables an encoder may read (a letter and a shift per last unit before).
    """

    def __init__(self, letters: list[str], substitution: dict[str, str], rule: dict[str, Units], first_letter: dict[str, str], shift: dict[str, int]):
        self.letters = letters
        self.substitution = substitution
        self.rule = rule
        self.first_letter = first_letter
        self.shift = shift

    @classmethod
    def of(cls, source: list[tuple[str, ...]], book: Book, rng: random.Random) -> Cipher:
        """
        Raises:
            ValueError: More letters in the text than units in the book.
        """
        letters = sorted({c for t in source for c in t})
        if len(letters) > len(book.units):
            raise ValueError(f"{len(letters)} letters for {len(book.units)} units")
        substitution = dict(zip(letters, rng.sample(book.units, len(letters))))
        ends = Counter(substitution[t[-1]] for t in source)
        row_of = {u: last for (u, _), last in zip(ends.most_common(), book.seam.ranked())}
        row_of[START] = START
        states = [*book.units, START]
        rule = {u: book.seam.draw(row_of.get(u), rng) for u in states}
        first_letter = {u: rng.choice(letters) for u in states}
        shift = {u: rng.randrange(SHIFTS) for u in states}
        return cls(letters, substitution, rule, first_letter, shift)

    def substitute(self, word: tuple[str, ...], place: Place) -> Units:
        return tuple(self.substitution[c] for c in word)


@dataclass
class Plant:
    """One period text planted: its name, the plain words written, their places, the cipher, and plant W (base)."""

    name: str
    plain: list[tuple[str, ...]]
    layout: list[Slot]
    cipher: Cipher
    base: Written


def plants(spec: PlantSpec, book: Book, hands: dict[str, Written], rng: random.Random) -> Iterator[Plant]:
    """
    Plant W of every text of the language (every stride-th in name order), on the shape's lines.

    Raises:
        ValueError: A shape that is not one of the hands.
    """
    if spec.shape not in hands:
        raise ValueError(f"shape {spec.shape!r}: one of {', '.join(hands)}")

    shape = hands[spec.shape]
    for text in sources.corpora.texts(spec.language)[:: spec.stride]:
        words = plain_words(text.name, spec.language, spec.read_limit)
        source = [tuple(w) for w in words]
        if len(source[: spec.size]) < spec.min_words:
            continue

        cipher = Cipher.of(source, book, rng)
        plain = source[: spec.size]
        layout = lay_out(len(plain), shape)
        yield Plant(text.name, plain, layout, cipher, write(plain, layout, cipher.substitute, cipher, book, spec, rng))


def plain_words(name: str, language: str, limit: int) -> list[str]:
    """
    The first `limit` words of one period text (box.sources.corpora, tokenizer model: lower case, no diacritics),
    lower case again after the diacritics went: a compatibility sign decomposes to capitals (one TRADE MARK SIGN in
    latin_bernard_gordon_de_crisi gives TM), as cipher_units_slots.read_words lowers them too.
    """
    out: list[str] = []
    for line in sources.corpora.words(language, tokenizer="model", only=name):
        out += [w.lower() for w in line]
        if len(out) >= limit:
            return out[:limit]
    return out


def write(plain: list[tuple[str, ...]], layout: list[Slot], encode: Encoder, cipher: Cipher, book: Book, spec: PlantSpec, rng: random.Random, name: str = "plant") -> Written:
    """
    The plain words written in order on the layout: the encoder's units, the seam start in front by the cipher's
    rule in a share phi, one local error in a share `errors` of the words, foreign units in a share F.
    """
    lines, pages, paragraphs = [], [], []
    for slot in layout:
        previous = START
        line = []
        for k, token in enumerate(plain[slot.at : slot.at + slot.length]):
            core = encode(token, Place(previous, slot.page, slot.paragraph, k))
            start = cipher.rule[previous] if rng.random() < spec.phi else ()
            word = scribe(start, core, book, spec, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return Written(name, lines, pages, paragraphs)


def scribe(start: Units, core: Units, book: Book, spec: PlantSpec, rng: random.Random) -> Units:
    """One word as the scribe writes it: one local error in a share `errors` of the words, then foreign units."""
    roll = rng.random()
    if roll < spec.errors / 3:
        k = rng.randrange(len(core))
        core = core[:k] + (rng.choice(book.units),) + core[k + 1 :]
    elif roll < 2 * spec.errors / 3 and len(core) > 1:
        k = rng.randrange(len(core))
        core = core[:k] + core[k + 1 :]
    elif roll < spec.errors:
        start = book.seam.draw_overall(rng)
    if spec.foreign:
        core = with_foreign(core, book, spec.foreign, rng)
    return start + core


def with_foreign(core: Units, book: Book, share: float, rng: random.Random) -> Units:
    """Before every unit, foreign units of the book as they fall while a draw stays under the share: F of the output is foreign."""
    out: list[str] = []
    for unit in core:
        while rng.random() < share:
            out.append(rng.choices(book.units, book.weights)[0])
        out.append(unit)
    return tuple(out)
