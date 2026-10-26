"""
Words composed of what one line crosses (RemoteFox 26 Oct 2026: "put a thread through the centre of the wheel, or a
ruler, and copy what is on the other side, and half of that word"). A piece is what a line cuts out of one item: the
whole item, the half before the line or the half after it (the unit on the line given to either half), on a ray of
the centre the units the line runs along too. A placement is a word spelled by at most `most` pieces of one line,
with where that line has to stand.

Where     The pieces of a disc depend only on the line in the frame of that disc: psi = theta - turn of the disc. So a
          placement is a box: for every disc it draws pieces from, an arc of psi (for disc 0, the reference, psi is
          theta itself); a disc it draws nothing from is free. Exact, no grid: the arcs come from the ends of the
          units on the rings (box.sources.wheel.glyphs).
Steps     step_between(a, b): the smallest move from a line that spells one word to a line that spells the next:
          |change of theta| + the sum over discs of |change of their turn| (absolute turns against the reference;
          for stacked discs the own turns are their differences).
"""

from __future__ import annotations

import itertools
from collections import defaultdict
from dataclasses import replace
from dataclasses import dataclass

from box.wheel.disc import BACK
from box.wheel.disc import FRONT
from box.wheel.disc import Cut
from box.wheel.disc import Wheel
from box.wheel.disc import covers
from box.wheel.disc import cut_through
from box.sources.wheel import RING_LABELS

Letters = tuple[str, ...]


@dataclass(frozen=True)
class Piece:
    """
    What a line cuts out of one item: ring, side of the line, the item's place and text, which part, the units it
    keeps (first, last + 1), every reading of them, the disc, and the arcs of psi (the line in the frame of the disc,
    degrees) where the line cuts exactly this piece out.
    """

    ring: int
    side: str
    place: int
    text: str
    part: str
    units: tuple[int, int]
    eva: str
    readings: tuple[Letters, ...]
    disc: int
    arcs: tuple[tuple[float, float], ...]

    def describe(self) -> str:
        return f"{RING_LABELS[self.ring]} {self.side} {self.text}" + ("" if self.part == "whole" else f" {self.part} '{self.eva}'")


@dataclass(frozen=True)
class Placement:
    """
    A reading of a word spelled by pieces of one line, in order; arcs: for every disc used, psi (theta - turn);
    ruler: the line is a ruler, the same at theta + 180 with its sides swapped (a thread is not).
    """

    reading: Letters
    pieces: tuple[Piece, ...]
    arcs: tuple[tuple[int, tuple[float, float]], ...]
    ruler: bool = False

    def arc(self, disc: int) -> tuple[float, float] | None:
        return next((arc for at, arc in self.arcs if at == disc), None)

    def describe(self) -> str:
        spelled = " + ".join(piece.describe() for piece in self.pieces)
        where = []
        for disc, (lo, hi) in self.arcs:
            name = "theta" if disc == 0 else f"theta - turn{disc}"
            where.append(f"{name} {lo % 360:.2f}..{hi % 360:.2f}")
        return f"{spelled}  [{'; '.join(where)}]"


def pieces(wheel: Wheel, sides: tuple[str, ...] = (FRONT, BACK)) -> list[Piece]:
    """
    Every piece any line can cut out of the wheel, with the arcs of psi where it does. sides (FRONT, BACK) for a
    ruler, (FRONT,) for a thread.
    """
    found: dict[tuple, list[tuple[float, float]]] = defaultdict(list)
    shown: dict[tuple, tuple] = {}
    for disc, rings in enumerate(wheel.groups):
        for side in sides:
            offset = 180.0 if side == BACK else 0.0
            for ring in rings:
                items = wheel.items(ring)
                events = sorted({(edge - offset) % 360 for item in items for unit in item.units for edge in (unit.start, unit.end)})
                for lo, hi in zip(events, events[1:] + [events[0] + 360]):
                    base = ((lo + hi) / 2 + offset) % 360
                    for item in items:
                        if not covers(item, base):
                            continue
                        cut = cut_through(item, base, base, 0.0, side)
                        for part, (first, last) in parts_of(cut):
                            key = (disc, ring, side, item.place, first, last)
                            found[key].append((lo, hi))
                            shown[key] = (item, part)

    out = []
    for key, arcs in found.items():
        disc, ring, side, place, first, last = key
        item, part = shown[key]
        units = item.units[first:last]
        readings = tuple(tuple(itertools.chain.from_iterable(choice)) for choice in itertools.product(*(unit.readings for unit in units)))
        out.append(Piece(ring, side, place, item.text, part, (first, last), "".join(unit.eva for unit in units), readings, disc, merged(arcs)))
    return out


def parts_of(cut: Cut) -> list[tuple[str, tuple[int, int]]]:
    """The pieces a cut gives, each by the units it keeps: the whole item, the halves both ways, on a ray what lies on the line."""
    count = len(cut.item.units)
    out = {(0, count): "whole"}
    for before, after in cut.halves():
        if before:
            out.setdefault((0, len(before)), "before")
        if after:
            out.setdefault((count - len(after), count), "after")
    if cut.item.layout == "ray":
        out.setdefault((cut.on[0].index, cut.on[-1].index + 1), "on the line")
    return [(part, units) for units, part in out.items()]


def merged(arcs: list[tuple[float, float]]) -> tuple[tuple[float, float], ...]:
    """Arcs [lo, hi) joined where they touch, across 360 too."""
    arcs = sorted(arcs)
    out = [list(arcs[0])]
    for lo, hi in arcs[1:]:
        if abs(lo - out[-1][1]) < 1e-9:
            out[-1][1] = hi
        else:
            out.append([lo, hi])
    if len(out) > 1 and abs(out[-1][1] - 360 - out[0][0]) < 1e-9:
        out[0][0] = out[-1][0] - 360
        out.pop()
    return tuple((lo, hi) for lo, hi in out)


def placements(readings: tuple[Letters, ...], available: list[Piece], most: int = 2) -> list[Placement]:
    """
    Every way to spell one of the readings of a word with 1 to `most` pieces of one line: pieces of different items,
    their arcs on every disc overlapping. Ordered by the number of pieces, then by reading. A ruler at theta is the
    ruler at theta + 180 with its sides swapped: of the two, the one whose first arc starts below 180 is kept.
    """
    by_letters: dict[Letters, list[Piece]] = defaultdict(list)
    for piece in available:
        for reading in set(piece.readings):
            by_letters[reading].append(piece)

    out = []
    for reading in dict.fromkeys(readings):
        out.extend(spelled(reading, by_letters, most, (), ()))
    if any(piece.side == BACK for piece in available):
        out = [replace(placement, ruler=True) for placement in out if placement.arcs[0][1][0] % 360 < 180]
    unique = {(placement.reading, placement.pieces, placement.arcs): placement for placement in out}
    return sorted(unique.values(), key=lambda placement: (len(placement.pieces), placement.reading, placement.describe()))


def spelled(rest: Letters, by_letters: dict[Letters, list[Piece]], most: int, chosen: tuple[Piece, ...], arcs: tuple[tuple[int, tuple[float, float]], ...]) -> list[Placement]:
    if not rest:
        return [Placement((), chosen, arcs)]
    if most == 0:
        return []

    out = []
    for length in range(1, len(rest) + 1):
        for piece in by_letters.get(rest[:length], []):
            if any((other.ring, other.side, other.place) == (piece.ring, piece.side, piece.place) for other in chosen):
                continue
            for arc in piece.arcs:
                joined = narrowed(arcs, piece.disc, arc)
                if joined is None:
                    continue
                for placement in spelled(rest[length:], by_letters, most - 1, chosen + (piece,), joined):
                    out.append(Placement(rest[:length] + placement.reading, placement.pieces, placement.arcs))
    return out


def narrowed(arcs: tuple[tuple[int, tuple[float, float]], ...], disc: int, arc: tuple[float, float]) -> tuple[tuple[int, tuple[float, float]], ...] | None:
    """The arcs with the arc of one more piece laid over its disc; None where they do not overlap."""
    current = dict(arcs)
    if disc not in current:
        current[disc] = arc
        return tuple(sorted(current.items()))

    lo, hi = current[disc]
    for shift in (-360.0, 0.0, 360.0):
        start, end = max(lo, arc[0] + shift), min(hi, arc[1] + shift)
        if start < end:
            current[disc] = (start, end)
            return tuple(sorted(current.items()))
    return None


def step_between(first: Placement, second: Placement, discs: int) -> tuple[float, float, tuple[float, ...]]:
    """
    The smallest move from a line that spells `first` to one that spells `second`: the total, the change of theta,
    the change of the turn of every disc (index 0 always 0). A disc a placement draws nothing from may stand
    anywhere for it, so it moves only when both need it. A ruler may reach `second` turned by 180 too.
    """
    options = [second, replace(second, arcs=tuple((disc, (lo + 180, hi + 180)) for disc, (lo, hi) in second.arcs))] if second.ruler else [second]
    return min((one_step(first, other, discs) for other in options), key=lambda step: step[0])


def one_step(first: Placement, second: Placement, discs: int) -> tuple[float, float, tuple[float, ...]]:
    differences = {disc: difference(first.arc(disc), second.arc(disc)) for disc in range(discs)}
    theta_range = differences[0]
    others = [differences[disc] for disc in range(1, discs)]
    candidates = {0.0}
    for lo, hi in [theta_range] + others:
        candidates |= {lo, hi}
    candidates = {min(max(x, theta_range[0]), theta_range[1]) for x in candidates}

    def total(x: float) -> float:
        return abs(x) + sum(distance(x, other) for other in others)

    best = min(sorted(candidates), key=total)
    turns = (0.0, *(signed_distance(best, other) for other in others))
    return total(best), best, turns


FREE = (-180.0, 180.0)


def difference(first: tuple[float, float] | None, second: tuple[float, float] | None) -> tuple[float, float]:
    """The arc of second - first, its middle brought to -180..180; free when either is free."""
    if first is None or second is None:
        return FREE
    lo, hi = second[0] - first[1], second[1] - first[0]
    shift = ((lo + hi) / 2 + 180) % 360 - 180 - (lo + hi) / 2
    return lo + shift, hi + shift


def distance(x: float, arc: tuple[float, float]) -> float:
    return abs(signed_distance(x, arc))


def signed_distance(x: float, arc: tuple[float, float]) -> float:
    """How far the turn of a disc has to change: theta moves by x, the line in its frame by something in arc."""
    lo, hi = arc
    return 0.0 if lo <= x <= hi else x - hi if x > hi else x - lo
