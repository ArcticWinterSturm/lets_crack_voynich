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
          first one each way is the neighbour on that side.
Kinds     what is copied out of an item: "whole"; "head" from its start to the spoke, "tail" from the spoke to its
          end, measured "row" (as many signs as the count on the row, at least one), "with" (up to and with the
          sign under the spoke) or "without" (that sign left out; nothing left = no piece). The outer part has
          "sign" besides: the sign of the row itself, the letter as written. "none": nothing from that part.
Shape     an outer kind, an inner kind and the inner ring (3, 4, or 0 = either): the word is the outer piece
          followed by the inner piece. A place whose shape lacks a piece writes no word.
Table     for a standing and a shape, per place the words it writes. write(letter, quarter): the cipher.
          read(word): the letters whose places write the word; one letter = read, more = ambiguous, none =
          the cipher cannot write the word. A word and a piece compare as the EVA they spell.
Wheel     the rings as data: drawn() from box.wheel.cut, dealt(seed) the null `matched` of
          box.wheel.dealt_items (rings 1, 3 and 4, an item only onto the place of an item of as many signs, the
          items with a mark stay), so many wheels live in one process and nothing is installed.
Merged    nothing: `ch` and `sh` are signs of the wheel, a bench with a tall sign is on no ring, numbered signs
          are written `@170;` and no word of the manuscript has them.
"""

from __future__ import annotations

import random
import functools
import itertools
from dataclasses import dataclass

import numpy as np

from box.wheel import cut
from box.wheel import dealt_items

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


def shapes() -> list[Shape]:
    """Every shape: 9 outer kinds by (nothing, or 7 inner kinds on ring 3, ring 4 or either), less the empty one."""
    inner = [(NONE, EITHER)] + [(kind, ring) for ring in (*INNER_RINGS, EITHER) for kind in INNER_KINDS if kind != NONE]
    return [Shape(outer, kind, ring) for outer in OUTER_KINDS for kind, ring in inner if (outer, kind) != (NONE, NONE)]


@dataclass(frozen=True)
class Lying:
    """
    What a spoke meets on a ring (module, Lying): the place of the item on its ring, its signs, the index of the
    sign under the spoke, the two counts on the row, and how many items off the spoke the item lies (0 on it).
    """

    ring: int
    item: int
    signs: Signs
    under: int
    row_before: int
    row_after: int
    off: int = 0

    def piece(self, kind: str) -> str | None:
        """
        The piece of a kind as the EVA it spells; None where the kind leaves nothing.

        Raises:
            ValueError: An unknown kind.
        """
        if kind == WHOLE:
            return "".join(self.signs)
        if kind not in CUTS:
            raise ValueError(f"a piece of an item is {WHOLE} or one of {CUTS}, not {kind!r}")

        side, measure = kind.split(".")
        if measure == "row":
            cut_signs = (
                self.signs[: max(1, self.row_before)] if side == "head" else self.signs[-max(1, self.row_after) :]
            )
        elif measure == "with":
            cut_signs = self.signs[: self.under + 1] if side == "head" else self.signs[self.under :]
        else:
            cut_signs = self.signs[: self.under] if side == "head" else self.signs[self.under + 1 :]
        return "".join(cut_signs) or None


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

    def table(self, shape: Shape) -> Table:
        return Table(tuple(self.words_at(place, shape) for place in range(PLACES)))

    def words_at(self, place: int, shape: Shape) -> frozenset[str]:
        return frozenset(word for word, _, _ in self.ways_at(place, shape))

    def ways_at(self, place: int, shape: Shape) -> list[tuple[str, Lying | None, Lying | None]]:
        """Every word a place writes with the item of ring 1 and the item of ring 3 or 4 it is copied from."""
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
                if (piece := lying.piece(shape.inner))
            ]
        return [
            (first + second, above, below) for (first, above), (second, below) in itertools.product(firsts, seconds)
        ]

    def on_spoke(self, place: int) -> dict[int, Lying | None]:
        """Per ring (1, 3, 4) the item the spoke of a place lies on, None in a gap."""
        met = {OUTER_RING: self.outer[place]} | {ring: self.inner[ring][place] for ring in INNER_RINGS}
        return {ring: next((lying for lying in found if lying.off == 0), None) for ring, found in met.items()}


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

    @classmethod
    def drawn(cls) -> Discs:
        return cls({ring: cut.ring_atoms(ring, cut.SIGN) for ring in cut.ROUND_RINGS})

    @classmethod
    def dealt(cls, seed: int) -> Discs:
        """The null `matched`: the items of rings 1, 3 and 4 dealt among the places of items of as many signs."""
        rings = {ring: cut.items(ring) for ring in dealt_items.DEALT_RINGS}
        dealt = dealt_items.dealt_rings(rings, random.Random(seed), matched=True)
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

    def standing(self, turn: int, dial: str = "drawn", reach: int = 0) -> Standing:
        """
        The wheel with the dial of the inner disc on the place `turn` of the row.

        Raises:
            ValueError: A turn outside 0..67 or a negative reach.
        """
        if not 0 <= turn < PLACES or reach < 0:
            raise ValueError(
                f"a turn is a place of the row 0..{PLACES - 1} and a reach is not negative: {turn!r}, {reach!r}"
            )

        degrees = float((self.place_angles[turn] - self.dial_angle(dial)) % 360)
        outer = self.met(OUTER_RING, 0.0, reach)
        inner = {ring: self.met(ring, degrees, reach) for ring in INNER_RINGS}
        return Standing(turn, dial, reach, degrees, self.row, outer, inner)

    def met(self, ring: int, degrees: float, reach: int) -> tuple[tuple[Lying, ...], ...]:
        """Per place of the row what its spoke meets on a ring whose disc is turned by `degrees`."""
        spokes = (self.place_angles - degrees) % 360
        crossed = cut.cross_many(self.layouts[ring], spokes)
        count = len(self.atoms[ring])
        out = []
        for place in range(PLACES):
            on, left, right = int(crossed.item[place]), int(crossed.left[place]), int(crossed.right[place])
            found = [] if on == cut.GAP else [self.lying(ring, on, 0, spokes, place)]
            for step in range(1, reach + 1):
                before = (left - step + (on == cut.GAP)) % count
                after = (right + step - (on == cut.GAP)) % count
                found.append(self.lying(ring, before, -step, spokes, place))
                found.append(self.lying(ring, after, step, spokes, place))
            out.append(tuple(found))
        return tuple(out)

    def lying(self, ring: int, item: int, off: int, spokes: np.ndarray, place: int) -> Lying:
        span = self.atoms[ring][item]
        start = span[0].start
        width = (span[-1].end - start) % 360
        if off == 0:
            at = float((spokes[place] - start) % 360)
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
        return Lying(ring, item, tuple(atom.text for atom in span), under, row_before, row_after, off)
