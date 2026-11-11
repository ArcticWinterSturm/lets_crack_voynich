"""
Every way a wheel of three discs writes a word, and what is left of the ways once neighbouring words must be written
with at most one disc turned between them. No program is chosen beforehand: a word has a list of ways, a word with a
single way says where the wheel stood, and the ways of its neighbours that cannot be come to from there are struck.

RemoteFox 10 Nov 2026: "nejde mi ani tak o to otestovat vsechny mozne patterny, idealne bych chtel nejaky constrain
solver nebo napady jak eliminovat moznosti az ti zbydou jen ty co je videt ze se v textu pouzivaji"; "samozrejme ze
pokud si u kazdeho slova otocis vsechny disky jak chces, tak ti vzdycky vyjde neco".

Wiring    which disc carries the mark that cuts each ring (a ring is cut by a mark of one of the two other discs):
          sixteen wirings of four rings. Where the mark stands on its disc does not matter (box.wheel.knife, Markers),
          so one mark stands for every mark of its disc.
Way       a word as one to `most` pieces in a row, each a kind of piece (whole, before the mark, after it) of one
          ring, all cut at one standing of the wheel; with the standings (knife.Stand) at which it is.
Left      a row of words, each with its ways. A way is left when some standing of it can be come to from a way of
          the word before and can go on to a way of the word after, one of the `turning` discs turned at most
          between two words (the others stand). Exact, by arcs: the standings come to from the left and from the
          right are followed with knife.turned and met in the way.
Dial      a sign of a ring as a place the wheel is set at (RemoteFox 10 Nov 2026: "urcite se nenastavuji na uhel,
          ale na znak"): the standings at which the mark that cuts the ring lies on that sign. set_at() gives the
          ways written with the wheel so set; one lead is fixed, the two others are tied to one another.
          dial_of() is the mark of a ring on any sign of one text: a key that names a sign, not a place.
Step      steps(): the turns of one disc that bring the wheel from a standing of one word (or stretch of a
          word) to a standing of another, the two other discs standing. For a step that is the same
          everywhere (RemoteFox 10 Nov 2026: "po kazdem slove otocim tenhle disk o pismeno a tenhle o dva").
          By arcs; the lead the turning disc keeps is met first and the turn must fit both leads that
          change. Each lead is fitted by itself, so a little more is let through than is exact; one
          standing for both (no turn at all) is asked of knife.met, not of steps().
Between   Wired(between=True): beside the wiring every ring also gives the pieces that stand between the marks
          of its two other discs (knife.middles), in both orders of the two marks. Such a piece holds the
          whole standing of the wheel.
On        Wired(on=True): the sign the mark of a ring lies on is a piece too, by itself (knife.On); with
          on_signs only when it is one of those signs.
Marks     Wired(more={disc: markers}): further marks of a disc beside its one. For one piece of a ring it does
          not matter where the mark stands on its disc; for two pieces of one ring in one word it does, the
          marks of a disc stand apart as they are drawn. writes() says whether a word is written at all
          without listing the ways.
Pointing  pointing(): for the mark of every disc and every ring of another disc, the signs the mark can lie on
          over a set of standings. A word whose ways all leave one sign there says where that mark stood
          (RemoteFox 10 Nov 2026: "zobacek ... nastavis na pismeno co chces zasifrovat": a reader has to
          get that sign back from the word).
Source    sources(): for every piece of a way the places of its ring that give it at a standing of the way, so
          a piece can be named by the item it is copied from (item()), not by its ring alone.
Limits    the rule for the sign under the mark, the most pieces a word may have and the discs that may turn are
          choices of who calls; a word no way writes breaks the row.
"""

from __future__ import annotations

import itertools
import functools
import collections
from dataclasses import dataclass

from box.wheel import cut
from box.wheel import arcs
from box.wheel import disc
from box.wheel import knife
from box.wheel.knife import Held
from box.wheel.knife import Stand
from box.wheel.knife import Letters

Wiring = tuple[int, int, int, int]
STEP_LEADS = {0: ((1, -1), (2, -1)), 1: ((2, 1), (0, -1)), 2: ((0, 1), (1, 1))}


def wirings(layout: str) -> list[Wiring]:
    """Every wiring of a layout of three discs: for rings 1 to 4 the disc whose mark cuts the ring."""
    of = knife.disc_of(layout)
    others = [[marked for marked in range(knife.DISCS) if marked != of[ring]] for ring in cut.ROUND_RINGS]
    return list(itertools.product(*others))


class Wired:
    """
    A wheel of three discs with a wiring under a rule: the pieces each ring gives with the standings that cut them.

    Raises:
        ValueError: A layout of another number of discs, or a ring wired to its own disc.
    """

    def __init__(
        self, layout: str, wiring: Wiring, rule: cut.Rule, least: int = 1, between: bool = False, on: bool = False, on_signs: frozenset[str] | None = None, more: dict[int, tuple[knife.Marker, ...]] | None = None
    ) -> None:
        self.layout = layout
        self.wiring = wiring
        self.rule = rule
        of = knife.disc_of(layout)
        marks = {of[mark.ring]: mark for mark in reversed(knife.markers())}
        self.parts: list[knife.Part | knife.Between | knife.On] = [knife.Part(knife.Knife(marks[marked], ring), kind) for ring, marked in zip(cut.ROUND_RINGS, wiring) for kind in knife.KINDS]
        self.wired = len(self.parts)
        self.marks = marks
        self.middles: dict[int, dict[Letters, list[tuple[int, Stand]]]] = {}
        self.holders: dict[Letters, list[tuple[int, Stand]]] = collections.defaultdict(list)
        self.known: dict[tuple[Letters, int], tuple[Way, ...]] = {}
        for index, part in enumerate(self.parts):
            for letters, kind in knife.reach(part.knife, rule):
                if kind == part.kind and len(letters) >= least:
                    self.holders[letters].append((index, knife.stand_of(layout, part, letters, rule)))
        for ring, marked in zip(cut.ROUND_RINGS, wiring):
            for marker in (more or {}).get(marked, ()):
                for kind in knife.KINDS if marker != marks[marked] else ():
                    part = knife.Part(knife.Knife(marker, ring), kind)
                    for letters, cut_as in knife.reach(part.knife, rule):
                        if cut_as == kind and len(letters) >= least:
                            self.holders[letters].append((len(self.parts), knife.stand_of(layout, part, letters, rule)))
                    self.parts.append(part)
        for part in [knife.On(part.knife) for part in self.parts[: self.wired : len(knife.KINDS)]] if on and least <= 1 else ():
            for text in {atom.text for atoms in cut.ring_atoms(part.knife.ring, rule.atom) for atom in atoms if on_signs is None or atom.text in on_signs}:
                self.holders[(text,)].append((len(self.parts), knife.stand_from(layout, part.knife, knife.lying(part.knife, text, rule.atom))))
            self.parts.append(part)
        for ring in cut.ROUND_RINGS if between else ():
            for first, second in itertools.permutations([marks[marked] for marked in range(knife.DISCS) if marked != of[ring]]):
                part = knife.Between(knife.Knife(first, ring), knife.Knife(second, ring))
                self.middles[len(self.parts)] = knife.middles(layout, part, rule)
                for letters, found in self.middles[len(self.parts)].items():
                    if len(letters) >= least:
                        self.holders[letters] += [(len(self.parts), stand) for _, stand in found]
                self.parts.append(part)

    def ways(self, word: Letters, most: int = 3) -> list[Way]:
        """Every way of writing the word as one to `most` pieces cut at one standing of the wheel."""
        if (word, most) not in self.known:
            out = []
            for count in range(1, most + 1):
                for pieces in knife.split(word, count):
                    out += self.joined(pieces, (), knife.ANYWHERE)
            self.known[(word, most)] = tuple(out)
        return list(self.known[(word, most)])

    def writes(self, word: Letters, most: int = 3) -> bool:
        """Whether some way of one to `most` pieces writes the word (ways() without listing them)."""
        return any(self.meets(pieces, 0, knife.ANYWHERE) for count in range(1, most + 1) for pieces in knife.split(word, count))

    def meets(self, pieces: tuple[Letters, ...], at: int, stand: Stand) -> bool:
        if at == len(pieces):
            return True
        return any(knife.shadow(both := knife.met(stand, here), 0) and self.meets(pieces, at + 1, both) for _, here in self.holders.get(pieces[at], ()))

    def joined(self, pieces: tuple[Letters, ...], taken: tuple[int, ...], stand: Stand) -> list[Way]:
        if len(taken) == len(pieces):
            return [Way(taken, pieces, stand)]

        out = []
        for index, here in self.holders.get(pieces[len(taken)], ()):
            both = knife.met(stand, here)
            if knife.shadow(both, 0):
                out += self.joined(pieces, (*taken, index), both)
        return out

    def dials(self) -> list[Dial]:
        """Every sign of every ring with the standings at which the mark that cuts the ring lies on it."""
        out = []
        for part in self.parts[: self.wired : len(knife.KINDS)]:
            angle = part.knife.marker.angle
            for place, atoms in enumerate(cut.ring_atoms(part.knife.ring, self.rule.atom)):
                item = "".join(atom.text for atom in atoms)
                for index, atom in enumerate(atoms):
                    leads = arcs.merged([arcs.arc(angle - atom.end, angle - atom.start)])
                    out.append(Dial(part.knife.ring, place, index, atom.text, item, knife.stand_from(self.layout, part.knife, leads)))
        return out

    def dial_of(self, ring: int, text: str) -> Stand | None:
        """The standings at which the mark that cuts the ring lies on a sign of this text, on any of them; None when the ring has none."""
        part = self.parts[cut.ROUND_RINGS.index(ring) * len(knife.KINDS)]
        leads = knife.lying(part.knife, text, self.rule.atom)
        return knife.stand_from(self.layout, part.knife, leads) if leads else None

    @functools.cached_property
    def lies(self) -> dict[tuple[int, int], dict[str, Stand]]:
        """For the mark of every disc and every ring of another disc, by sign text, the standings at which the mark lies on such a sign."""
        of = knife.disc_of(self.layout)
        out = {}
        for marked, mark in sorted(self.marks.items()):
            for ring in cut.ROUND_RINGS:
                if of[ring] != marked:
                    aimed = knife.Knife(mark, ring)
                    texts = {atom.text for atoms in cut.ring_atoms(ring, self.rule.atom) for atom in atoms}
                    out[(marked, ring)] = {text: knife.stand_from(self.layout, aimed, knife.lying(aimed, text, self.rule.atom)) for text in sorted(texts)}
        return out

    def pointing(self, stands: list[Stand]) -> dict[tuple[int, int], frozenset[str]]:
        """For the mark of every disc and every ring of another disc, the signs the mark lies on at some of the standings (a mark in a gap lies on none)."""
        return {aimed: frozenset(text for text, lain in by_text.items() if any(knife.shadow(knife.met(stand, lain), 0) for stand in stands)) for aimed, by_text in self.lies.items()}

    def sources(self, way: Way) -> tuple[tuple[int, ...], ...]:
        """For every piece of the way the places of its ring that give it at some standing of the way."""
        out = []
        for index, letters in zip(way.parts, way.pieces):
            part = self.parts[index]
            if index in self.middles:
                found = self.middles[index][letters]
            elif part.kind == cut.ON:
                found = [(place, knife.stand_from(self.layout, part.knife, leads)) for place, leads in knife.lain(part.knife, letters[0], self.rule.atom).items()]
            else:
                found = [(place, knife.stand_from(self.layout, part.knife, leads)) for place, leads in knife.cuts(part.knife, self.rule)[(letters, part.kind)].items()]
            out.append(tuple(dict.fromkeys(place for place, stand in found if knife.shadow(knife.met(way.stand, stand), 0))))
        return tuple(out)

    def item(self, index: int, place: int) -> str:
        """The item at a place of the ring of a part, as its ring and text."""
        ring = self.parts[index].knife.ring
        return f"r{ring} {''.join(atom.text for atom in cut.ring_atoms(ring, self.rule.atom)[place])}"

    def describe(self, way: Way, stand: Stand | None = None) -> str:
        """The way as its pieces with what lies under each cut at one standing of it (of `stand` when given)."""
        stood = disc.Wheel(self.layout, turns=knife.standing(stand or way.stand))
        said = []
        for index, letters in zip(way.parts, way.pieces):
            part = self.parts[index]
            crossing = knife.under(stood, part.knife, cut.SIGN)
            lines = [crossing] + ([knife.under(stood, part.other, cut.SIGN)] if index in self.middles else [])
            on = "|".join("".join(atom.text for atom in one.through) or "-" for one in lines)
            said.append(f"{''.join(letters)} = {part.kind} r{part.knife.ring} {crossing.item.text if crossing.item else 'gap'}[{on}]")
        return "  +  ".join(said)


def left(rows: list[list[Way]], turning: tuple[int, ...] = knife.TURNING, anew: frozenset[int] = frozenset()) -> tuple[list[list[Stand | None]], list[bool]]:
    """
    For every way of every word of a row what is left of its standings (None when the way is struck): those the
    wheel can have come to from the words before and can go on from to the words after, with at most one of the
    `turning` discs turned between two neighbours. Also, per word, whether the row breaks in front of it: the word
    before has no way, or no way of this word can be come to; behind a break the row starts anew and the words on
    its two sides do not bind one another. `anew`: the words in front of which the wheel is set anew whatever
    stood before (a sign of the text taken as an order, not as a piece of the wheel); the row breaks there too.
    """
    stands = [tuple(way.stand for way in ways) for ways in rows]
    forward: list[Held] = []
    breaks = []
    for index, found in enumerate(stands):
        came = knife.turned(forward[index - 1], found) if index and index not in anew and any(forward[index - 1].values()) else {}
        breaks.append(not any(came.values()))
        forward.append(came if any(came.values()) else knife.held(found, turning))
    backward: list[Held] = [{} for _ in stands]
    for index in range(len(stands) - 1, -1, -1):
        last = index + 1 == len(stands) or breaks[index + 1]
        backward[index] = knife.held(stands[index], turning) if last else knife.turned(backward[index + 1], stands[index])

    out = []
    for index, found in enumerate(stands):
        before = None if breaks[index] else forward[index - 1]
        after = None if index + 1 == len(stands) or breaks[index + 1] else backward[index + 1]
        out.append([narrowed(stand, before, after) for stand in found])
    return out, breaks


def set_at(found: list[Way], stand: Stand) -> list[Way]:
    """The ways that are written with the wheel standing somewhere in `stand`."""
    return [way for way in found if knife.shadow(knife.met(way.stand, stand), 0)]


def steps(before: list[Way], after: list[Way], turner: int) -> arcs.Arcs:
    """
    The turns of disc `turner` (clockwise, degrees) by which the wheel comes from some standing of a way of `before`
    to some standing of a way of `after`, the other discs standing. A turn of 0 is among them when one standing
    writes both.
    """
    found: list[arcs.Arc] = []
    for start in {way.stand for way in before}:
        for end in {way.stand for way in after}:
            kept = arcs.common(knife.shadow(start, turner), knife.shadow(end, turner))
            if not kept:
                continue

            came, went = (*start[:turner], kept, *start[turner + 1 :]), (*end[:turner], kept, *end[turner + 1 :])
            turns = arcs.WHOLE
            for other, sign in STEP_LEADS[turner]:
                by = arcs.added(knife.shadow(went, other), arcs.mirrored(knife.shadow(came, other)))
                turns = arcs.common(turns, by if sign > 0 else arcs.mirrored(by))
            found += turns
    return arcs.merged(found)


def narrowed(stand: Stand, before: Held | None, after: Held | None) -> Stand | None:
    """
    Some standings of a Stand that share a kept lead with what is held before it and with what is held after it
    (None for a side that does not bind); None when there are none. What is given back is a part of what is left,
    enough to say that something is and to show one standing of it.
    """
    for first, came in (before or {None: None}).items():
        here = stand if first is None else (*stand[:first], arcs.common(stand[first], came), *stand[first + 1 :])
        for second, goes in (after or {None: None}).items():
            both = here if second is None else (*here[:second], arcs.common(here[second], goes), *here[second + 1 :])
            if knife.shadow(both, 0):
                return both
    return None


@dataclass(frozen=True)
class Way:
    """A word as pieces: the parts of the wired wheel that give them (indices), the pieces, the standings that cut them all."""

    parts: tuple[int, ...]
    pieces: tuple[Letters, ...]
    stand: Stand


@dataclass(frozen=True)
class Dial:
    """A sign of an item of a ring as a place the wheel is set at: the ring and place of the item, which of its signs, the sign, the item, the standings."""

    ring: int
    place: int
    sign: int
    text: str
    item: str
    stand: Stand

    def describe(self) -> str:
        return f"r{self.ring}:{self.place} {self.item}[{self.sign}]={self.text}"
