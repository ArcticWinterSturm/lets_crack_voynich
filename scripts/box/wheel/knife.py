"""
A sign of the wheel as the knife: what a mark on one disc cuts out of a ring on another disc, and at which mutual
turn of the two discs. No thread.

RemoteFox 10 Nov 2026: "mozna zadna nit neni ... mozna jak rotujes tak mas na necem zobacek a uriznes nejakou cast
podle toho kde je zobacek?"; "to nemusi byt zobacek. treba je to pismeno co oznacujeme jako "x", nebo 169v; zadani
neni jestli tam sedi zobacek, ale jestli tam sedi neco."

Marker    a sign of an item of a ring taken as a mark: a line from the centre through a point of the sign's arc
          (the middle by default), fixed to the disc of its ring. A sign, not an item: the beak of vo and vs is
          their v. SPECIAL are the signs the text never writes and the beaks (v, x, 169v, 170, 171, 171', 172);
          any sign can be a marker.
Knife     a marker and the ring it cuts, on another disc (on its own disc a marker lies on one place for ever).
Lead      how far the disc of the cut ring stands turned ahead of the marker's disc, clockwise, in degrees:
          Wheel.turn(ring) - Wheel.turn(marker.ring). Everything a knife cuts depends on the lead alone, so reach()
          gives, for every piece, the arcs of the lead at which the knife cuts it out. What is cut and how the sign
          under the line is treated is box.wheel.cut (cut.where under a cut.Rule); nothing is computed here again.
Program   the parts of a word in order, each a knife and the kind of piece it takes (whole, before or after the
          line). writes() gives the turns of the inner disc at which a wheel of two discs writes a word by them.
          A wheel of three discs has two free turns and is not solved here yet.
"""

from __future__ import annotations

import functools
import itertools
from dataclasses import dataclass

from box.wheel import cut
from box.wheel import disc
from box.wheel import arcs
from box.wheel.arcs import Arc

SPECIAL = ("v", "x", "@169;v", "@170;", "@171;", "@1171;", "@172;")
KINDS = (cut.WHOLE, cut.BEFORE, cut.AFTER)
MIDDLE = 0.5
Letters = tuple[str, ...]


def markers(texts: tuple[str, ...] | None = SPECIAL, rings: tuple[int, ...] = cut.ROUND_RINGS, point: float = MIDDLE) -> tuple[Marker, ...]:
    """
    The signs of the rings whose text is one of `texts` (None: every sign) as markers, the line through `point` of
    the sign's arc (0 its start, 1 its end).

    Raises:
        ValueError: A point outside 0 to 1.
    """
    if not 0 <= point <= 1:
        raise ValueError(f"the point of a marker is a fraction of its arc from 0 to 1, not {point!r}")

    out = []
    for ring in rings:
        for place, signs in enumerate(cut.ring_atoms(ring, cut.SIGN)):
            for index, sign in enumerate(signs):
                if texts is None or sign.text in texts:
                    angle = (sign.start + point * ((sign.end - sign.start) % 360)) % 360
                    out.append(Marker(ring, place, index, sign.text, "".join(one.text for one in signs), angle))
    return tuple(out)


def knives(layout: str, marks: tuple[Marker, ...], rings: tuple[int, ...] = cut.ROUND_RINGS) -> tuple[Knife, ...]:
    """Every marker with every ring of another disc of the layout."""
    of = disc_of(layout)
    return tuple(Knife(marker, ring) for marker in marks for ring in rings if of[ring] != of[marker.ring])


def line(wheel: disc.Wheel, marker: Marker) -> float:
    """Where the marker's line lies on the wheel as it stands."""
    return (marker.angle + wheel.turn(marker.ring)) % 360


def under(wheel: disc.Wheel, knife: Knife, atom: str) -> cut.Crossing:
    """What the knife's line crosses on its ring as the wheel stands (the fact; cut.pieces under a rule cuts it)."""
    (crossing,) = cut.cross(knife.ring, wheel.frame(knife.ring, line(wheel, knife.marker)), atom)
    return crossing


def lead(wheel: disc.Wheel, knife: Knife) -> float:
    """How far the disc of the knife's ring stands turned ahead of the marker's disc."""
    return (wheel.turn(knife.ring) - wheel.turn(knife.marker.ring)) % 360


@functools.cache
def reach(knife: Knife, rule: cut.Rule) -> dict[tuple[Letters, str], tuple[Arc, ...]]:
    """
    For every piece the knife can cut out of its ring (its atoms' texts and its kind: whole, before, after), the
    arcs of the lead at which it does. The line lies on the ring at the drawn angle marker.angle - lead, so an arc
    [low, high) of the line (cut.where) is the arc (marker.angle - high, marker.angle - low] of the lead.
    """
    atoms = cut.ring_atoms(knife.ring, rule.atom)
    found: dict[tuple[Letters, str], list[Arc]] = {}
    for (place, first, last), lines in cut.where(knife.ring, rule).items():
        letters = tuple(atom.text for atom in atoms[place][first:last])
        kind = cut.kind_of(first, last, len(atoms[place]))
        if kind not in KINDS:
            continue

        found.setdefault((letters, kind), []).extend(arcs.arc(knife.marker.angle - high, knife.marker.angle - low) for low, high in lines)
    return {key: arcs.merged(lines) for key, lines in found.items()}


def turns(layout: str, part: Part, letters: Letters, rule: cut.Rule) -> tuple[Arc, ...]:
    """
    The turns of the inner disc of a wheel of two discs at which the part cuts out the letters: the lead when the
    cut ring is on the inner disc, minus the lead when the marker is.

    Raises:
        ValueError: A layout of another number of discs, or a knife whose marker and ring share a disc.
    """
    of = disc_of(layout)
    if len(set(of.values())) != 2:
        raise ValueError(f"{layout!r}: the turns of one disc are solved for a wheel of two discs")
    if of[part.knife.ring] == of[part.knife.marker.ring]:
        raise ValueError(f"under {layout!r} the marker {part.knife.marker.describe()} and ring {part.knife.ring} are on one disc")

    leads = reach(part.knife, rule).get((letters, part.kind), ())
    if of[part.knife.ring] > of[part.knife.marker.ring]:
        return leads
    return arcs.merged([arcs.arc(-high, -low) for low, high in leads])


def writes(layout: str, program: tuple[Part, ...], word: Letters, rule: cut.Rule, least: int = 1) -> tuple[Arc, ...]:
    """
    The turns of the inner disc of a wheel of two discs at which the program writes the word: its parts, in order,
    cut the word's pieces at one standing of the wheel. Every part takes at least `least` letters.
    """
    found: list[Arc] = []
    for bounds in itertools.combinations(range(1, len(word)), len(program) - 1):
        edges = (0, *bounds, len(word))
        if any(end - start < least for start, end in zip(edges, edges[1:])):
            continue

        common = list(turns(layout, program[0], word[: edges[1]], rule))
        for part, start, end in zip(program[1:], edges[1:], edges[2:]):
            here = turns(layout, part, word[start:end], rule)
            common = [both for one in common for other in here if (both := arcs.meet(one, other)) is not None]
        found += common
    return arcs.merged(found)


@functools.cache
def disc_of(layout: str) -> dict[int, int]:
    """The disc of every ring 1 to 4 under a layout (0 the outermost)."""
    return {ring: index for index, rings in enumerate(disc.disc_rings(layout)) for ring in rings if ring in cut.ROUND_RINGS}


@dataclass(frozen=True)
class Marker:
    """A sign of an item as a mark: the ring and place of the item, which of its signs, the sign, the item, and the drawn angle of its line."""

    ring: int
    place: int
    sign: int
    text: str
    item: str
    angle: float

    def describe(self) -> str:
        return f"{self.text} r{self.ring}:{self.place}" + (f" (of {self.item})" if self.item != self.text else "")


@dataclass(frozen=True)
class Knife:
    """A marker and the ring it cuts."""

    marker: Marker
    ring: int

    def describe(self) -> str:
        return f"{self.marker.describe()} on ring {self.ring}"


@dataclass(frozen=True)
class Part:
    """One piece of a word: the knife that cuts it and the kind of piece taken (KINDS)."""

    knife: Knife
    kind: str

    def __post_init__(self) -> None:
        if self.kind not in KINDS:
            raise ValueError(f"a part takes the piece {', '.join(KINDS)}, not {self.kind!r}")

    def describe(self) -> str:
        return f"{self.kind} {self.knife.describe()}"
