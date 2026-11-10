"""
The wheel of f57v as discs that turn by angles, not by places (RemoteFox 26 Oct 2026: "position-aware buffers in
memory, four arrays of words / letters that keep their position, and then I can rotate those buffers by shifts,
only not by cells but by angles"). Every ring is a buffer of items whose units carry their measured arc
(box.sources.wheel.glyphs); a disc is a run of rings lying on one another that turns as one piece.

Discs     one of LAYOUTS, the rings from the outside in, | between discs ("12|34": rings 1 and 2 one disc, 3 and 4
          another). dairal (ring 5, outside ring 1) goes with the outermost disc, the centre (ring 0) with the
          innermost. RemoteFox 26 Oct: perhaps three discs, which turn together is not known; so every layout of
          contiguous rings is a parameter.
Turns     disc 0, the outermost, is the reference and stands; the others turn against it, clockwise positive
          (the angles of the wheel run clockwise from the top). stacked=False: every disc turns on its own.
          stacked=True: discs of parchment lying on one another (RemoteFox 6 Oct, analysis of the wheel: "turning
          the lower disc turns all the discs above it too"): the turn of a disc is the sum of its own turn and the
          turns of the discs outside it, the outer disc being the lower, larger one.
Lines     at(theta): what lies under the angle theta on every ring as the wheel stands (a Cut: the item, the units
          before the line, on it and after it, in the order of reading). thread(theta): a thread from the centre
          out, the cuts at theta. ruler(theta): a ruler across the whole wheel, the cuts at theta and at theta + 180
          (the other side).
"""

from __future__ import annotations

import functools
from dataclasses import field
from dataclasses import replace
from dataclasses import dataclass

from box.wheel import cut
from box.sources.wheel import Unit
from box.sources.alphabet import CANON
from box.sources.wheel import GlyphItem
from box.sources.alphabet import Alphabet
from box.sources.wheel import CENTRE_RING
from box.sources.wheel import OUTSIDE_RING
from box.sources.wheel import RING_LABELS

LAYOUTS = ("1234", "1|234", "12|34", "123|4", "1|2|34", "1|23|4", "12|3|4", "1|2|3|4")
DEFAULT_LAYOUT = "12|34"
RINGS_OUTSIDE_IN = (OUTSIDE_RING, 1, 2, 3, 4, CENTRE_RING)
GAPPED_RINGS = (1, 2, 3, 4)
FRONT = cut.FRONT
BACK = cut.BACK


@dataclass(frozen=True)
class Wheel:
    """
    The wheel as it stands: the layout of its discs, whether they lie stacked, the own turn of every disc (disc 0
    always 0). Immutable: rotate() returns a new wheel.

    Raises:
        ValueError: An unknown layout, or turns that do not fit it.
    """

    discs: str = DEFAULT_LAYOUT
    stacked: bool = False
    turns: tuple[float, ...] = ()
    alphabet: Alphabet = field(default=CANON, repr=False)

    def __post_init__(self) -> None:
        if self.discs not in LAYOUTS:
            raise ValueError(f"unknown layout of discs {self.discs!r}: one of {', '.join(LAYOUTS)}")
        if not self.turns:
            object.__setattr__(self, "turns", (0.0,) * len(self.groups))
        if len(self.turns) != len(self.groups) or self.turns[0] != 0:
            raise ValueError(f"turns {self.turns} do not fit {self.discs!r}: one per disc, disc 0 stands at 0")

    @property
    def groups(self) -> tuple[tuple[int, ...], ...]:
        """The rings of every disc, the outermost first, with dairal on the first and the centre on the last."""
        return disc_rings(self.discs)

    def disc_of(self, ring: int) -> int:
        return next(index for index, rings in enumerate(self.groups) if ring in rings)

    def rotate(self, disc: int, degrees: float) -> Wheel:
        """
        The wheel with one disc turned by `degrees`, clockwise positive, by any angle.

        Raises:
            ValueError: Disc 0 (the reference) or a disc the layout does not have.
        """
        if disc == 0:
            raise ValueError("disc 0, the outermost, is the reference and stands; turn the others against it")
        if not 0 < disc < len(self.groups):
            raise ValueError(f"layout {self.discs!r} has discs 0 to {len(self.groups) - 1}")

        turns = list(self.turns)
        turns[disc] += degrees
        return replace(self, turns=tuple(turns))

    def turn(self, ring: int) -> float:
        """How far the disc of the ring stands turned against the reference, in degrees (0 to 360)."""
        disc = self.disc_of(ring)
        return (sum(self.turns[: disc + 1]) if self.stacked else self.turns[disc]) % 360

    def items(self, ring: int) -> list[GlyphItem]:
        return list(cut.items(ring, self.alphabet))

    def frame(self, ring: int, theta: float, side: str = FRONT) -> float:
        """
        A line at theta on the wheel as it stands, in the drawn frame of a ring: the angle box.wheel.cut takes. With
        side BACK it is the far side of a ruler laid at theta.
        """
        return cut.frame(theta, self.turn(ring), side)

    def at(self, theta: float, side: str = FRONT) -> tuple[Cut, ...]:
        """
        What lies under the angle theta on every ring, from the outside in (the centre by radius, outer first):
        every item whose arc the line crosses, and on rings 1 to 4 a gap cut with the items on both sides where it
        crosses none.
        """
        out = []
        for ring in RINGS_OUTSIDE_IN:
            out.extend(cuts_on_ring(ring, theta % 360, self.turn(ring), side, self.alphabet))
        return tuple(out)

    def thread(self, theta: float) -> Ruler:
        return Ruler(theta % 360, self.at(theta, FRONT), ())

    def ruler(self, theta: float) -> Ruler:
        return Ruler(theta % 360, self.at(theta, FRONT), self.at(theta + 180, BACK))

    def describe(self) -> str:
        turns = ", ".join(f"disc {index} ({''.join(RING_LABELS[ring] if ring in GAPPED_RINGS else '' for ring in rings)}) {turn % 360:.2f}" + (" reference" if index == 0 else "") for index, (rings, turn) in enumerate(zip(self.groups, self.turns)))
        return f"discs {self.discs}, {'stacked' if self.stacked else 'independent'}: {turns}"


@functools.cache
def disc_rings(layout: str) -> tuple[tuple[int, ...], ...]:
    groups = [tuple(int(ring) for ring in part) for part in layout.split("|")]
    groups[0] = (OUTSIDE_RING, *groups[0])
    groups[-1] = (*groups[-1], CENTRE_RING)
    return tuple(groups)


def cuts_on_ring(ring: int, theta: float, turn: float, side: str, alphabet: Alphabet) -> list[Cut]:
    """
    The cuts of a line at theta on one ring whose disc is turned by `turn`, by units of the canon (box.wheel.cut
    says what the line crosses; theta is where the line crosses this side, so the back of a ruler comes with
    theta + 180).
    """
    out = []
    for crossing in cut.cross(ring, cut.frame(theta, turn), cut.UNIT, alphabet):
        if crossing.item is None:
            of_ring = cut.items(ring, alphabet)
            before, after = crossing.neighbours
            out.append(Cut(ring, side, theta, turn, None, (), (), (), (of_ring[before], of_ring[after])))
            continue

        first, last = crossing.on
        units = crossing.item.units
        out.append(Cut(ring, side, theta, turn, crossing.item, units[:first], units[first:last], units[last:]))
    return out


@dataclass(frozen=True)
class Cut:
    """
    Where a line crosses a ring: the item (None in a gap between items, then `neighbours` are the items before and
    after the line), the units before the line, on it and after it; theta is the line as the wheel stands, turn
    the turn of the ring's disc, angle the line on the ring as drawn.
    """

    ring: int
    side: str
    theta: float
    turn: float
    item: GlyphItem | None
    before: tuple[Unit, ...]
    on: tuple[Unit, ...]
    after: tuple[Unit, ...]
    neighbours: tuple[GlyphItem | None, GlyphItem | None] = (None, None)

    @property
    def angle(self) -> float:
        return (self.theta - self.turn) % 360

    @property
    def fraction(self) -> float:
        """Where the line crosses the unit on it along a ring: 0 at its start, 1 at its end (0.5 on a ray)."""
        if not self.on or self.item is None or self.item.layout == "ray":
            return 0.5
        unit = self.on[0]
        return ((self.angle - unit.start) % 360) / max((unit.end - unit.start) % 360, 1e-9)

    def halves(self) -> tuple[tuple[tuple[Unit, ...], tuple[Unit, ...]], ...]:
        """The two halves of the item, the unit on the line given to either side (two ways; one on a ray)."""
        if self.item is not None and self.item.layout == "ray":
            return ((self.before, self.after),)
        return ((self.before, self.on + self.after), (self.before + self.on, self.after))

    def describe(self) -> str:
        where = f"{RING_LABELS[self.ring]:<8}{self.side:<6}{self.angle:7.2f}"
        if self.item is None:
            before, after = self.neighbours
            return f"{where}  gap between {before.text} ({before.start:.2f}-{before.end:.2f}) and {after.text} ({after.start:.2f}-{after.end:.2f})"
        text = lambda units: " ".join(unit.eva for unit in units) or "-"
        return f"{where}  {self.item.text:<12}{self.item.start:7.2f}-{self.item.end:6.2f}  {text(self.before):>12} | {text(self.on):^6} | {text(self.after):<12}" + (
            f"  at {self.fraction:.2f} of {self.on[0].eva}" if self.item.layout != "ray" else "  along the ray"
        )


@dataclass(frozen=True)
class Ruler:
    """The cuts of a line: front at theta, back at theta + 180 (empty for a thread)."""

    theta: float
    front: tuple[Cut, ...]
    back: tuple[Cut, ...]

    def cuts(self) -> tuple[Cut, ...]:
        return self.front + self.back

    def describe(self) -> str:
        lines = [f"theta {self.theta:.2f}" + (f", other side {(self.theta + 180) % 360:.2f}" if self.back else " (thread)")]
        lines.append(f"{'ring':<8}{'side':<6}{'angle':>7}  {'item':<12}{'arc':^14}  {'before':>12} | {'on':^6} | after")
        lines += [found.describe() for found in self.cuts()]
        return "\n".join(lines)
