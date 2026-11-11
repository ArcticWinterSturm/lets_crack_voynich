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
Stand     where a wheel of three discs may stand (RemoteFox 10 Nov 2026: "ta ilustrace dole na 66 naznacuje ze disky
          jsou 3; jeden staticky, a dva na tom"). Three leads, one for every pair of discs, the inner disc of the pair
          ahead of the outer; leads[d] belongs to the pair without disc d and is what stays when disc d alone turns.
          They are tied: leads[1] = leads[0] + leads[2]. A Stand is a set of arcs for each of the three; stands()
          gives the standings at which a program writes a word, standing() one of them as turns of the discs.
Chain     words written one after another with at most one disc turned between two neighbours: held() is what
          each disc that may turn keeps over a set of standings, turned() the standings of the next word the wheel
          can come to, chains() the length of the row from every word on. Exact, by arcs; a wheel of four discs
          keeps two leads at a turn and is not solved here.
Setting   one disc carries the words and the two others stand over a row as they were set (RemoteFox 10 Nov 2026:
          "co kdyz proste nastavis neco ... na pismeno co chces zasifrovat ... pak nejake dalsi zobacky a rotace
          dalsich disku rikaji co mas uriznout z ktereho slova"): most_held() is the setting at which most words
          of the row are written, stood() the wheel at it.
Dial      a marker set on a sign (RemoteFox 10 Nov 2026: "urcite se nenastavuji na uhel, ale na znak"): lying()
          gives the leads at which a knife's marker lies on a sign with a given text, stand_from() the standings.
Between   a piece out of the middle of an item: a ring of a wheel of three discs lies under the marks of both
          other discs, and what stands between the two lines is cut by them together (RemoteFox 10 Nov 2026:
          "dalsi zobacky a rotace dalsich disku rikaji co mas uriznout z ktereho slova"). middles() gives every
          such piece with its standings; both leads of the ring are held, so the wheel stands in one place.
On        the sign the line of a knife lies on, taken as a piece by itself (lying() by place: lain()). Under the
          rule skip that sign belongs to no piece in front of the line or behind it.
Markers   with the two parts of a program between different pairs of discs, moving a marker along its disc turns
          the whole picture and changes no chain: only the rings cut and the discs that turn matter there.
"""

from __future__ import annotations

import functools
import itertools
from dataclasses import dataclass

from box.wheel import cut
from box.wheel import disc
from box.wheel import arcs
from box.wheel.arcs import Arc
from box.wheel.arcs import Arcs

SPECIAL = ("v", "x", "@169;v", "@170;", "@171;", "@1171;", "@172;")
KINDS = (cut.WHOLE, cut.BEFORE, cut.AFTER)
BETWEEN = "between"
MIDDLE = 0.5
DISCS = 3
TURNING = (1, 2)
Letters = tuple[str, ...]
Stand = tuple[Arcs, Arcs, Arcs]
Held = dict[int, Arcs]
ANYWHERE: Stand = (arcs.WHOLE, arcs.WHOLE, arcs.WHOLE)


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
def reach(knife: Knife, rule: cut.Rule, moved: tuple[float, ...] = ()) -> dict[tuple[Letters, str], Arcs]:
    """
    For every piece the knife can cut out of its ring (its atoms' texts and its kind: whole, before, after), the
    arcs of the lead at which it does, whatever place of the ring gives it: cuts() over the places.
    """
    return {key: arcs.merged([one for lines in places.values() for one in lines]) for key, places in cuts(knife, rule, moved).items()}


@functools.cache
def cuts(knife: Knife, rule: cut.Rule, moved: tuple[float, ...] = ()) -> dict[tuple[Letters, str], dict[int, Arcs]]:
    """
    For every piece the knife can cut out of its ring (its atoms' texts and its kind: whole, before, after) and
    every place of the ring that gives it, the arcs of the lead at which the knife cuts it there. The line lies on
    the ring at the drawn angle marker.angle - lead, so an arc [low, high) of the line (cut.where) is the arc
    (marker.angle - high, marker.angle - low] of the lead.

    `moved` is for a null: the items of the ring each moved clockwise by so many degrees, one number a place (the
    same items standing elsewhere; they may then lie over one another).
    """
    atoms = cut.ring_atoms(knife.ring, rule.atom)
    found: dict[tuple[Letters, str], dict[int, list[Arc]]] = {}
    for (place, first, last), leads in spans(knife, rule, moved).items():
        kind = cut.kind_of(first, last, len(atoms[place]))
        if kind in KINDS:
            found.setdefault((tuple(atom.text for atom in atoms[place][first:last]), kind), {}).setdefault(place, []).extend(leads)
    return {key: {place: arcs.merged(lines) for place, lines in places.items()} for key, places in found.items()}


@functools.cache
def spans(knife: Knife, rule: cut.Rule, moved: tuple[float, ...] = ()) -> dict[tuple[int, int, int], Arcs]:
    """
    For every piece the knife's line cuts out of its ring, as (place, first atom, last atom + 1), the arcs of the
    lead at which it does (cut.where turned from the line to the lead). `moved` as in cuts().

    Raises:
        ValueError: `moved` of another length than the ring has items.
    """
    count = len(cut.ring_atoms(knife.ring, rule.atom))
    if moved and len(moved) != count:
        raise ValueError(f"ring {knife.ring} has {count} items, moved has {len(moved)} numbers")

    found = {}
    for (place, first, last), lines in cut.where(knife.ring, rule).items():
        angle = knife.marker.angle - (moved[place] if moved else 0.0)
        found[(place, first, last)] = arcs.merged([arcs.arc(angle - high, angle - low) for low, high in lines])
    return found


def middles(layout: str, part: Between, rule: cut.Rule) -> dict[Letters, list[tuple[int, Stand]]]:
    """
    Every piece the two lines of a Between cut out of the middle of an item together: what the first line leaves
    behind it that the second line leaves in front of it. For each piece the places of the ring that give it, each
    with the standings of a wheel of three discs at which they do (both leads of the ring held).

    Raises:
        ValueError: A layout of another number of discs, or a marker on the disc of the ring.
    """
    atoms = cut.ring_atoms(part.knife.ring, rule.atom)
    ends: dict[int, list[tuple[int, Arcs]]] = {}
    for (place, first, last), leads in spans(part.other, rule).items():
        if cut.kind_of(first, last, len(atoms[place])) == cut.BEFORE:
            ends.setdefault(place, []).append((last, leads))

    found: dict[Letters, list[tuple[int, Stand]]] = {}
    for (place, first, last), leads in spans(part.knife, rule).items():
        if cut.kind_of(first, last, len(atoms[place])) != cut.AFTER:
            continue

        start = stand_from(layout, part.knife, leads)
        for end, back in ends.get(place, ()):
            stand = met(start, stand_from(layout, part.other, back))
            if first < end and shadow(stand, 0):
                found.setdefault(tuple(atom.text for atom in atoms[place][first:end]), []).append((place, stand))
    return found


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
    for pieces in split(word, len(program), least):
        common = arcs.WHOLE
        for part, letters in zip(program, pieces):
            common = arcs.common(common, turns(layout, part, letters, rule))
        found += common
    return arcs.merged(found)


def split(word: Letters, parts: int, least: int = 1) -> list[tuple[Letters, ...]]:
    """Every way to split a word into so many pieces in a row, each of at least `least` letters."""
    out = []
    for bounds in itertools.combinations(range(1, len(word)), parts - 1):
        edges = (0, *bounds, len(word))
        if all(end - start >= least for start, end in itertools.pairwise(edges)):
            out.append(tuple(word[start:end] for start, end in itertools.pairwise(edges)))
    return out


def stands(layout: str, program: tuple[Part, ...], word: Letters, rule: cut.Rule, least: int = 1) -> tuple[Stand, ...]:
    """
    The standings of a wheel of three discs at which the program writes the word, one Stand for every way of
    splitting the word that some standing cuts.
    """
    found = []
    for pieces in split(word, len(program), least):
        here = [stand_of(layout, part, letters, rule) for part, letters in zip(program, pieces)]
        if any(one is None for one in here):
            continue

        stand = functools.reduce(met, here, ANYWHERE)
        if shadow(stand, 0):
            found.append(stand)
    return tuple(found)


def stand_of(layout: str, part: Part, letters: Letters, rule: cut.Rule, moved: tuple[float, ...] = ()) -> Stand | None:
    """
    The standings of a wheel of three discs at which the part cuts out the letters: arcs of the lead of the knife's
    two discs, the third disc anywhere. None when the knife cuts no such piece. `moved` as in reach().

    Raises:
        ValueError: A layout of another number of discs, or a knife whose marker and ring share a disc.
    """
    leads = reach(part.knife, rule, moved).get((letters, part.kind), ())
    if not leads:
        between(layout, part.knife)
        return None
    return stand_from(layout, part.knife, leads)


def stand_from(layout: str, knife: Knife, leads: Arcs) -> Stand:
    """The standings of a wheel of three discs at which the knife's lead lies in `leads`, the third disc anywhere."""
    marked, cutting = between(layout, knife)
    stand = [arcs.WHOLE, arcs.WHOLE, arcs.WHOLE]
    stand[DISCS - marked - cutting] = leads if cutting > marked else arcs.mirrored(leads)
    return tuple(stand)


def between(layout: str, knife: Knife) -> tuple[int, int]:
    """
    The disc of the knife's marker and the disc of its ring on a wheel of three discs.

    Raises:
        ValueError: A layout of another number of discs, or a knife whose marker and ring share a disc.
    """
    of = disc_of(layout)
    if len(set(of.values())) != DISCS:
        raise ValueError(f"{layout!r}: a Stand is of a wheel of three discs")
    marked, cutting = of[knife.marker.ring], of[knife.ring]
    if marked == cutting:
        raise ValueError(f"under {layout!r} the marker {knife.marker.describe()} and ring {knife.ring} are on one disc")
    return marked, cutting


def lying(knife: Knife, text: str, atom: str = cut.SIGN) -> Arcs:
    """The leads at which the knife's marker lies on an atom of its ring with this text (on any of them)."""
    found = [arcs.arc(knife.marker.angle - one.end, knife.marker.angle - one.start) for atoms in cut.ring_atoms(knife.ring, atom) for one in atoms if one.text == text]
    return arcs.merged(found)


def lain(knife: Knife, text: str, atom: str = cut.SIGN) -> dict[int, Arcs]:
    """lying() by the place of the ring whose atom the marker lies on."""
    found: dict[int, list[Arc]] = {}
    for place, atoms in enumerate(cut.ring_atoms(knife.ring, atom)):
        for one in atoms:
            if one.text == text:
                found.setdefault(place, []).append(arcs.arc(knife.marker.angle - one.end, knife.marker.angle - one.start))
    return {place: arcs.merged(lines) for place, lines in found.items()}


def met(one: Stand, other: Stand) -> Stand:
    """The standings of both."""
    return tuple(arcs.common(a, b) for a, b in zip(one, other))


def shadow(stand: Stand, turner: int) -> Arcs:
    """The leads[turner] of the standings of a Stand: what it leaves of that lead once the other two are tied in."""
    outer, across, inner = stand
    if not (outer and across and inner):
        return ()
    if turner == 1:
        return arcs.common(across, arcs.added(outer, inner))
    if turner == 0:
        return arcs.common(outer, arcs.added(across, arcs.mirrored(inner)))
    return arcs.common(inner, arcs.added(across, arcs.mirrored(outer)))


def standing(stand: Stand) -> tuple[float, float, float] | None:
    """One standing of a Stand as the turns of the three discs (disc 0 at 0), None when it has none."""
    first = shadow(stand, 2)
    if not first:
        return None

    middle = arcs.middle(first[0])
    second = arcs.common(stand[1], tuple(arcs.shifted(one, middle) for one in stand[0]))
    return (0.0, middle, arcs.middle(second[0]))


def held(found: tuple[Stand, ...], turning: tuple[int, ...] = TURNING) -> Held:
    """For every disc that may turn, the lead it keeps (leads[disc]) over all the standings."""
    return {turner: arcs.merged([one for stand in found for one in shadow(stand, turner)]) for turner in turning}


def turned(before: Held, found: tuple[Stand, ...]) -> Held:
    """
    The wheel stood somewhere in `before` and one of its discs turned (or none): what is held of the standings of
    `found` it can have come to. Empty arcs everywhere when it can come to none.
    """
    out: dict[int, list[Arc]] = {turner: [] for turner in before}
    for stand in found:
        for kept, leads in before.items():
            narrowed = (*stand[:kept], arcs.common(stand[kept], leads), *stand[kept + 1 :])
            for turner in before:
                out[turner] += shadow(narrowed, turner)
    return {turner: arcs.merged(lines) for turner, lines in out.items()}


def chains(words: list[tuple[Stand, ...]], turning: tuple[int, ...] = TURNING) -> list[int]:
    """
    For every word of a row (given by its standings, none when the program does not write it) how many words from
    it on are written one after another with at most one of the `turning` discs turned between two neighbours.
    """
    out = []
    for start, found in enumerate(words):
        length = 0
        before = held(found, turning)
        while any(before.values()):
            length += 1
            if start + length == len(words):
                break
            before = turned(before, words[start + length])
        out.append(length)
    return out


def most_held(words: list[tuple[Stand, ...]], turner: int) -> tuple[float | None, list[bool]]:
    """
    One disc alone turns over a row of words, the two others stand as they were set: the leads[turner] (what the
    standing discs keep) at which most of the words are written, and which words those are. None when no word is
    written at all.
    """
    shadows = [arcs.merged([one for stand in found for one in shadow(stand, turner)]) for found in words]
    edges = sorted({edge % 360 for found in shadows for one in found for edge in one})
    if not edges:
        return None, [False] * len(words)

    middles = [(lo + ((hi - lo) % 360 or 360.0) / 2) % 360 for lo, hi in zip(edges, edges[1:] + edges[:1])]
    written = lambda lead: [any(arcs.holds(one, lead) for one in found) for found in shadows]
    best = max(middles, key=lambda lead: sum(written(lead)))
    return best, written(best)


def stood(stand: Stand, turner: int, lead: float) -> tuple[float, float, float] | None:
    """One standing of a Stand with leads[turner] at `lead`, as the turns of the three discs; None when it has none."""
    at = arcs.common(stand[turner], (arcs.arc(lead - arcs.JOIN, lead + arcs.JOIN),))
    return standing((*stand[:turner], at, *stand[turner + 1 :]))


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


@dataclass(frozen=True)
class On:
    """One piece of a word: the sign the knife's line lies on, by itself."""

    knife: Knife
    kind: str = cut.ON

    def describe(self) -> str:
        return f"{self.kind} {self.knife.describe()}"


@dataclass(frozen=True)
class Between:
    """A piece out of the middle of an item: from behind the line of `knife` to in front of the line of `other`, both on one ring."""

    knife: Knife
    other: Knife
    kind: str = BETWEEN

    def __post_init__(self) -> None:
        if self.knife.ring != self.other.ring or self.kind != BETWEEN:
            raise ValueError(f"a piece between two lines is of one ring, not of rings {self.knife.ring} and {self.other.ring}")

    def describe(self) -> str:
        return f"{self.kind} {self.knife.marker.describe()} and {self.other.marker.describe()} on ring {self.knife.ring}"
