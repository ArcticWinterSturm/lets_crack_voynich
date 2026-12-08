"""
The wheel of f57v as two discs read along the spokes of the row: the outer part (rings 1 and 2) stands, the inner
disc (rings 3 and 4) is turned against it and left standing for a stretch of text. A letter of the message is found
on the row of seventeen (ring 2, four times round) and what lies on that spoke is copied: a piece of the item of ring
1 above the sign and a piece of the item of ring 3 or 4 below it. The cipher and its reader, both from one table.

The hypothesis is the outside reader's of 4 and 5 Dec 2026 (remotefox/remotefox_otoceni_a_uprava.md), none of
RemoteFox's words but "mno pokud hlavni cast zpravy vybira zaklad slova tak je to rotace na disku ne?" (4 Dec 2026).
Everything below that is not that sentence is an axis.

Place     one of the 68 signs of the row, from the `o` on the line of the beginning (place 0) clockwise;
          place % 17 is the letter (the sign of the row), place // 17 the quarter. The spoke of a place is the line
          from the centre through the middle of its sign.
Turn      the inner disc is SET ON A SIGN, never on degrees (RemoteFox 10 Nov 2026: "určitě se nenastavují na uhel,
          ale na znak"): its dial lies on the middle of the sign of the row at place `turn` (0..67). Axis `dial`:
          "drawn" = the point of the disc that lies under the first `o` as the wheel is drawn (turn 0 is the
          drawing), "v3" and "v4" = the bare `v` of ring 3 and of ring 4.
Lying     what a spoke meets on a ring: the item, the sign of it under the spoke (between two signs the one whose
          middle is nearer) and two counts made on the row, which a copy of the wheel keeps where it does not keep
          a line inside an item (RemoteFox 24 Nov 2026: "takze se nejspis nekraji niti, ale pocitanim pismen"):
          how many signs of the row lie over (under) the item up to the spoke, its own among them, and how many
          from the spoke to the item's end. A spoke in a gap between two items meets nothing.
Nest      axis `reach` (the outside reader's "nests" of about three neighbouring items by the pointer, the stem
          taken in both directions): the items up to `reach` items before and after the one on the spoke are met
          too, each as if the spoke lay on its near edge sign (as box.wheel.dialing's Nearest); from a gap the
          first one each way is the neighbour on that side. Axis `count`, what the count on the row is for
          such a neighbour: "item" = the spoke on its near edge, so the far piece counts every sign of the row
          over the whole item (the nest of 7 Dec 2026: `qok` of qokar is then cut by a spoke that does not touch
          qokar), "edge" = the neighbour counts as one sign of the row on either side (its edge sign alone).
          Axis `nest`: the neighbours are met on "both" parts, on the "outer" ring only or on the "inner" disc
          only.
Slack     axis `slack`, instead of a jump by a whole item: the wheel is four redrawn rings and a spoke is true to
          about half a place of the row, so the spoke of a place is also taken `slack` of the way to the middle
          of the sign before and of the sign after (0.5 = half a place each way), on every ring by itself; what
          it meets there and is not met by the spoke itself is met too (`slid` = -slack or +slack). `nest` says
          on which part.
Kinds     what is copied out of an item: "whole"; "head" from its start to the spoke, "tail" from the spoke to its
          end, measured "row" (as many signs as the count on the row, at least one), "with" (up to and with the
          sign under the spoke) or "without" (that sign left out; nothing left = no piece). The outer part has
          "sign" besides: the sign of the row itself, the letter as written. "none": nothing from that part.
Shape     an outer kind, an inner kind and the inner ring (3, 4, or 0 = either): the word is the outer piece
          followed by the inner piece. A place whose shape lacks a piece writes no word.
Skip      a step of the copy that leaves signs of the INNER piece out (the builder's reading of RemoteFox 8 Nov 2026:
          "pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky. pokud ne, tak opisujes pravou
          cast. pokud jo, tak vynechas znak"; which sign, and that it is the `o` of oteeody, is an axis and not his
          words). `what`: "under" the sign of the item under the spoke, "first" the first sign of the piece, "o"
          every `o` of the piece, "beak" the signs of the piece that lie under the middle of a `v` of another ring
          as the discs stand, "row" the signs of the piece equal to the sign of the row on the spoke. A sign that
          is not in the piece is not left out (the piece is copied as it is); a piece with nothing left is no
          piece. `when`: "always", or by the state of the wheel: "on1", "on3", "on4" when the spoke lies on an
          item of that ring, "off1", "off3", "off4" when it lies in a gap of it. A stretch that leaves out or
          does not (a setting of the stretch) is two tables, with "always" and without a skip.
Table     for a standing and a shape, per place the words it writes. write(letter, quarter): the cipher.
          read(word): the letters whose places write the word; one letter = read, more = ambiguous, none =
          the cipher cannot write the word. A word and a piece compare as the EVA they spell.
Wheel     the rings as data: drawn() from box.wheel.cut, dealt(seed) the null `matched` of
          box.wheel.dealt_items (rings 1, 3 and 4, an item only onto the place of an item of as many signs, the
          items with a mark stay), so many wheels live in one process and nothing is installed. That null leaves
          an item alone where no other has as many signs (oteeody, the one item of seven signs on ring 4, never
          moves): dealt(seed, matched=False) deals within a ring whatever the length (an item laid over a longer
          or shorter arc, its signs stretched or shrunk), dealt(seed, slip=True) deals matched and then slips
          ring 4 as a whole against ring 3 by a random angle (every item of ring 4 moves, its width kept).
Merged    nothing: `ch` and `sh` are signs of the wheel, a bench with a tall sign is on no ring, numbered signs
          are written `@170;` and no word of the manuscript has them.
"""

from __future__ import annotations

import random
import functools
import itertools
import dataclasses
from dataclasses import dataclass

import numpy as np

from box.wheel import cut, dealt_items

OUTER_RING = 1
ROW_RING = 2
INNER_RINGS = (3, 4)
EITHER = 0
PLACES = 68
LETTERS = 17
QUARTERS = PLACES // LETTERS
NONE = "none"
SIGN = "sign"
WHOLE = "whole"
CUTS = tuple(f"{side}.{measure}" for side in ("head", "tail") for measure in ("row", "with", "without"))
OUTER_KINDS = (NONE, SIGN, WHOLE, *CUTS)
INNER_KINDS = (NONE, WHOLE, *CUTS)
DIALS = ("drawn", "v3", "v4")
DIAL_RING = {"v3": 3, "v4": 4}
BEAK = ("v",)
BEAK_RINGS = (OUTER_RING, ROW_RING, *INNER_RINGS)
SLIPPED_RING = 4
ALWAYS = "always"
BOTH = "both"
OUTER = "outer"
INNER = "inner"
NESTS = (BOTH, OUTER, INNER)
ITEM = "item"
EDGE = "edge"
COUNTS = (ITEM, EDGE)
SKIPPED = ("under", "first", "o", "beak", "row")
STATES = tuple(f"{lies}{ring}" for lies in ("on", "off") for ring in (OUTER_RING, *INNER_RINGS))
WHENS = (ALWAYS, *STATES)
ROW_SLACK = 1e-6
Signs = tuple[str, ...]
Rings = dict[int, tuple[Signs, ...]]


@dataclass(frozen=True)
class Shape:
    """What is copied from a spoke (module, Shape): the outer kind, the inner kind and the inner ring (0 either)."""

    outer: str
    inner: str
    ring: int = EITHER

    def __post_init__(self) -> None:
        if self.outer not in OUTER_KINDS or self.inner not in INNER_KINDS:
            raise ValueError(
                f"a shape is an outer kind of {OUTER_KINDS} and an inner kind of {INNER_KINDS}, not {self.outer!r} and {self.inner!r}"
            )
        if self.outer == NONE and self.inner == NONE:
            raise ValueError("a shape copies something from at least one part of the wheel")
        if self.ring not in (EITHER, *INNER_RINGS):
            raise ValueError(f"the inner ring is 3, 4 or 0 for either, not {self.ring!r}")

    def __str__(self) -> str:
        inner = self.inner if self.inner == NONE else f"{self.inner} r{self.ring or '3|4'}"
        return f"{self.outer} + {inner}"

    def inner_rings(self) -> tuple[int, ...]:
        return INNER_RINGS if self.ring == EITHER else (self.ring,)


@dataclass(frozen=True)
class Skip:
    """The step that leaves signs of the inner piece out (module, Skip): which signs and when."""

    what: str
    when: str = ALWAYS

    def __post_init__(self) -> None:
        if self.what not in SKIPPED or self.when not in WHENS:
            raise ValueError(f"a skip leaves out one of {SKIPPED} when one of {WHENS}, not {self.what!r} {self.when!r}")

    def __str__(self) -> str:
        return f"skip {self.what} {self.when}"

    def holds(self, on_spoke: dict[int, Lying | None]) -> bool:
        """Whether the step is taken on a spoke that lies on these items (None = a gap of the ring)."""
        if self.when == ALWAYS:
            return True
        return (on_spoke[int(self.when[-1])] is not None) == self.when.startswith("on")


def skips() -> list[Skip]:
    return [Skip(what, when) for what in SKIPPED for when in WHENS]


def shapes() -> list[Shape]:
    """Every shape: 9 outer kinds by (nothing, or 7 inner kinds on ring 3, ring 4 or either), less the empty one."""
    inner = [(NONE, EITHER)] + [(kind, ring) for ring in (*INNER_RINGS, EITHER) for kind in INNER_KINDS if kind != NONE]
    return [Shape(outer, kind, ring) for outer in OUTER_KINDS for kind, ring in inner if (outer, kind) != (NONE, NONE)]


@dataclass(frozen=True)
class Lying:
    """
    What a spoke meets on a ring (module, Lying): the place of the item on its ring, its signs, the index of the
    sign under the spoke, the two counts on the row, how many items off the spoke the item lies (0 on it), the
    indices of its signs that lie under the middle of a `v` of another ring as the discs stand, and by how much of
    a place of the row the spoke was slid to meet it so (module, Slack).
    """

    ring: int
    item: int
    signs: Signs
    under: int
    row_before: int
    row_after: int
    off: int = 0
    beaked: tuple[int, ...] = ()
    slid: float = 0.0

    @property
    def on_spoke(self) -> bool:
        """Met by the spoke itself, not as a neighbour of a nest and not by a slid spoke."""
        return self.off == 0 and self.slid == 0.0

    def span(self, kind: str) -> range:
        """
        The indices of the signs a kind copies.

        Raises:
            ValueError: An unknown kind.
        """
        count = len(self.signs)
        if kind == WHOLE:
            return range(count)
        if kind not in CUTS:
            raise ValueError(f"a piece of an item is {WHOLE} or one of {CUTS}, not {kind!r}")

        side, measure = kind.split(".")
        if measure == "row":
            return (
                range(min(count, max(1, self.row_before)))
                if side == "head"
                else range(max(0, count - max(1, self.row_after)), count)
            )
        if measure == "with":
            return range(self.under + 1) if side == "head" else range(self.under, count)
        return range(self.under) if side == "head" else range(self.under + 1, count)

    def left_out(self, kind: str, what: str, row_sign: str) -> frozenset[int]:
        """
        The indices of the signs of the piece that a skip leaves out (module, Skip).

        Raises:
            ValueError: An unknown kind of piece or of skip.
        """
        span = self.span(kind)
        if what == "under":
            found = [self.under]
        elif what == "first":
            found = list(span[:1])
        elif what == "o":
            found = [index for index in span if self.signs[index] == "o"]
        elif what == "beak":
            found = list(self.beaked)
        elif what == "row":
            found = [index for index in span if self.signs[index] == row_sign]
        else:
            raise ValueError(f"a skip leaves out one of {SKIPPED}, not {what!r}")
        return frozenset(found) & frozenset(span)

    def piece(self, kind: str, skipped: str | None = None, row_sign: str = "") -> str | None:
        """
        The piece of a kind as the EVA it spells, less what a skip leaves out; None where nothing is left.

        Raises:
            ValueError: An unknown kind of piece or of skip.
        """
        span = self.span(kind)
        if skipped is None:
            return "".join(self.signs[index] for index in span) or None

        gone = self.left_out(kind, skipped, row_sign)
        return "".join(self.signs[index] for index in span if index not in gone) or None


@dataclass(frozen=True)
class Table:
    """The cipher of one standing and shape: per place of the row the words it writes (module, Table)."""

    words: tuple[frozenset[str], ...]

    def write(self, letter: int, quarter: int) -> frozenset[str]:
        """The words that write a letter (0..16) found in a quarter (0..3) of the row."""
        return self.words[quarter * LETTERS + letter]

    def places(self, word: str) -> tuple[int, ...]:
        return tuple(place for place, written in enumerate(self.words) if word in written)

    def read(self, word: str) -> frozenset[int]:
        """The letters a word may stand for: one = read, several = ambiguous, none = not a word of this cipher."""
        return frozenset(place % LETTERS for place in self.places(word))

    @functools.cached_property
    def letters_of(self) -> dict[str, frozenset[int]]:
        """read() of every word of the table at once."""
        found: dict[str, set[int]] = {}
        for place, written in enumerate(self.words):
            for word in written:
                found.setdefault(word, set()).add(place % LETTERS)
        return {word: frozenset(letters) for word, letters in found.items()}

    def vocabulary(self) -> frozenset[str]:
        return frozenset(self.letters_of)

    def ambiguous(self) -> frozenset[str]:
        """The words written at places of more than one letter."""
        return frozenset(word for word, letters in self.letters_of.items() if len(letters) > 1)

    def writable(self) -> frozenset[int]:
        """The letters with at least one word."""
        return frozenset(place % LETTERS for place, written in enumerate(self.words) if written)


@dataclass(frozen=True)
class Standing:
    """
    The wheel with its inner disc set (module, Turn): per place of the row its sign and what its spoke meets on
    ring 1 and on rings 3 and 4.
    """

    turn: int
    dial: str
    reach: int
    degrees: float
    row: tuple[str, ...]
    outer: tuple[tuple[Lying, ...], ...]
    inner: dict[int, tuple[tuple[Lying, ...], ...]]

    def table(self, shape: Shape, skip: Skip | None = None) -> Table:
        return Table(tuple(self.words_at(place, shape, skip) for place in range(PLACES)))

    def words_at(self, place: int, shape: Shape, skip: Skip | None = None) -> frozenset[str]:
        return frozenset(word for word, _, _ in self.ways_at(place, shape, skip))

    def ways_at(
        self, place: int, shape: Shape, skip: Skip | None = None
    ) -> list[tuple[str, Lying | None, Lying | None]]:
        """
        Every word a place writes with the item of ring 1 and the item of ring 3 or 4 it is copied from; with a
        skip that holds on the spoke of the place, the inner piece less what the skip leaves out.
        """
        skipped = skip.what if skip is not None and skip.holds(self.on_spoke(place)) else None
        if shape.outer in (NONE, SIGN):
            firsts = [("" if shape.outer == NONE else self.row[place], None)]
        else:
            firsts = [(piece, lying) for lying in self.outer[place] if (piece := lying.piece(shape.outer))]
        if shape.inner == NONE:
            seconds = [("", None)]
        else:
            seconds = [
                (piece, lying)
                for ring in shape.inner_rings()
                for lying in self.inner[ring][place]
                if (piece := lying.piece(shape.inner, skipped, self.row[place]))
            ]
        return [
            (first + second, above, below) for (first, above), (second, below) in itertools.product(firsts, seconds)
        ]

    def on_spoke(self, place: int) -> dict[int, Lying | None]:
        """Per ring (1, 3, 4) the item the spoke of a place lies on, None in a gap."""
        met = {OUTER_RING: self.outer[place]} | {ring: self.inner[ring][place] for ring in INNER_RINGS}
        return {ring: next((lying for lying in found if lying.on_spoke), None) for ring, found in met.items()}


class Discs:
    """The rings of a wheel as data (module, Wheel): the atoms of every item of rings 1 to 4."""

    def __init__(self, atoms: dict[int, tuple[tuple[cut.Atom, ...], ...]]) -> None:
        self.atoms = atoms
        self.layouts = {ring: cut.layout_of(spans) for ring, spans in atoms.items()}
        row = [atom for span in atoms[ROW_RING] for atom in span]
        if len(row) != PLACES:
            raise ValueError(f"the row has {len(row)} signs, not {PLACES}")
        self.row = tuple(atom.text for atom in row)
        self.place_angles = np.array([atom.middle for atom in row])
        self.beaks = {
            ring: np.array([atom.middle for span in atoms[ring] for atom in span if atom.text in BEAK])
            for ring in BEAK_RINGS
        }

    @classmethod
    def drawn(cls) -> Discs:
        return cls({ring: cut.ring_atoms(ring, cut.SIGN) for ring in cut.ROUND_RINGS})

    @classmethod
    def dealt(cls, seed: int, matched: bool = True, slip: bool = False) -> Discs:
        """
        A null wheel (module, Wheel): the items of rings 1, 3 and 4 dealt within their ring, among the places of
        items of as many signs (`matched`) or of any; with `slip` ring 4 is then slipped as a whole by a random
        angle.
        """
        rng = random.Random(seed)
        rings = {ring: cut.items(ring) for ring in dealt_items.DEALT_RINGS}
        dealt = dealt_items.dealt_rings(rings, rng, matched=matched)
        if slip:
            by = rng.uniform(0.0, 360.0)
            dealt[SLIPPED_RING] = tuple(slipped(item, by) for item in dealt[SLIPPED_RING])
        atoms = {ring: tuple(cut.atoms_of(item, cut.SIGN) for item in items) for ring, items in dealt.items()}
        return cls(atoms | {ROW_RING: cut.ring_atoms(ROW_RING, cut.SIGN)})

    def items(self, ring: int) -> tuple[Signs, ...]:
        return tuple(tuple(atom.text for atom in span) for span in self.atoms[ring])

    def dial_angle(self, dial: str) -> float:
        """
        The drawn angle of the dial of the inner disc (module, Turn).

        Raises:
            ValueError: An unknown dial, or a ring without a bare `v`.
        """
        if dial == "drawn":
            return float(self.place_angles[0])
        if dial not in DIAL_RING:
            raise ValueError(f"a dial is one of {DIALS}, not {dial!r}")

        beaks = [span[0] for span in self.atoms[DIAL_RING[dial]] if tuple(atom.text for atom in span) == BEAK]
        if len(beaks) != 1:
            raise ValueError(f"ring {DIAL_RING[dial]} has {len(beaks)} bare v, a dial needs one")
        return beaks[0].middle

    def standing(
        self, turn: int, dial: str = "drawn", reach: int = 0, slack: float = 0.0, nest: str = BOTH, count: str = ITEM
    ) -> Standing:
        """
        The wheel with the dial of the inner disc on the place `turn` of the row (module: Turn, Nest, Slack).

        Raises:
            ValueError: A turn outside 0..67, a negative reach, a slack outside 0..0.5, an unknown nest or count.
        """
        if not 0 <= turn < PLACES or reach < 0 or not 0.0 <= slack <= 0.5:
            raise ValueError(
                f"a turn is a place of the row 0..{PLACES - 1}, a reach is not negative, a slack is 0 to 0.5: {turn!r}, {reach!r}, {slack!r}"
            )
        if nest not in NESTS or count not in COUNTS:
            raise ValueError(f"a nest is one of {NESTS} and a count one of {COUNTS}, not {nest!r} and {count!r}")

        degrees = float((self.place_angles[turn] - self.dial_angle(dial)) % 360)
        wide = {OUTER: nest != INNER, INNER: nest != OUTER}
        outer = self.met(
            OUTER_RING, 0.0, reach * wide[OUTER], self.beaks_over(OUTER_RING, degrees), slack * wide[OUTER], count
        )
        inner = {
            ring: self.met(
                ring, degrees, reach * wide[INNER], self.beaks_over(ring, degrees), slack * wide[INNER], count
            )
            for ring in INNER_RINGS
        }
        return Standing(turn, dial, reach, degrees, self.row, outer, inner)

    def beaks_over(self, ring: int, degrees: float) -> np.ndarray:
        """
        The middles of the `v` of the other rings in the drawn frame of a ring, the inner disc turned by `degrees`.
        """
        turned = {beak: degrees if beak in INNER_RINGS else 0.0 for beak in BEAK_RINGS}
        found = [self.beaks[beak] + turned[beak] - turned[ring] for beak in BEAK_RINGS if beak != ring]
        return np.concatenate(found) % 360

    def met(
        self,
        ring: int,
        degrees: float,
        reach: int,
        beaks: np.ndarray | None = None,
        slack: float = 0.0,
        count: str = ITEM,
    ) -> tuple[tuple[Lying, ...], ...]:
        """
        Per place of the row what its spoke meets on a ring whose disc is turned by `degrees`; `beaks` are the
        middles of the `v` of the other rings in the drawn frame of this ring. With a reach the neighbouring
        items too, with a slack what the spoke meets slid towards the signs beside it (module: Nest, Slack).
        """
        beaks = np.array([]) if beaks is None else beaks
        spokes = (self.place_angles - degrees) % 360
        crossed = cut.cross_many(self.layouts[ring], spokes)
        items = len(self.atoms[ring])
        out = []
        for place in range(PLACES):
            on, left, right = int(crossed.item[place]), int(crossed.left[place]), int(crossed.right[place])
            found = [] if on == cut.GAP else [self.lying(ring, on, 0, spokes, float(spokes[place]), beaks)]
            for step in range(1, reach + 1):
                before = (left - step + (on == cut.GAP)) % items
                after = (right + step - (on == cut.GAP)) % items
                found.append(self.lying(ring, before, -step, spokes, float(spokes[place]), beaks, count))
                found.append(self.lying(ring, after, step, spokes, float(spokes[place]), beaks, count))
            out.append(found)
        if slack:
            self.add_slid(ring, spokes, beaks, slack, out)
        return tuple(tuple(found) for found in out)

    def add_slid(self, ring: int, spokes: np.ndarray, beaks: np.ndarray, slack: float, out: list[list[Lying]]) -> None:
        """What every spoke meets when slid by `slack` of the way to the sign before and after, where it is new."""
        for side in (-1, 1):
            beside = np.roll(spokes, -side)
            slid = (spokes + slack * ((beside - spokes + 180) % 360 - 180)) % 360
            crossed = cut.cross_many(self.layouts[ring], slid)
            for place in range(PLACES):
                if int(crossed.item[place]) == cut.GAP:
                    continue
                lying = self.lying(ring, int(crossed.item[place]), 0, spokes, float(slid[place]), beaks)
                known = {(known.item, known.under, known.row_before, known.row_after) for known in out[place]}
                if (lying.item, lying.under, lying.row_before, lying.row_after) not in known:
                    out[place].append(dataclasses.replace(lying, slid=side * slack))

    def lying(
        self, ring: int, item: int, off: int, spokes: np.ndarray, spoke: float, beaks: np.ndarray, count: str = ITEM
    ) -> Lying:
        """
        An item as a spoke at the angle `spoke` (in the drawn frame of the ring) meets it; `spokes` are the spokes
        of the row, which the counts are made on. off 0: the spoke lies on the item.
        """
        span = self.atoms[ring][item]
        start = span[0].start
        width = (span[-1].end - start) % 360
        if off == 0:
            at = float((spoke - start) % 360)
        else:
            at = 0.0 if off > 0 else width

        lows = np.array([(atom.start - start) % 360 for atom in span])
        highs = lows + np.array([(atom.end - atom.start) % 360 for atom in span])
        through = np.flatnonzero((lows <= at) & (at < highs))
        under = int(through[0]) if len(through) else int(np.argmin(np.abs((lows + highs) / 2 - at)))
        over = (spokes - start) % 360
        over = over[over <= width]
        row_before = int((over <= at + ROW_SLACK).sum())
        row_after = int((over >= at - ROW_SLACK).sum())
        if off != 0 and count == EDGE:
            row_before = row_after = 1
        marks = (beaks - start) % 360
        beaked = tuple(
            int(index) for index in np.flatnonzero(((lows[:, None] <= marks) & (marks < highs[:, None])).any(1))
        )
        return Lying(ring, item, tuple(atom.text for atom in span), under, row_before, row_after, off, beaked)


def slipped(item, degrees: float):
    """An item of box.sources.wheel with its glyphs and units moved round its ring by `degrees`."""

    def moved(angle: float) -> float:
        return (angle + degrees) % 360

    glyphs = tuple(dataclasses.replace(glyph, start=moved(glyph.start), end=moved(glyph.end)) for glyph in item.glyphs)
    units = tuple(dataclasses.replace(unit, start=moved(unit.start), end=moved(unit.end)) for unit in item.units)
    return dataclasses.replace(item, glyphs=glyphs, units=units)
