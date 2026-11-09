"""
The envelope under a thread: every piece of a word as the thread cuts it out of an item of the wheel of f57v, with the
kind of the cut and the interval of the thread, words spelled from ONE thread with the exact turns of the discs that
allow it, and the fewest positions of the thread a word or a line needs (RemoteFox 8 Nov 2026: "chceme najit vrchni
level algoritmu, to co se stane pred tim a ve chvili kdy pisar opisuje z kola neco"; "kdyz navrhnes algoritmus ze to
nejak otocis, nekam das nit, tak proste to samy musi platit i o radek niz; neni to cely algoritmus, je to posledni
layer"). The last layer only: no letter, no key, no copy of the row.

Pieces    box.wheel.envelope (index over ALL_RINGS: rings 1, 2 = the row, 3, 4, the centre 0 and dairal 5), every
          location of a piece turned into a Spot: ring, item, the glyphs it takes, the kind of the cut and the
          interval of the thread in the drawn frame of the ring (turn 0). The kinds (cut):
            whole   the whole item; an item of one letter (a mark of ring 1, a sign of ring 4, a place of the row) is
                    whole and nothing else;
            left    from the start of the item to the thread;
            right   from the thread to the end of the item;
            sign    one letter strictly inside the item (an axis, counted);
            inner   more letters strictly inside the item (two cuts; an axis, and the second main variant).
          A cut that falls inside a unit whose letters are not its glyphs one to one (a bench gallows,
          a numbered sign) has no spot: the thread cuts glyphs, not readings.
Interval  (Fable's convention, 8 Nov 2026, so that the numbers agree with ~/.cache/fable_kola/page_walk.py) along a
          ring or an arc: left [0:b] from the start of glyph b-1 (the last copied) to the end of glyph b (the first
          not copied): the glyph under the thread is copied or not; right [a:n] mirrored, from the start of glyph
          a-1 to the end of glyph a; whole from the start of the first glyph to the end of the last; sign the span
          of its glyph(s). inner [a:b] has two cut intervals (Spot.cuts: the left one around glyphs a-1, a and the
          right one around b-1, b), which never meet, so with them an inner piece is never under one thread; its
          interval (Spot.arc) is therefore taken as its span, from the start of glyph a to the end of glyph b-1: the
          thread passes through the piece, as for a sign. Along a ray of the centre (aralarar, okeely, ocfhor,
          okear, arkaldy) the thread runs along the inscription and crosses every glyph whose arc holds it: the
          crossed run is a piece, and so is what stands before and after it (box.wheel.compose, "on the line"); its
          interval is every angle that gives exactly that run.
Discs     a grouping (GROUPINGS: 12|34, the three of three discs TWO_TURN_GROUPINGS 1|2|34, 1|23|4, 12|3|4, and the four
          discs 1|2|3|4, RemoteFox 8 Nov 2026: "no, tak holt budeme muset predpokladat ze se toci vsechny 4. nebo
          tri.") splits the rings into discs, dairal with ring 1, the
          centre with ring 4's disc (box.wheel.disc). Disc 0 stands; disc d is turned by delta_d (clockwise
          positive; a piece of disc d at turn delta lies under the thread theta when theta - delta is in its
          interval). delta as in the prototype: the middle of a place of the row minus ROW_ZERO (308.55); -24.0 is
          the middle of 171 in quarter 4.
One thread (I290: qokeeody = qok, left of r1 qokar + eeody, right of r4 oteeody): every piece of the decomposition
          lies under one thread; one piece of an item (two pieces of one item are kinds of their own, same_item_kind: skip,
          sandwich as axes; reversed and degenerate only to reproduce the prototype). Per disc the intersection of the intervals of its
          pieces (A on disc 0, B_d on disc d), exact, no grid: the word is spelled at the turn delta iff
          (B + delta) meets A, i.e. delta in [A.lo - B.hi, A.hi - B.lo] on the circle; with two turning discs the
          region is the three such constraints (A - B1, A - B2, B1 - B2; one dimension, so pairwise is enough). A
          composition from one disc only is free of the turn. Computed once per word type, not per line.
Positions at fixed turns the fewest positions of the thread that spell a word, or a run of words: consecutive pieces
          share a position while their intervals (turned) have a common angle and no item repeats inside the
          position (one piece of an item unless a kind of two is allowed); across a word boundary the thread may stay (I290: four words at one position). Exact: a state
          (positions so far, the arc still common, the items used) with fewer positions dominates every state with
          more, so only the fewest are kept, and of those the ones whose arc is not inside another's.

Nothing is capped. The prototype's least-movement walk (sum of the circular gaps between consecutive intervals) is
here only to check this module against it (movement_walk).
"""

from __future__ import annotations

import math
import functools
import itertools
from dataclasses import dataclass

from box.wheel import envelope
from box.wheel.disc import disc_rings
from box.sources import wheel as data
from box.sources.manuscript import Word

RINGS = envelope.ALL_RINGS
WHOLE, LEFT, RIGHT, SIGN, INNER = "whole", "left", "right", "sign", "inner"
CUTS = (WHOLE, LEFT, RIGHT, SIGN, INNER)
PROTOTYPE_CUTS = frozenset({WHOLE, LEFT, RIGHT})
INNER_CUTS = frozenset({WHOLE, LEFT, RIGHT, INNER})
ALL_CUTS = frozenset(CUTS)
VARIANTS = {"wlr": PROTOTYPE_CUTS, "wlri": INNER_CUTS, "all": ALL_CUTS}
BASIC = "1|2|3|4"
TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")
GROUPINGS = ("12|34", *TWO_TURN_GROUPINGS, BASIC)
SKIP, SANDWICH, REVERSED, DEGENERATE = "skip", "sandwich", "reversed", "degenerate"
SAME_ITEM = (SKIP, SANDWICH, REVERSED, DEGENERATE)
CLEAN = frozenset()
ANY_SAME = frozenset(SAME_ITEM)
ROW_ZERO = data.row()[0].start
CLICK = data.CLICK
EPSILON = 1e-9

Arc = tuple[float, float]


def arc(lo: float, hi: float) -> Arc:
    """An arc from lo clockwise to hi, lo brought to [0, 360), hi > lo."""
    width = (hi - lo) % 360
    if width < EPSILON and hi - lo > EPSILON:
        width = 360.0
    start = lo % 360
    return (start, start + width)


def meet(a: Arc | None, b: Arc | None) -> Arc | None:
    """
    The common part of two arcs (None = the whole circle); None when they do not meet. Arcs here are shorter than
    180 degrees, so two of them meet in one arc at most.
    """
    if a is None:
        return b
    if b is None:
        return a
    for shift in (-360.0, 0.0, 360.0):
        lo, hi = max(a[0], b[0] + shift), min(a[1], b[1] + shift)
        if hi - lo > EPSILON:
            return arc(lo, hi)
    return None


def shifted(a: Arc, delta: float) -> Arc:
    return arc(a[0] + delta, a[1] + delta)


def gap(a: Arc, b: Arc) -> float:
    """The circular gap in degrees between two arcs, 0 when they meet (page_walk.gap)."""
    if meet(a, b) is not None or math.isclose(a[1] % 360, b[0] % 360) or math.isclose(b[1] % 360, a[0] % 360):
        return 0.0
    return min((b[0] - a[1]) % 360, (a[0] - b[1]) % 360)


def turn_of(place: int) -> float:
    """delta that aims the beak at the middle of a place of the row (0..67), in (-180, 180] (page_walk.turn_grid)."""
    item = data.row()[place]
    middle = (item.start + ((item.end - item.start) % 360) / 2) % 360
    return signed((middle - ROW_ZERO) % 360)


def signed(angle: float) -> float:
    angle %= 360
    return angle - 360 if angle > 180 else angle


ROW_NAMES = ("o", "l", "d", "r", "v", "x", "k", "m", "f/p", "169v", "t", "s", "170", "171", "y", "e", "172")


def row_place(place: int) -> str:
    """A place of the row (0..67) as his reading names it: the sign and the quarter, 171 q4."""
    return f"{ROW_NAMES[place % 17]} q{place // 17 + 1}"


def row_under(a: Arc) -> tuple[int, ...]:
    """The places of the row (in the drawn register, ring 2 standing with disc 0 in 12|34) an arc of theta meets."""
    return tuple(p for p, item in enumerate(data.row()) if meet(a, arc(item.start, item.end)) is not None)


def beak(delta: float) -> str:
    """The place of the row the beak points at when the disc is turned by delta (page_walk.aim)."""
    theta = (ROW_ZERO + delta) % 360
    for p, item in enumerate(data.row()):
        if (theta - item.start) % 360 < (item.end - item.start) % 360:
            return row_place(p)
    return "gap"


def row_place_named(name: str) -> int:
    """The place of the row (0..67) a name of row_place stands for: '170 q4' -> 63."""
    sign, _, quarter = name.strip().partition(" q")
    if sign not in ROW_NAMES or quarter not in ("1", "2", "3", "4"):
        raise ValueError(f"{name!r} is not a place of the row as row_place names it ('170 q4'; signs {', '.join(ROW_NAMES)})")
    return ROW_NAMES.index(sign) + 17 * (int(quarter) - 1)


@dataclass(frozen=True, slots=True)
class Pointed:
    """
    Where an angle falls on a ring the way a person sets it, by glyphs and not by degrees: the glyph whose middle is
    nearest (ring, place of its item, glyph of the item), its neighbour on the side of the angle (place, glyph), how
    far towards the neighbour in quarters of the step between their two middles (0 on the glyph, 1 a quarter of the
    way, 2 halfway; the sign is the direction, + clockwise), the degrees off the nearest middle, and which of the two
    glyphs the angle lies within (place, glyph; None in the gap between them).
    """

    ring: int
    place: int
    glyph: int
    neighbour: tuple[int, int]
    quarters: int
    off: float
    within: tuple[int, int] | None

    @property
    def centred(self) -> bool:
        return self.quarters == 0


@functools.cache
def glyph_middles(ring: int) -> tuple[tuple[float, int, int], ...]:
    """The middles of every glyph of a ring in its drawn frame, clockwise from 0, as (angle, place, glyph)."""
    found = []
    for place, item in enumerate(glyph_items(ring)):
        for k, g in enumerate(item.glyphs):
            found.append(((g.start + ((g.end - g.start) % 360) / 2) % 360, place, k))
    return tuple(sorted(found))


def point_at(ring: int, angle: float) -> Pointed:
    """
    Where an angle in a ring's drawn frame falls on it (Pointed). Ring 2 gives the places of the row (one glyph
    each). The centre is laid along rays and its inscriptions overlap in angle, so it has no order to point into.

    Raises:
        ValueError: The centre.
    """
    if ring == data.CENTRE_RING:
        raise ValueError("the centre has no clockwise order of glyphs to point into")

    middles = glyph_middles(ring)
    nearest = min(range(len(middles)), key=lambda k: abs(signed(angle - middles[k][0])))
    off = signed(angle - middles[nearest][0])
    other = middles[(nearest + (1 if off >= 0 else -1)) % len(middles)]
    step = abs(signed(other[0] - middles[nearest][0]))
    _, place, glyph = middles[nearest]
    within = next((key for key in ((place, glyph), (other[1], other[2])) if holds(glyph_item(ring, key[0]).glyphs[key[1]], angle)), None)
    return Pointed(ring, place, glyph, (other[1], other[2]), round(4 * off / step), off, within)


def holds(glyph: data.Glyph, angle: float) -> bool:
    return (angle - glyph.start) % 360 < (glyph.end - glyph.start) % 360


@dataclass(frozen=True, slots=True)
class Spot:
    """
    One piece where the thread cuts it out: its letters, ring, the ring's place, the item, glyphs [glyph_start:
    glyph_end] of the item's glyphs, the kind of the cut (CUTS), the interval of the thread in the ring's drawn
    frame (arc), the two cut intervals of an inner piece (cuts), an a-family cut, the opener flag.
    """

    letters: tuple[str, ...]
    ring: int
    place: int
    item: str
    glyph_start: int
    glyph_end: int
    cut: str
    arc: Arc
    cuts: tuple[Arc, ...] = ()
    a_cut: bool = False
    opener: str = ""

    @property
    def key(self) -> tuple[int, int, int, int]:
        return (self.ring, self.place, self.glyph_start, self.glyph_end)

    def label(self) -> str:
        ring = {data.CENTRE_RING: "c", data.OUTSIDE_RING: "o"}.get(self.ring, str(self.ring))
        return f"r{ring} {self.item} {self.cut}"


def cut_kind(letters: int, size: int, glyphs: int, glyph_start: int, glyph_end: int) -> str:
    """The kind of a cut: by glyphs where it lies in the item, by letters whether one sign or more."""
    if size == 1 or (glyph_start == 0 and glyph_end == glyphs):
        return WHOLE
    if glyph_start == 0:
        return LEFT
    if glyph_end == glyphs:
        return RIGHT
    return SIGN if letters == 1 else INNER


def intervals(item: data.GlyphItem, glyph_start: int, glyph_end: int, cut: str) -> tuple[Arc, tuple[Arc, ...]]:
    """The interval of the thread of a cut along a ring or an arc (the module, Interval) and the two cut intervals."""
    g = item.glyphs
    if cut == WHOLE:
        return arc(g[0].start, g[-1].end), ()
    if cut == LEFT:
        return arc(g[glyph_end - 1].start, g[glyph_end].end), ()
    if cut == RIGHT:
        return arc(g[glyph_start - 1].start, g[glyph_start].end), ()
    span = arc(g[glyph_start].start, g[glyph_end - 1].end)
    if cut == SIGN:
        return span, ()
    return span, (arc(g[glyph_start - 1].start, g[glyph_start].end), arc(g[glyph_end - 1].start, g[glyph_end].end))


@functools.cache
def glyph_item(ring: int, place: int, mode: str | None = None) -> data.GlyphItem:
    """An item with its glyphs (cached; box.sources.wheel.glyphs builds every ring on each call)."""
    return glyph_items(ring, mode)[place]


@functools.cache
def glyph_items(ring: int, mode: str | None = None) -> tuple[data.GlyphItem, ...]:
    return tuple(data.glyphs(ring) if mode is None else data.glyphs(ring, envelope.ALPHABETS[mode]))


@functools.cache
def ray_arcs(ring: int, place: int) -> dict[tuple[int, int], tuple[Arc, ...]]:
    """
    Along a ray: for every run of glyphs [a:b] the arcs of the thread that give it, as the crossed run, the run
    before it or the run after it (the module, Interval).
    """
    item = glyph_item(ring, place)
    g = item.glyphs
    n = len(g)
    edges = sorted({edge % 360 for glyph in g for edge in (glyph.start, glyph.end)})
    found: dict[tuple[int, int], list[Arc]] = {}
    for lo, hi in zip(edges, edges[1:] + [edges[0] + 360]):
        middle = ((lo + hi) / 2) % 360
        crossed = [k for k, glyph in enumerate(g) if (middle - glyph.start) % 360 < (glyph.end - glyph.start) % 360]
        if not crossed or crossed != list(range(crossed[0], crossed[-1] + 1)):
            continue
        a, b = crossed[0], crossed[-1] + 1
        runs = [(a, b)] + ([(0, a)] if a > 0 else []) + ([(b, n)] if b < n else [])
        for run in runs:
            found.setdefault(run, []).append(arc(lo, hi))
    return {run: merged(arcs) for run, arcs in found.items()}


def merged(arcs: list[Arc]) -> tuple[Arc, ...]:
    arcs = sorted(arcs)
    out = [list(arcs[0])]
    for lo, hi in arcs[1:]:
        if abs(lo - out[-1][1]) < 1e-6:
            out[-1][1] = hi
        else:
            out.append([lo, hi])
    if len(out) > 1 and abs(out[-1][1] - 360 - out[0][0]) < 1e-6:
        out[0][0] = out[-1][0] - 360
        out.pop()
    return tuple(arc(lo, hi) for lo, hi in out)


@functools.cache
def letter_glyphs(ring: int, place: int, mode: str, letters: tuple[str, ...]) -> tuple[tuple[int, int], ...]:
    """The glyphs (first, last + 1) of every letter of one reading of an item."""
    item = glyph_item(ring, place, mode)
    for reading in envelope.item_readings(item, mode):
        if reading.letters == letters:
            return tuple((first, last) for _, _, first, last in reading.arcs)
    raise ValueError(f"r{ring}:{place} {item.text} has no reading {letters}")


def clean_cut(location: envelope.Location, mode: str) -> bool:
    """The piece's letters take whole glyphs: no letter before or after it shares a glyph with it."""
    if location.opener:
        return True
    glyphs = letter_glyphs(location.ring, location.place, mode, location.item_letters)
    start, end = location.start, location.end
    if start > 0 and glyphs[start - 1][1] > glyphs[start][0]:
        return False
    return not (end < len(glyphs) and glyphs[end][0] < glyphs[end - 1][1])


def spots_of(letters: tuple[str, ...], location: envelope.Location, mode: str) -> tuple[Spot, ...]:
    if not clean_cut(location, mode):
        return ()
    item = glyph_item(location.ring, location.place)
    size = len(location.item_letters)
    count = location.end - location.start
    a, b = location.glyph_start, location.glyph_end
    cut = cut_kind(count, size, len(item.glyphs), a, b)
    common = dict(
        letters=letters, ring=location.ring, place=location.place, item=item.text, glyph_start=a, glyph_end=b,
        cut=cut, a_cut=location.a_cut, opener=location.opener,
    )
    if item.layout == "ray":
        return tuple(Spot(arc=found, **common) for found in ray_arcs(location.ring, location.place).get((a, b), ()))
    found, cuts = intervals(item, a, b, cut)
    return (Spot(arc=found, cuts=cuts, **common),)


@functools.cache
def spot_index(mode: str = envelope.MODE, rings: tuple[int, ...] = RINGS) -> dict[tuple[str, ...], tuple[Spot, ...]]:
    """Every piece of the wheel to its spots (cached)."""
    out: dict[tuple[str, ...], tuple[Spot, ...]] = {}
    for letters, locations in envelope.index(mode, rings).items():
        found = tuple(spot for location in locations for spot in spots_of(letters, location, mode))
        if found:
            out[letters] = found
    return out


def spots(letters: tuple[str, ...], cuts: frozenset[str] = ALL_CUTS, mode: str = envelope.MODE, rings: tuple[int, ...] = RINGS) -> tuple[Spot, ...]:
    return tuple(spot for spot in spot_index(mode, rings).get(letters, ()) if spot.cut in cuts)


@functools.cache
def ring_disc(grouping: str) -> dict[int, int]:
    """Ring to its disc in a grouping (dairal with the outermost, the centre with the innermost)."""
    return {ring: disc for disc, rings in enumerate(disc_rings(grouping)) for ring in rings}


BASIC_DISC = ring_disc(BASIC)


@dataclass(frozen=True, slots=True)
class Composition:
    """
    A variant of a word spelled from one thread: the variant's number, its bounds, the spot of every piece, and the
    intersection of the intervals per disc of the finest grouping 1|2|3|4 (ring 1 + dairal, ring 2, ring 3, ring 4 +
    the centre; None where the disc gives nothing).
    """

    variant: int
    bounds: tuple[int, ...]
    spots: tuple[Spot, ...]
    basic: tuple[Arc | None, ...]
    same: frozenset[str] = CLEAN

    @property
    def size(self) -> int:
        return len(self.spots)

    @property
    def cuts(self) -> frozenset[str]:
        return frozenset(spot.cut for spot in self.spots)

    def discs(self, grouping: str) -> tuple[Arc | None, ...] | None:
        """The common interval per disc of a grouping (None per disc it does not use); None if a disc has none."""
        return grouped(self.basic, grouping)

    def turns(self, grouping: str) -> Arc | None | bool:
        """
        One turning disc (12|34): the arc of delta that spells the word, True when any delta does, False when none.
        """
        discs = self.discs(grouping)
        if discs is None:
            return False
        if len(discs) != 2:
            raise ValueError(f"{grouping} has {len(discs)} discs; use region()")
        a, b = discs
        if a is None or b is None:
            return True
        return arc(a[0] - b[1], a[1] - b[0])

    def region(self, grouping: str) -> Region | None:
        """The exact region of the turns (any grouping), None when the grouping cannot spell the word at all."""
        discs = self.discs(grouping)
        return None if discs is None else Region(grouping, discs)

    def describe(self, letters: tuple[str, ...]) -> str:
        parts = [
            f"{envelope.render(letters[start:end])}({spot.label()})"
            for (start, end), spot in zip(zip(self.bounds, self.bounds[1:]), self.spots)
        ]
        return " + ".join(parts)


@dataclass(frozen=True, slots=True)
class Region:
    """
    The turns that spell a composition from one thread under a grouping: the common interval per disc (disc 0
    stands). Turns delta_d (d >= 1) work iff the arcs disc_d + delta_d (disc 0 unturned) have a common angle; on a
    line, pairwise is enough.
    """

    grouping: str
    discs: tuple[Arc | None, ...]

    def holds(self, turns: tuple[float, ...]) -> bool:
        """turns: one delta per turning disc (len = discs - 1)."""
        common: Arc | None = None
        for disc, part in enumerate(self.discs):
            if part is None:
                continue
            common = meet(common, part if disc == 0 else shifted(part, turns[disc - 1]))
            if common is None:
                return False
        return True

    def constraints(self) -> list[tuple[str, Arc]]:
        """The constraints as arcs: delta_d in A - B_d, delta_e - delta_d in B_d - B_e (every used pair)."""
        out = []
        used = [(disc, part) for disc, part in enumerate(self.discs) if part is not None]
        for (d, p), (e, q) in itertools.combinations(used, 2):
            name = f"delta{e}" if d == 0 else f"delta{e}-delta{d}"
            out.append((name, arc(p[0] - q[1], p[1] - q[0])))
        return out


def compositions(variant: envelope.Variant, cuts: frozenset[str] = ALL_CUTS, mode: str = envelope.MODE, rings: tuple[int, ...] = RINGS, groupings: tuple[str, ...] = GROUPINGS, same: frozenset[str] = CLEAN) -> list[Composition]:
    """
    Every decomposition of a variant whose pieces can lie under one thread in some grouping of `groupings` (default
    all of GROUPINGS), per disc a common interval (Composition.discs says which grouping). One piece of an item at
    most, unless `same` allows two of a kind (same_item_kind); Composition.same lists the kinds it uses.
    """
    letters = variant.letters
    size = len(letters)
    options = [[(end, spot) for end in variant.edges[start] for spot in spots(letters[start:end], cuts, mode, rings)] for start in range(size)]
    out: list[Composition] = []

    def walk(start: int, bounds: tuple[int, ...], chosen: tuple[Spot, ...], basic: tuple[Arc | None, ...], kinds: frozenset[str]) -> None:
        if start == size:
            out.append(Composition(variant.number, bounds, chosen, basic, kinds))
            return
        used = tuple(spot.key for spot in chosen)
        for end, spot in options[start]:
            kind = admitted(spot, used, same)
            if kind is None:
                continue
            disc = BASIC_DISC[spot.ring]
            common = meet(basic[disc], spot.arc)
            if common is None:
                continue
            narrowed = basic[:disc] + (common,) + basic[disc + 1 :]
            if not any(grouped(narrowed, grouping) for grouping in groupings):
                continue
            walk(end, bounds + (end,), chosen + (spot,), narrowed, kinds | ({kind} if kind else set()))

    walk(0, (0,), (), (None, None, None, None), CLEAN)
    return out


GREEDY_SIDES = (LEFT, RIGHT)
LAZY, ROW_SINGLES = "lazy", "row"
TIE_RULES = (LAZY, ROW_SINGLES)


def greedy_key(composition: Composition, side: str) -> tuple[int, ...]:
    """The lengths of the pieces in units, from the left (side LEFT) or from the right (RIGHT); the greatest wins."""
    lengths = tuple(len(spot.letters) for spot in composition.spots)
    return lengths if side == LEFT else lengths[::-1]


def singles_from_row(composition: Composition) -> bool:
    """
    A3 (Fable 8 Nov 13:1x, step_rules.py row-glyphs): every one-letter piece is the sign of the row under the thread
    (ring 2), every longer piece comes from ring 1, 3, 4, the centre or dairal. His words behind it, 8 Nov 10:42:51:
    "pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky".
    """
    return all((len(spot.letters) == 1) == (spot.ring == 2) for spot in composition.spots)


def greedy(variants: tuple[envelope.Variant, ...], side: str = LEFT, cuts: frozenset[str] = PROTOTYPE_CUTS, mode: str = envelope.MODE, rings: tuple[int, ...] = RINGS, grouping: str = BASIC, ties: str = LAZY) -> list[Composition]:
    """
    The greedy reader (zadani_sloupec_zobacek 9 Nov 2026, point 1): of every composition of a word's variants from one
    position under `grouping` (compositions, one piece of an item) the ones whose greedy_key is the greatest: from the
    left the longest first piece, then the longest second...; from the right the mirror. Every tie is kept (the same
    lengths from other items, discs or variants); the state of the wheel breaks it, not this rule. The same as
    filtering compositions() of every variant by greedy_key, walked longest piece first and cut where a branch can no
    longer reach the best key found.

    ties (zadani_sloupec_zobacek, addendum 9 Nov 18:24): LAZY keeps every tie for the state of the wheel to break
    ("hold where you stand"); ROW_SINGLES keeps of the ties only those whose one-letter pieces are signs of the row
    (singles_from_row), after the greedy key: the lengths stay the greedy ones, and a word none of whose ties takes
    its single letters from the row has no composition under the rule (a crack).
    """
    if side not in GREEDY_SIDES:
        raise ValueError(f"side {side!r} is neither {LEFT!r} nor {RIGHT!r}")
    if ties not in TIE_RULES:
        raise ValueError(f"ties {ties!r} is none of {TIE_RULES}")
    found = greedy_lazy(variants, side, cuts, mode, rings, grouping)
    return found if ties == LAZY else [c for c in found if singles_from_row(c)]


def greedy_lazy(variants: tuple[envelope.Variant, ...], side: str, cuts: frozenset[str], mode: str, rings: tuple[int, ...], grouping: str) -> list[Composition]:
    best: tuple[int, ...] | None = None
    out: list[Composition] = []
    for variant in variants:
        key, found = greedy_variant(variant, side, cuts, mode, rings, grouping)
        if key is None:
            continue
        if best is None or key > best:
            best, out = key, found
        elif key == best:
            out.extend(found)
    return out


def greedy_variant(variant: envelope.Variant, side: str, cuts: frozenset[str], mode: str, rings: tuple[int, ...], grouping: str) -> tuple[tuple[int, ...] | None, list[Composition]]:
    letters = variant.letters
    size = len(letters)
    pieces = [(start, end, spot) for start in range(size) for end in variant.edges[start] for spot in spots(letters[start:end], cuts, mode, rings)]
    options: dict[int, list[tuple[int, int, Spot]]] = {}
    for start, end, spot in pieces:
        options.setdefault(start if side == LEFT else end, []).append((start, end, spot))
    for found in options.values():
        found.sort(key=lambda piece: piece[0] - piece[1])
    begin, finish = (0, size) if side == LEFT else (size, 0)
    best: tuple[int, ...] | None = None
    out: list[Composition] = []

    def walk(at: int, chosen: tuple[tuple[int, int, Spot], ...], basic: tuple[Arc | None, ...], lengths: tuple[int, ...]) -> None:
        nonlocal best, out
        if best is not None and lengths < best[: len(lengths)]:
            return
        if at == finish:
            ordered = chosen if side == LEFT else chosen[::-1]
            composition = Composition(variant.number, (0,) + tuple(end for _, end, _ in ordered), tuple(spot for _, _, spot in ordered), basic)
            if best is None or lengths > best:
                best, out = lengths, [composition]
            elif lengths == best:
                out.append(composition)
            return
        used = tuple(spot.key for _, _, spot in chosen)
        for start, end, spot in options.get(at, ()):
            if admitted(spot, used, CLEAN) is None:
                continue
            disc = BASIC_DISC[spot.ring]
            common = meet(basic[disc], spot.arc)
            if common is None:
                continue
            narrowed = basic[:disc] + (common,) + basic[disc + 1 :]
            if grouped(narrowed, grouping) is None:
                continue
            walk(end if side == LEFT else start, chosen + ((start, end, spot),), narrowed, lengths + (end - start,))

    walk(begin, (), (None, None, None, None), ())
    return best, out


def same_item_kind(first: tuple[int, int], second: tuple[int, int], consecutive: bool) -> str | None:
    """
    Two pieces of one item at one position of the thread, `first` before `second` in the word, by glyphs (start,
    end): None when they share a glyph or leave more than one glyph out (no thread holds both); REVERSED when the
    second stands before the first in the item; else by the glyphs between them and whether a piece of another item
    stands between them in the word:
      DEGENERATE  [0:b] + [b:n] one after the other: the item cut where the thread is and written whole again;
      SKIP        [0:b] + [b+1:n] one after the other: the glyph under the thread left out (oteedy = oteeody - o);
      SANDWICH    a piece of another item between the two (okedy = oke | d | y around okey; the glyph under the
                  thread may be left out too).
    """
    (s1, e1), (s2, e2) = first, second
    if s1 < e2 and s2 < e1:
        return None
    if s1 > s2:
        return REVERSED
    gap = s2 - e1
    if gap > 1:
        return None
    if not consecutive:
        return SANDWICH
    return DEGENERATE if gap == 0 else SKIP


def admitted(spot: Spot, used: tuple[tuple[int, int, int, int], ...], same: frozenset[str]) -> str | None:
    """
    Whether a piece may join the pieces at this position: "" when its item is not among them, the kind when `same`
    allows a second piece of the item (same_item_kind), None when not.
    """
    found = [key for key in used if key[0] == spot.ring and key[1] == spot.place]
    if not found:
        return ""
    if len(found) > 1 or not same:
        return None
    previous = found[0]
    kind = same_item_kind((previous[2], previous[3]), (spot.glyph_start, spot.glyph_end), used[-1] == previous)
    return kind if kind in same else None


@functools.cache
def basic_groups(grouping: str) -> tuple[tuple[int, ...], ...]:
    """The discs of 1|2|3|4 that make each disc of a grouping."""
    return tuple(tuple(sorted({BASIC_DISC[ring] for ring in rings})) for rings in disc_rings(grouping))


def grouped(basic: tuple[Arc | None, ...], grouping: str) -> tuple[Arc | None, ...] | None:
    """The common interval per disc of a grouping from the intervals per disc of 1|2|3|4; None if a disc has none."""
    out: list[Arc | None] = []
    for discs in basic_groups(grouping):
        common: Arc | None = None
        for disc in discs:
            part = basic[disc]
            if part is None:
                continue
            common = part if common is None else meet(common, part)
            if common is None:
                return None
        out.append(common)
    return tuple(out)


def word_compositions(word: Word, cuts: frozenset[str] = ALL_CUTS, mode: str = envelope.MODE, rings: tuple[int, ...] = RINGS) -> list[tuple[envelope.Variant, Composition]]:
    found = envelope.decompose(word, mode, rings)
    return [(variant, composition) for variant in found.variants for composition in compositions(variant, cuts, mode, rings)]


def one_thread_turns(found: list[Composition], grouping: str = "12|34", least: int = 1, most: int | None = None, cuts: frozenset[str] = ALL_CUTS) -> tuple[Arc, ...] | bool:
    """
    The turns (12|34 or another grouping with one turning disc) at which some composition of `least` to `most`
    pieces and cuts within `cuts` spells the word: True for every turn, () for none, else the merged arcs.
    """
    arcs = []
    for composition in found:
        if composition.size < least or (most is not None and composition.size > most) or not composition.cuts <= cuts:
            continue
        got = composition.turns(grouping)
        if got is True:
            return True
        if got:
            arcs.append(got)
    return merged(arcs) if arcs else ()


@dataclass(frozen=True, slots=True)
class State:
    """A state of the walk over pieces: the arc still common to the current position of the thread, its pieces in
    order (ring, place, first glyph, last glyph + 1), the path."""

    common: Arc | None
    items: tuple[tuple[int, int, int, int], ...]
    path: tuple = ()


@dataclass(slots=True)
class States:
    """The fewest positions so far and the states that reach it, none inside another; strict: a state dominates
    only one with the same pieces (when two pieces of one item may share the thread, a piece used can open a pair)."""

    count: int
    states: list[State]
    strict: bool = False

    def add(self, count: int, state: State) -> None:
        if count > self.count:
            return
        if count < self.count:
            self.count, self.states = count, []
        for other in self.states:
            if covers(other, state, self.strict):
                return
        self.states = [other for other in self.states if not covers(state, other, self.strict)]
        self.states.append(state)


def covers(a: State, b: State, strict: bool = False) -> bool:
    """a dominates b: its common arc holds b's and it has used no item b has not (strict: the same pieces)."""
    if strict and a.items != b.items:
        return False
    if not set(a.items) <= set(b.items):
        return False
    if a.common is None:
        return True
    return b.common is not None and inside(b.common, a.common)


def inside(small: Arc, big: Arc) -> bool:
    lo = (small[0] - big[0]) % 360
    return lo + (small[1] - small[0]) <= (big[1] - big[0]) + 1e-6


INFINITE = 10**9


def start_states() -> States:
    return States(0, [State(None, ())])


def placed_arc(spot: Spot, grouping: str, turns: tuple[float, ...]) -> Arc:
    disc = ring_disc(grouping)[spot.ring]
    return spot.arc if disc == 0 else shifted(spot.arc, turns[disc - 1])


def advance(before: States, variants: tuple[envelope.Variant, ...], grouping: str, turns: tuple[float, ...], cuts: frozenset[str], word: int = 0, keep_path: bool = False, only=None, rings: tuple[int, ...] = RINGS, stay: bool | None = None, same: frozenset[str] = CLEAN) -> States:
    """
    The states after one more word: over every variant and decomposition, every spot of every piece; the thread may
    stay from the word before (items reset at the word boundary). only(variant, bounds_so_far, piece_index, spot)
    restricts the word's pieces (for conditioning); stay True: the thread must stay from the word before for the
    first piece, False: the word starts at a new position. same: the kinds of two pieces of one item allowed at one
    position (same_item_kind; CLEAN = one piece of an item).
    """
    strict = bool(same)
    entering = [State(None if stay is False else state.common, (), state.path) for state in before.states]
    after = States(INFINITE, [], strict)
    for variant in variants:
        size = len(variant.letters)
        options = variant_options(variant.letters, variant.edges, cuts, rings, grouping, turns)
        at: dict[int, States] = {0: States(before.count, entering, strict)}
        for start in range(size):
            here = at.get(start)
            if here is None or not here.states:
                continue
            for end, spot, placed in options[start]:
                if only is not None and not only(variant, start, end, spot):
                    continue
                there = at.setdefault(end, States(INFINITE, [], strict))
                for state in here.states:
                    step = (word, variant.number, start, end, spot) if keep_path else None
                    common = None if admitted(spot, state.items, same) is None else meet(state.common, placed)
                    if stay and start == 0 and (state.common is None or common is None):
                        continue
                    if state.common is not None and common is not None:
                        path = state.path + ((step, False),) if keep_path else ()
                        there.add(here.count, State(common, state.items + (spot.key,), path))
                    else:
                        path = state.path + ((step, True),) if keep_path else ()
                        there.add(here.count + 1, State(placed, (spot.key,), path))
        done = at.get(size)
        if done is not None:
            for state in done.states:
                after.add(done.count, state)
    return after


@functools.lru_cache(maxsize=4096)
def variant_options(letters: tuple[str, ...], edges: tuple[tuple[int, ...], ...], cuts: frozenset[str], rings: tuple[int, ...], grouping: str, turns: tuple[float, ...]) -> tuple[tuple[tuple[int, Spot, Arc], ...], ...]:
    """Per position of a variant: every (end, spot, interval placed at the turns) its pieces offer."""
    return tuple(
        tuple((end, spot, placed_arc(spot, grouping, turns)) for end in edges[start] for spot in spots(letters[start:end], cuts, rings=rings))
        for start in range(len(letters))
    )


def fewest_positions(variants: tuple[envelope.Variant, ...], grouping: str = "12|34", turns: tuple[float, ...] = (0.0,), cuts: frozenset[str] = PROTOTYPE_CUTS, rings: tuple[int, ...] = RINGS, same: frozenset[str] = CLEAN) -> int | None:
    """The fewest positions of the thread that spell one word at fixed turns; None when no decomposition exists."""
    got = advance(start_states(), variants, grouping, turns, cuts, rings=rings, same=same)
    return None if not got.states else got.count


@dataclass(frozen=True, slots=True)
class LineWalk:
    """
    The fewest positions over a line at fixed turns: positions, the words skipped (no decomposition), one path, and of
    the skipped those that hold a sign off the wheel (a bench gallows ...; envelope.off_wheel) with its signs.
    """

    positions: int
    skipped: tuple[int, ...]
    path: tuple
    off_wheel: tuple[tuple[int, tuple[str, ...]], ...] = ()


def line_walk(line: list[tuple[envelope.Variant, ...]], grouping: str = "12|34", turns: tuple[float, ...] = (0.0,), cuts: frozenset[str] = PROTOTYPE_CUTS, keep_path: bool = False, rings: tuple[int, ...] = RINGS, same: frozenset[str] = CLEAN) -> LineWalk:
    """
    The fewest positions of the thread for the words of a line in order (the thread may stay across words); a word
    without any decomposition is skipped and the state passes it unchanged.
    """
    states = start_states()
    skipped = []
    for k, variants in enumerate(line):
        after = advance(states, variants, grouping, turns, cuts, k, keep_path, rings=rings, same=same)
        if not after.states:
            skipped.append(k)
            continue
        states = after
    best = states.states[0]
    off = tuple((k, signs) for k in skipped if (signs := envelope.off_wheel(line[k])))
    return LineWalk(states.count, tuple(skipped), best.path, off)


def movement_walk(line: list[tuple[envelope.Variant, ...]], delta: float, cuts: frozenset[str] = PROTOTYPE_CUTS, least: int = 2, most: int = 4, grouping: str = "12|34", rings: tuple[int, ...] = RINGS) -> tuple[float, tuple[int, ...], list]:
    """
    The prototype's walk (page_walk.walk), exact: over the line the chain of pieces with the least movement of the
    thread between consecutive intervals (gap), plus 0.001 a piece (ties toward fewer pieces); decompositions of
    `least` to `most` pieces. Returns the cost in degrees (with the 0.001s), the skipped words, the path.
    """
    turns = (delta,)
    states: dict = {None: (0.0, [])}
    skipped = []
    for w, variants in enumerate(line):
        new: dict = {}
        for variant in variants:
            for bounds in variant.walk(0, (0,)):
                if not least <= len(bounds) - 1 <= most:
                    continue
                options = [spots(variant.letters[a:b], cuts, rings=rings) for a, b in zip(bounds, bounds[1:])]
                if any(not found for found in options):
                    continue
                layer = dict(states)
                for k, found in enumerate(options):
                    nxt: dict = {}
                    for key, (cost, path) in layer.items():
                        for spot in found:
                            placed = placed_arc(spot, grouping, turns)
                            c = cost + (0.0 if key is None else gap(key[1], placed)) + 0.001
                            nk = ((w, variant.number, bounds, k, spot), placed)
                            if nk not in nxt or nxt[nk][0] > c:
                                nxt[nk] = (c, path + [(w, spot, placed)])
                    layer = nxt
                for nk, value in layer.items():
                    last = (None, nk[1])
                    if last not in new or new[last][0] > value[0]:
                        new[last] = value
        if not new:
            skipped.append(w)
            continue
        states = new
    cost, path = min(states.values(), key=lambda value: value[0])
    return cost, tuple(skipped), path


Pair = tuple[Arc | None, Arc | None]


def disc_pairs(found: list[Composition], cuts: frozenset[str] = INNER_CUTS, least: int = 1, grouping: str = "12|34") -> list[Pair]:
    """
    The common intervals (disc 0, disc 1) of every composition of a word under a grouping with one turning disc, of
    `least` or more pieces and cuts within `cuts`; a pair whose two arcs both lie inside another's is left out (it
    spells the word at fewer turns and threads, never at more).
    """
    pairs = {
        discs
        for composition in found
        if composition.size >= least and composition.cuts <= cuts and (discs := composition.discs(grouping)) is not None
    }
    return pruned(pairs)


def pruned(regions) -> list:
    """Regions (a tuple of arcs per disc, None = free) without those that lie inside another, disc by disc."""
    ordered = sorted(regions, key=lambda region: -sum(360.0 if part is None else part[1] - part[0] for part in region))
    kept: list = []
    for region in ordered:
        if not any(all(part_inside(mine, theirs) for mine, theirs in zip(region, other)) for other in kept):
            kept.append(region)
    return kept


def part_inside(small: Arc | None, big: Arc | None) -> bool:
    if big is None:
        return True
    return small is not None and inside(small, big)


def turn_arcs(pairs: list[Pair]) -> tuple[Arc, ...] | bool:
    """The turns delta (one turning disc) at which some pair spells the word: True = every turn, () = none."""
    arcs = []
    for a, b in pairs:
        if a is None or b is None:
            return True
        arcs.append(arc(a[0] - b[1], a[1] - b[0]))
    return merged(arcs) if arcs else ()


def thread_arcs(pairs: list[Pair], delta: float) -> tuple[Arc, ...]:
    """The angles theta of the thread that spell the word from one thread at the turn delta (merged arcs)."""
    found = []
    for a, b in pairs:
        if b is None:
            found.append(a)
        elif a is None:
            found.append(shifted(b, delta))
        elif (common := meet(a, shifted(b, delta))) is not None:
            found.append(common)
    return merged(found) if found else ()


def arcs_meet(first: tuple[Arc, ...], second: tuple[Arc, ...]) -> tuple[Arc, ...]:
    found = [common for x in first for y in second if (common := meet(x, y)) is not None]
    return merged(found) if found else ()


def holds_at(turns: tuple[Arc, ...] | bool, delta: float) -> bool:
    if turns is True:
        return True
    return any((delta - lo) % 360 <= hi - lo + 1e-9 for lo, hi in turns or ())


def count_profile(sets: list[tuple[Arc, ...] | bool]) -> list[tuple[float, float, int]]:
    """
    The number of words spelled from one thread as a function of the turn, exact: the arcs between consecutive
    boundaries of the words' turn arcs, as (from, to, count) in degrees of delta in [-180, 180).
    """
    always = sum(found is True for found in sets)
    arcs = [part for found in sets if found not in (True, False) for part in found]
    edges = sorted({signed(edge) for part in arcs for edge in part} | {-180.0})
    out = []
    for lo, hi in zip(edges, edges[1:] + [180.0]):
        if hi - lo < 1e-9:
            continue
        middle = (lo + hi) / 2
        count = always + sum(holds_at(found, middle) for found in sets if found not in (True, False))
        if out and out[-1][2] == count:
            out[-1] = (out[-1][0], hi, count)
        else:
            out.append((lo, hi, count))
    return out


def longest_run(theta: list[tuple[Arc, ...]]) -> tuple[int, int]:
    """The longest run of consecutive words with one common angle of the thread: (length, first word)."""
    best = (0, -1)
    for first in range(len(theta)):
        common = theta[first]
        length = 0
        while common and first + length < len(theta):
            length += 1
            if first + length < len(theta):
                common = arcs_meet(common, theta[first + length])
        if length > best[0]:
            best = (length, first)
    return best


GRID_STEP = 2.0


def grid_indices(lo: float, hi: float, step: float = GRID_STEP) -> list[int]:
    """The points -180 + k * step of a grid of turns that lie on the arc [lo, hi]."""
    count = round(360 / step)
    first = math.ceil((lo + 180) / step - 1e-9)
    last = math.floor((hi + 180) / step + 1e-9)
    return [k % count for k in range(first, last + 1)][:count]


def two_turn_raster(regions: list[tuple[Arc | None, Arc | None, Arc | None]], step: float = GRID_STEP):
    """
    A grouping with two turning discs: the points (delta1, delta2) of a grid of `step` degrees at which some region
    (common arcs of discs 0, 1, 2) spells the word, as a boolean array [delta1, delta2] (index k = -180 + k * step).
    Exact at every point: per value of delta1, the arc of delta2 (the module, One thread).
    """
    import numpy as np

    count = round(360 / step)
    out = np.zeros((count, count), dtype=bool)
    for d0, d1, d2 in regions:
        rows = grid_indices(*arc(d0[0] - d1[1], d0[1] - d1[0]), step) if d0 is not None and d1 is not None else range(count)
        for k in rows:
            delta1 = -180 + k * step
            if d1 is None:
                common = d0
            elif d0 is None:
                common = shifted(d1, delta1)
            elif (common := meet(d0, shifted(d1, delta1))) is None:
                continue
            if d2 is None or common is None:
                out[k, :] = True
            else:
                out[k, grid_indices(common[0] - d2[1], common[1] - d2[0], step)] = True
    return out


def forward(line: list[tuple[envelope.Variant, ...]], grouping: str = "12|34", turns: tuple[float, ...] = (0.0,), cuts: frozenset[str] = PROTOTYPE_CUTS, rings: tuple[int, ...] = RINGS, same: frozenset[str] = CLEAN) -> list[States]:
    """The states before every word of a line and after the last (len + 1); a word without decomposition passes them."""
    out = [start_states()]
    for k, variants in enumerate(line):
        after = advance(out[-1], variants, grouping, turns, cuts, k, rings=rings, same=same)
        out.append(after if after.states else out[-1])
    return out


def optimum_with(line: list[tuple[envelope.Variant, ...]], states: list[States], at: int, grouping: str, turns: tuple[float, ...], cuts: frozenset[str], only=None, stay: bool | None = None, rings: tuple[int, ...] = RINGS, same: frozenset[str] = CLEAN) -> int | None:
    """The fewest positions of the line when word `at` is restricted (only, stay); None when it cannot be spelled so."""
    current = advance(states[at], line[at], grouping, turns, cuts, at, only=only, rings=rings, stay=stay, same=same)
    if not current.states:
        return None
    for k in range(at + 1, len(line)):
        after = advance(current, line[k], grouping, turns, cuts, k, rings=rings, same=same)
        if after.states:
            current = after
    return current.count


def positions(path: tuple, grouping: str = "12|34", turns: tuple[float, ...] = (0.0,)) -> list[dict]:
    """
    The positions of the thread along a path of line_walk(keep_path=True): per position the common arc of theta, the
    places of the row under it (drawn register) and its pieces (word, letters span, spot).
    """
    out: list[dict] = []
    for step, new in path:
        word, variant, start, end, spot = step
        placed = placed_arc(spot, grouping, turns)
        if new or not out:
            out.append({"theta": placed, "pieces": []})
        else:
            out[-1]["theta"] = meet(out[-1]["theta"], placed)
        out[-1]["pieces"].append((word, variant, start, end, spot))
    for position in out:
        position["row"] = row_names(position["theta"])
    return out


def row_names(theta: Arc) -> list[str]:
    """The places of the row under an arc of theta; in a gap between places the nearest, marked ~."""
    under = row_under(theta)
    if under:
        return [row_place(p) for p in under]
    middle = (theta[0] + (theta[1] - theta[0]) / 2) % 360
    nearest = min(range(data.ROW_ITEMS), key=lambda p: min(abs(signed(middle - edge)) for edge in (data.row()[p].start, data.row()[p].end)))
    return [f"~{row_place(nearest)}"]
