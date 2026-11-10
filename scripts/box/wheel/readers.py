"""
Readers of a line of text off the wheel: hypotheses about the scribe, not facts about the wheel.

What a thread crosses and cuts is box.wheel.cut; which pieces spell a word from one thread, and at which turns of the
discs, is box.wheel.thread. Everything here adds a choice nobody has shown the scribe to make: the greedy reader takes
the longest piece from the left or the right and breaks ties lazily or by single letters of the row; the walks look
for the fewest positions of the thread (or the least movement) over a word or a line. A verdict reached with them
holds under that choice only and says so. Moved out of box.wheel.thread on 10 Nov 2026, the code unchanged.
"""

from __future__ import annotations

import functools
from box.wheel import envelope
from box.wheel.arcs import Arc
from box.wheel.arcs import gap
from box.wheel.arcs import meet
from box.wheel.thread import LEFT
from box.wheel.thread import Spot
from dataclasses import dataclass
from box.wheel.arcs import shifted
from box.wheel.thread import BASIC
from box.wheel.thread import CLEAN
from box.wheel.thread import RIGHT
from box.wheel.thread import RINGS
from box.wheel.thread import spots
from box.wheel.thread import inside
from box.wheel.thread import grouped
from box.wheel.thread import admitted
from box.wheel.thread import ring_disc
from box.wheel.thread import row_names
from box.wheel.thread import BASIC_DISC
from box.wheel.thread import Composition
from box.wheel.thread import PROTOTYPE_CUTS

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
