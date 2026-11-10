"""
NOT A FACT ABOUT THE WHEEL: solvers, readers and plants for hypotheses about how the discs move between the words of
a line (fewest moves, a step that prescribes them, a setting that holds, the lazy reader). What a line crosses and
cuts is box.wheel.cut, which pieces one thread spells is box.wheel.thread; a verdict reached with this module holds
under its choices only (box.wheel.readers says the same of the greedy reader and the walks).

Moves of the discs of the wheel of f57v between the words of a line, the thread standing and the discs turning
(RemoteFox 8 Nov 2026: "no, tak holt budeme muset predpokladat ze se toci vsechny 4. nebo tri."; "resic to nemuze
random stridat ze ... musis zformovat hypotezu i o podvrstve; ze treba pokud je tady v tomhle kruhu u zobacku neco,
tak beres jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak"). The last layer only:
no letter, no key, no copy of the row.

Position  where the thread crosses a disc, as an angle of the disc's own drawing (box.wheel.thread, Interval). A word
          spelled from one position (box.wheel.thread.compositions under a grouping) needs a box: per disc one interval
          (Composition.discs), None for a disc it does not use. Turning a disc by delta (clockwise positive) moves its
          position by -delta. With a free thread "all four turn" and "three turn, ring 1 stands" read the same.
Shape     one way to spell a word: the box it needs on entry, the box it leaves (the same unless a disc turns inside
          the word), the turns inside it, its pieces. A word's shapes are pruned: a shape whose boxes lie inside
          another's that has no more pieces and turns inside is dropped (it never gives fewer moves or pieces).
          Turns inside a word (inner_shapes) only for a word that no division spells from one position; one piece of
          an item per position of a disc (thread.admitted).
Free      solve_free: the fewest moves over a line, then the fewest pieces (else compositions letter by letter win,
          which four discs allow nearly always). Before every word each disc stands (its interval narrows by the
          word's) or turns (one move, its interval starts afresh from the word's); a disc the word does not use costs
          nothing; the first use of a disc in the line is free (the setting at the start). Exact on intervals:
          states (interval per disc, moves, pieces); A dominates B when (moves_A + e, pieces_A) <= (moves_B,
          pieces_B), e the discs where A's interval does not hold B's (A turns each of them once at its next use and
          from there holds B's interval). The bound: a solution found with a narrow beam first; no state with more
          moves than that bound can end below it. Intervals are interned per disc (DiscArcs): a word of a thousand
          shapes brings some twenty arcs a disc, so a meet is computed once per pair of ids, equal states are merged
          by one integer key and holding is read from a small matrix (Holding). holds(): what is the same in every
          solution with the fewest moves
          (a forced turn or stand of a disc before a word, the split, the rings, the composition), by solving again
          with the word restricted to the opposite.
Step      solve_step: a step prescribes, before every word but the first, per disc a turn in degrees or None (a free
          turn: the disc's position after it is a new unknown, e.g. at a line break for the discs the step does not
          carry), and optionally a choice (Shape, WheelState) -> bool: which shapes a word may take at a state of the
          wheel (evaluated in cells: every interval split at the glyph edges of its disc's rings, the state taken at
          the middle of a cell; a condition on what a beak points at is exact to the width of a cell). Free are only
          the unknowns. The setting that writes the most words, exact: word by word the states (the interval of every
          unknown in use, the words written), the word written or not; equal states merged, a state dropped when
          another writes as many with every interval holding its (dominated), and when it cannot reach the count of
          a beam of STEP_BEAM states run first. The words written, and for every other word where it breaks: the
          disc that would have to turn and by how much (degrees, places of the row, quarters), or no position at all.
          One setting of the most words is returned; others with as many are not listed.
State     wheel_state: what lies under the thread on every ring at a setting, and where the beak of every disc points
          (the row place on ring 2 and the glyph of ring 1 at its tip).
Hold      (zadani_sloupec_zobacek 9 Nov 2026, point 2) a setting at the start of a line read from the column of f66r:
          a Pointer binds two discs of 1|2|3|4, the bare v of disc b aimed at a target X in the drawn frame of ring e
          (pos_e - pos_b in X - tip_b, BEAK_ANCHORS), or the thread on the row alone (pos_row in X). hold(): how many
          words from the start of the line can be written while the bound discs stand and the others turn freely
          (their moves are not counted). Exact on intervals: the state is the interval of each bound disc so far
          (None before a word uses it); every composition a word keeps (readers.greedy, ties included) narrows it,
          after every word the beak's arc J_e - J_b must meet X - tip_b; a state whose intervals lie inside
          another's is dropped. A word with no composition (a crack) passes and binds nothing. Where it breaks: the
          word, the disc whose interval it misses (or the beak) and the least turn in places of the row; bind, the
          first word that takes a bound disc in every composition. A target is a cell (cell(): halfway across the
          gaps to the neighbouring glyphs), any pair of discs (the sign checked against geometry_vm.aim). Under a
          grouping of three discs (zadani_mene_disku 9 Nov 19:52, point 5) the bound discs are the grouping's
          (Pointer.discs_in; a beak on its own disc binds nothing) and a word's boxes are Composition.discs.

Nothing is capped.
"""

from __future__ import annotations

import functools
import itertools
from dataclasses import replace
from dataclasses import dataclass
from collections.abc import Callable

import numpy as np

from box.wheel import disc
from box.wheel import thread
from box.wheel import envelope
from box.wheel import geometry_vm
from box.sources import wheel as data

FULL = 360.0
EPSILON = 1e-9
INSIDE = 1e-6
BEAM = 64
STEP_BEAM = 1024
FULL_PRUNE = 1024
CHUNK = 1 << 20
HOLDING_IDS = 8192
MERGE = 1 << 21
QUANTUM = 1e-6
TURN_STEPS = round(360 / QUANTUM)
FULL_KEY = -1
QUARTER = 90.0
OUTSIDE_IN = (data.OUTSIDE_RING, 1, 2, 3, 4, data.CENTRE_RING)
BEAK_ANCHORS = tuple(anchor for anchor in geometry_vm.ANCHORS if (anchor.ring, anchor.place) in ((1, 0), (3, 30), (4, 1)))

Arc = thread.Arc
Box = tuple[Arc | None, ...]


def disc_count(grouping: str) -> int:
    return len(disc.disc_rings(grouping))


@dataclass(frozen=True, slots=True)
class Shape:
    """
    One way to spell a word: its variant and pieces (bounds, spots), the box needed on entry and the box left
    (thread.Composition.discs; None = a disc not used), the turns inside the word and per piece the position of its
    disc it is read at (0 the first, 1 after one turn inside the word).
    """

    variant: envelope.Variant
    bounds: tuple[int, ...]
    spots: tuple[thread.Spot, ...]
    entry: Box
    exit: Box
    inner: int = 0
    turned: tuple[int, ...] = ()

    @property
    def pieces(self) -> int:
        return len(self.spots)

    @property
    def rings(self) -> tuple[int, ...]:
        return tuple(spot.ring for spot in self.spots)

    @property
    def split(self) -> tuple[str, ...]:
        return tuple(envelope.render(self.variant.letters[a:b]) for a, b in zip(self.bounds, self.bounds[1:]))

    def describe(self) -> str:
        parts = []
        for k, (text, spot) in enumerate(zip(self.split, self.spots)):
            mark = "^" if self.turned and self.turned[k] else ""
            parts.append(f"{mark}{text}({spot.label()} [{spot.glyph_start}:{spot.glyph_end}])")
        return " + ".join(parts)

    def order(self, grouping: str) -> str:
        """The order of the pieces' rings: outside in, inside out, one ring, or mixed; '1 a disc' when no disc gives two."""
        depth = [OUTSIDE_IN.index(ring) for ring in self.rings]
        if len(set(depth)) == 1:
            kind = "one ring"
        elif all(a < b for a, b in zip(depth, depth[1:])):
            kind = "outside in"
        elif all(a > b for a, b in zip(depth, depth[1:])):
            kind = "inside out"
        else:
            kind = "mixed"
        of = thread.ring_disc(grouping)
        used = [of[ring] for ring in self.rings]
        return kind + (", 1 a disc" if len(set(used)) == len(used) else "")


def shapes_of(variants: tuple[envelope.Variant, ...], grouping: str, cuts: frozenset[str] = thread.PROTOTYPE_CUTS, same: frozenset[str] = thread.CLEAN, rings: tuple[int, ...] = thread.RINGS) -> list[Shape]:
    """Every shape of a word from one position under a grouping, pruned (the module, Shape)."""
    found = []
    for variant in variants:
        for composition in thread.compositions(variant, cuts, rings=rings, groupings=(grouping,), same=same):
            box = composition.discs(grouping)
            if box is not None:
                found.append(Shape(variant, composition.bounds, composition.spots, box, box))
    return prune(found, disc_count(grouping))


def turned_shapes(shapes: list[Shape], turns: tuple[float, ...]) -> list[Shape]:
    """The shapes with the arcs of every disc d turned by turns[d], pieces kept (a null: the word moved on the wheel)."""
    return [replace(shape, entry=turned_box(shape.entry, turns), exit=turned_box(shape.exit, turns)) for shape in shapes]


def turned_box(box: Box, turns: tuple[float, ...]) -> Box:
    return tuple(None if part is None else thread.shifted(part, turn) for part, turn in zip(box, turns))


def inner_shapes(variants: tuple[envelope.Variant, ...], grouping: str, cuts: frozenset[str] = thread.PROTOTYPE_CUTS, same: frozenset[str] = thread.CLEAN, rings: tuple[int, ...] = thread.RINGS, most: int = 2) -> list[Shape]:
    """
    The shapes of a word with the fewest turns inside it (1, else 2 up to `most`): a disc may take a second position
    inside the word; one piece of an item per position. [] when none spells it with `most` turns.
    """
    of = thread.ring_disc(grouping)
    n = disc_count(grouping)
    for limit in range(1, most + 1):
        found: list[Shape] = []
        for variant in variants:
            letters = variant.letters
            size = len(letters)
            options = [[(end, spot) for end in variant.edges[start] for spot in thread.spots(letters[start:end], cuts, rings=rings)] for start in range(size)]

            def walk(start: int, bounds: tuple, chosen: tuple, turned: tuple, state: tuple, inner: int) -> None:
                if start == size:
                    if inner:
                        entry = tuple(None if s is None else s[0] for s in state)
                        exit_ = tuple(None if s is None else s[1] for s in state)
                        found.append(Shape(variant, bounds, chosen, entry, exit_, inner, turned))
                    return
                for end, spot in options[start]:
                    d = of[spot.ring]
                    here = state[d]
                    if here is None:
                        nxt = ((spot.arc, spot.arc, (spot.key,), 1),)
                        moves = (0,)
                    else:
                        entry, current, keys, count = here
                        nxt, moves = (), ()
                        if thread.admitted(spot, keys, same) is not None and (common := thread.meet(current, spot.arc)) is not None:
                            nxt += ((common if count == 1 else entry, common, keys + (spot.key,), count),)
                            moves += (0,)
                        if inner < limit:
                            nxt += ((entry, spot.arc, (spot.key,), count + 1),)
                            moves += (1,)
                    for new, move in zip(nxt, moves):
                        walk(end, bounds + (end,), chosen + (spot,), turned + (new[3] - 1,), state[:d] + (new,) + state[d + 1 :], inner + move)

            walk(0, (0,), (), (), (None,) * n, 0)
        if found:
            return prune(found, n)
    return []


def arcs_of(boxes: list[Box], n: int) -> tuple[np.ndarray, np.ndarray]:
    """Boxes as arrays: start in [0, 360) and width per disc; a disc not used is the whole circle (width 360)."""
    lo = np.zeros((len(boxes), n))
    width = np.full((len(boxes), n), FULL)
    for k, box in enumerate(boxes):
        for d, part in enumerate(box):
            if part is not None:
                lo[k, d] = part[0] % 360
                width[k, d] = part[1] - part[0]
    return lo, width


def meet_arrays(alo, aw, blo, bw):
    """The common arc of arcs a and b, broadcast (arcs shorter than 180, or the whole circle): start, width, met."""
    a_free = aw >= FULL
    b_free = bw >= FULL
    d = np.mod(blo - alo, 360.0)
    d2 = np.mod(alo - blo, 360.0)
    first = d < aw
    low = np.where(first, d, 0.0)
    high = np.where(first, np.minimum(aw, d + bw), np.where(d2 < bw, np.minimum(aw, bw - d2), -1.0))
    width = high - low
    met = (width > EPSILON) | a_free | b_free
    lo = np.where(a_free, blo, np.where(b_free, alo, np.mod(alo + low, 360.0)))
    width = np.where(a_free, bw, np.where(b_free, aw, width))
    return lo, width, met


def inside_arrays(slo, sw, blo, bw):
    """Arc s lies inside arc b, broadcast (the whole circle holds everything and lies inside nothing else)."""
    return (bw >= FULL) | ((sw < FULL) & (np.mod(slo - blo, 360.0) + sw <= bw + INSIDE))


def prune(shapes: list[Shape], n: int) -> list[Shape]:
    """
    The shapes no other shape dominates: boxes inside, no more pieces, no more turns inside (the module, Shape). Equal
    boxes first (the fewest turns inside, then pieces, kept); above FULL_PRUNE shapes the rest only against the
    undominated of the first FULL_PRUNE (fewest turns inside and pieces, widest): a shape goes only when dominated,
    and a dominated one kept changes no result of the solvers, only their time.
    """
    if not shapes:
        return []
    tables = [DiscArcs() for _ in range(n)]
    elo, ew = arcs_of([s.entry for s in shapes], n)
    xlo, xw = arcs_of([s.exit for s in shapes], n)
    ids = np.hstack([intern_boxes(tables, elo, ew), intern_boxes(tables, xlo, xw)])
    pieces = np.array([s.pieces for s in shapes])
    inner = np.array([s.inner for s in shapes])
    distinct = best_per_state(ids, inner, pieces)
    width = np.hstack([ew, xw])[distinct].sum(axis=1)
    order = distinct[np.lexsort((-width, pieces[distinct], inner[distinct]))]
    holding = Holding(tables + tables, ids)

    def dominates(rows: np.ndarray, earlier: np.ndarray) -> np.ndarray:
        held = holding.missed(rows, earlier) == 0
        return held & (pieces[earlier][None, :] <= pieces[rows][:, None]) & (inner[earlier][None, :] <= inner[rows][:, None])

    if len(order) <= FULL_PRUNE:
        return [shapes[i] for i in first_undominated(order, dominates, 2 * n)]
    head = first_undominated(order[:FULL_PRUNE], dominates, 2 * n)
    rest = order[FULL_PRUNE:]
    out = np.zeros(len(rest), dtype=bool)
    for start in range(0, len(rest), 256):
        out[start : start + 256] = dominates(rest[start : start + 256], head).any(axis=1)
    return [shapes[i] for i in np.concatenate([head, rest[~out]])]


def first_undominated(order: np.ndarray, dominates, columns: int, most: int | None = None) -> np.ndarray:
    """
    The rows of `order` that no earlier row dominates, for a transitive dominance under which no later row dominates
    an earlier one: a row is checked against the rows kept from earlier blocks and the earlier rows of its own block
    (an earlier row dropped is dominated by a kept one, and so would be anything it dominates). dominates(rows,
    earlier) -> bool [rows, earlier]. most: stop after that many kept (a beam).
    """
    block = max(1, min(256, (1 << 22) // max(1, columns * 64)))
    kept_rows = np.zeros(0, dtype=int)
    for first in range(0, len(order), block):
        rows = order[first : first + block]
        out = np.zeros(len(rows), dtype=bool)
        for start in range(0, len(kept_rows), 4096):
            out |= dominates(rows, kept_rows[start : start + 4096]).any(axis=1)
        inside = dominates(rows, rows) & np.tri(len(rows), k=-1, dtype=bool)
        out |= inside.any(axis=1)
        new = rows[~out]
        kept_rows = np.concatenate([kept_rows, new])
        if most is not None and len(kept_rows) >= most:
            return kept_rows[:most]
    return kept_rows


@dataclass
class Slot:
    """
    One word of a line for the solvers: its text, the line it stands on (from 1), the division it is spelled in
    ("as written", "split a|b", "joined a,b") and its shapes ([] = the word is not spelled; inner shapes when no
    division spells it from one position); off_wheel: the signs no output ring holds that keep it from being spelled
    (envelope.off_wheel, a bench gallows ...), () otherwise.
    """

    written: str
    shapes: list[Shape]
    line: int = 0
    division: str = "as written"
    off_wheel: tuple[str, ...] = ()


class DiscArcs:
    """
    The arcs of one disc met in a solve, interned: id -> start in [0, 360) and width; id 0 is the whole circle (a disc
    not used yet). States carry ids, so equal states are found by one integer key, and a meet is computed once per
    pair of ids a word brings (a word of a thousand shapes has some twenty arcs per disc).
    """

    def __init__(self) -> None:
        self.lo = np.array([0.0])
        self.width = np.array([FULL])
        self.index: dict[int, int] = {FULL_KEY: 0}

    def intern(self, lo: np.ndarray, width: np.ndarray) -> np.ndarray:
        shape = np.shape(lo)
        lo = np.mod(np.asarray(lo, dtype=float).ravel(), 360.0)
        width = np.asarray(width, dtype=float).ravel()
        if not len(lo):
            return np.zeros(shape, dtype=np.int64)
        start = np.round(lo / QUANTUM).astype(np.int64) % TURN_STEPS
        keys = np.where(width >= FULL - INSIDE, FULL_KEY, start << 30 | np.round(width / QUANTUM).astype(np.int64))
        unique, first, inverse = np.unique(keys, return_index=True, return_inverse=True)
        ids = np.empty(len(unique), dtype=np.int64)
        new = []
        for j, key in enumerate(unique.tolist()):
            if key not in self.index:
                self.index[key] = len(self.lo) + len(new)
                new.append(first[j])
            ids[j] = self.index[key]
        if new:
            self.lo = np.concatenate([self.lo, lo[new]])
            self.width = np.concatenate([self.width, width[new]])
        return ids[inverse.ravel()].reshape(shape)

    def meet(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """The id of the common arc of every pair (broadcast), -1 where they do not meet."""
        lo, width, met = (np.broadcast_to(x, np.broadcast_shapes(np.shape(a), np.shape(b))) for x in meet_arrays(self.lo[a], self.width[a], self.lo[b], self.width[b]))
        out = np.full(met.shape, -1, dtype=np.int64)
        out[met] = self.intern(lo[met], width[met])
        return out

    def meet_plan(self, states: np.ndarray, arcs: np.ndarray) -> MeetPlan:
        """meet(states[:, None], arcs[None, :]) computed on the distinct ids only, to be read in chunks of states."""
        su, si = np.unique(states, return_inverse=True)
        au, ai = np.unique(arcs, return_inverse=True)
        return MeetPlan(self.meet(su[:, None], au[None, :]), si.ravel(), ai.ravel())

    def arc(self, i: int) -> Arc | None:
        return None if i == 0 else thread.arc(float(self.lo[i]), float(self.lo[i] + self.width[i]))


@dataclass
class MeetPlan:
    table: np.ndarray
    states: np.ndarray
    arcs: np.ndarray
    ok: np.ndarray = None

    def __post_init__(self) -> None:
        self.ok = self.table >= 0

    def rows(self, first: int, last: int) -> np.ndarray:
        return self.table[self.states[first:last]][:, self.arcs]

    def met(self, first: int, last: int, unused: np.ndarray) -> np.ndarray:
        """Whether a state of the chunk meets an option, an option that does not use the disc always [chunk, options]."""
        return self.ok[self.states[first:last]][:, self.arcs] | unused[None, :]

    def pairs(self, states: np.ndarray, options: np.ndarray) -> np.ndarray:
        return self.table[self.states[states], self.arcs[options]]


class Holding:
    """
    Which interval holds which on every disc, for the ids of a set of states, as one small matrix per disc over the
    distinct ids (a dominance test reads it instead of comparing angles).
    """

    def __init__(self, tables: list[DiscArcs], ids: np.ndarray) -> None:
        self.local, self.matrix = [], []
        for d, table in enumerate(tables):
            unique, inverse = np.unique(ids[:, d], return_inverse=True)
            if len(unique) > HOLDING_IDS:
                raise ValueError(f"{len(unique)} distinct intervals on disc {d} in one layer, the holding matrix would not fit")
            lo, width = table.lo[unique], table.width[unique]
            self.local.append(inverse.ravel())
            self.matrix.append(inside_arrays(lo[:, None], width[:, None], lo[None, :], width[None, :]))

    def missed(self, rows: np.ndarray, earlier: np.ndarray) -> np.ndarray:
        """Per pair the number of discs where the earlier state's interval does not hold the row's [rows, earlier]."""
        out = np.zeros((len(rows), len(earlier)), dtype=np.int64)
        for local, matrix in zip(self.local, self.matrix):
            out += ~matrix[local[rows]][:, local[earlier]]
        return out


def gather(tables: list[DiscArcs], ids: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Start and width per disc of rows of ids."""
    lo = np.stack([table.lo[ids[:, d]] for d, table in enumerate(tables)], axis=1)
    width = np.stack([table.width[ids[:, d]] for d, table in enumerate(tables)], axis=1)
    return lo, width


def intern_boxes(tables: list[DiscArcs], lo: np.ndarray, width: np.ndarray) -> np.ndarray:
    return np.stack([table.intern(lo[:, d], width[:, d]) for d, table in enumerate(tables)], axis=1).reshape(len(lo), len(tables))


def best_per_state(ids: np.ndarray, *rank: np.ndarray) -> np.ndarray:
    """The row of every distinct state (row of ids) that is first by `rank` (lexicographic, the first array first)."""
    if not len(ids):
        return np.zeros(0, dtype=np.int64)
    bits = 63 // ids.shape[1]
    if ids.max() >= 1 << bits:
        raise ValueError(f"more than {1 << bits} arcs on one disc, the state key does not fit")
    key = np.zeros(len(ids), dtype=np.int64)
    for d in range(ids.shape[1]):
        key |= ids[:, d].astype(np.int64) << (bits * d)
    order = np.lexsort((*reversed(rank), key))
    ordered = key[order]
    return order[np.r_[True, ordered[1:] != ordered[:-1]]]


@dataclass
class Engine:
    """A line prepared for the free solver: one DiscArcs per disc and per slot its shapes as ids (entry, exit), the
    discs used and turned inside, and the pieces."""

    tables: list[DiscArcs]
    words: list[dict]

    @property
    def n(self) -> int:
        return len(self.tables)


def prepare(slots: list[Slot], n: int) -> Engine:
    tables = [DiscArcs() for _ in range(n)]
    words = []
    for slot in slots:
        elo, ew = arcs_of([s.entry for s in slot.shapes], n)
        xlo, xw = arcs_of([s.exit for s in slot.shapes], n)
        entry, exit_ = intern_boxes(tables, elo, ew), intern_boxes(tables, xlo, xw)
        words.append({"entry": entry, "exit": exit_, "used": entry != 0, "turned": entry != exit_, "pieces": np.array([s.pieces for s in slot.shapes], dtype=np.int64)})
    return Engine(tables, words)


@dataclass
class Layer:
    """The states after a word: interval id per disc, moves, pieces, the state before, the shape, the discs turned (bits)."""

    ids: np.ndarray
    moves: np.ndarray
    pieces: np.ndarray
    prev: np.ndarray
    shape: np.ndarray
    turned: np.ndarray

    def __len__(self) -> int:
        return len(self.moves)

    def take(self, rows: np.ndarray) -> Layer:
        return Layer(self.ids[rows], self.moves[rows], self.pieces[rows], self.prev[rows], self.shape[rows], self.turned[rows])


def start_layer(n: int) -> Layer:
    return Layer(np.zeros((1, n), dtype=np.int64), np.zeros(1, dtype=np.int64), np.zeros(1, dtype=np.int64), np.full(1, -1), np.full(1, -1), np.zeros(1, dtype=np.int64))


def step_layer(before: Layer, engine: Engine, k: int, bound: int | None, beam: int | None = None, allowed: np.ndarray | None = None, force: tuple[int, bool] | None = None) -> Layer:
    """
    The states after word k (the module, Free): every state with every allowed shape, equal states merged (the
    fewest moves, then pieces), then the dominated dropped. bound: states with more moves go; beam: keep only the
    best `beam` states (an upper bound, not exact); force (disc, turned): only transitions where that disc turns before
    the word (True) or does not (False).
    """
    n = engine.n
    word = engine.words[k]
    choice = np.arange(len(word["pieces"])) if allowed is None else np.flatnonzero(allowed)
    entry, exit_, used_all, turned_all = word["entry"][choice], word["exit"][choice], word["used"][choice], word["turned"][choice]
    parts = []
    plans = [table.meet_plan(before.ids[:, d], entry[:, d]) for d, table in enumerate(engine.tables)]
    per = max(1, CHUNK // max(1, len(choice) * n))
    for first in range(0, len(before), per):
        state = before.ids[first : first + per]
        new = np.empty((len(state), len(choice), n), dtype=np.int64)
        turn = np.zeros((len(state), len(choice), n), dtype=bool)
        for d in range(n):
            met = plans[d].rows(first, first + per)
            used = used_all[None, :, d]
            free = (state[:, d] == 0)[:, None]
            missed = met < 0
            turn[:, :, d] = used & ~free & missed
            take_exit = used & (free | missed | turned_all[None, :, d])
            new[:, :, d] = np.where(used, np.where(take_exit, exit_[None, :, d], met), state[:, d][:, None])
        moves = before.moves[first : first + per, None] + turn.sum(axis=2)
        keep = np.ones(moves.shape, dtype=bool)
        if bound is not None:
            keep &= moves <= bound
        if force is not None:
            d, turned = force
            keep &= turn[:, :, d] == turned
        si, oi = np.nonzero(keep)
        if not len(si):
            continue
        bits = (turn[si, oi] * (1 << np.arange(n))).sum(axis=1)
        found = Layer(new[si, oi], moves[si, oi], before.pieces[first + si] + word["pieces"][choice[oi]], si + first, choice[oi], bits)
        parts = merged_free([*parts, found.take(best_per_state(found.ids, found.moves, found.pieces))], n, MERGE)
    if not parts:
        return Layer(np.zeros((0, n), dtype=np.int64), *(np.zeros(0, dtype=np.int64) for _ in range(5)))
    layer = merged_free(parts, n, 0)[0]
    _, width = gather(engine.tables, layer.ids)
    order = np.lexsort((-width.sum(axis=1), layer.pieces, layer.moves))
    if beam is not None:
        order = order[: beam * 8]
    layer = layer.take(order)
    return layer.take(undominated(Holding(engine.tables, layer.ids), layer.moves, layer.pieces, beam))


def merged_free(parts: list[Layer], n: int, most: int) -> list[Layer]:
    """The parts as one layer of distinct states (the fewest moves, then pieces; no more than n moves above the least) once they hold more than `most` rows."""
    if sum(len(part) for part in parts) <= most:
        return parts
    layer = Layer(*(np.concatenate(x) for x in zip(*((p.ids, p.moves, p.pieces, p.prev, p.shape, p.turned) for p in parts))))
    layer = layer.take(np.flatnonzero(layer.moves <= layer.moves.min() + n))
    return [layer.take(best_per_state(layer.ids, layer.moves, layer.pieces))]


def undominated(holding: Holding, moves: np.ndarray, pieces: np.ndarray, beam: int | None = None) -> np.ndarray:
    """The states (sorted by moves, pieces, widest first) no earlier state dominates (the module, Free)."""

    def dominates(rows: np.ndarray, earlier: np.ndarray) -> np.ndarray:
        total = moves[earlier][None, :] + holding.missed(rows, earlier)
        mine = moves[rows][:, None]
        return (total < mine) | ((total == mine) & (pieces[earlier][None, :] <= pieces[rows][:, None]))

    return first_undominated(np.arange(len(moves)), dominates, len(holding.local), beam)


@dataclass
class FreeSolution:
    """
    The fewest moves over a line: moves between words, pieces, turns inside words, the slots skipped (not spelled),
    the path (per slot its shape index or -1 and the discs turned before it), the engine and the layers (for holds()).
    """

    grouping: str
    slots: list[Slot]
    moves: int
    pieces: int
    inner: int
    skipped: tuple[int, ...]
    path: list[tuple[int, int]]
    engine: Engine
    layers: list[Layer]

    def shape(self, k: int) -> Shape | None:
        index = self.path[k][0]
        return None if index < 0 else self.slots[k].shapes[index]

    def turned_before(self, k: int) -> tuple[int, ...]:
        bits = self.path[k][1]
        return tuple(d for d in range(disc_count(self.grouping)) if bits >> d & 1)

    def segments(self) -> list[list[Arc | None]]:
        """
        Per word the interval of every disc's position at that word: the intersection over the run of words between
        the disc's turns (a disc stands between them); None where the line never uses the disc.
        """
        n = disc_count(self.grouping)
        out: list[list[Arc | None]] = [[None] * n for _ in self.slots]
        for d in range(n):
            runs: list[list[int]] = []
            common: list[Arc | None] = []
            for k in range(len(self.slots)):
                shape = self.shape(k)
                if shape is None or shape.entry[d] is None:
                    continue
                if not runs or d in self.turned_before(k):
                    runs.append([k])
                    common.append(shape.entry[d])
                else:
                    runs[-1].append(k)
                    common[-1] = thread.meet(common[-1], shape.entry[d])
                if shape.exit[d] != shape.entry[d]:
                    runs.append([k])
                    common.append(shape.exit[d])
            for r, run in enumerate(runs):
                last = runs[r + 1][0] if r + 1 < len(runs) else len(self.slots)
                first = 0 if r == 0 else run[0]
                for k in range(first, last):
                    out[k][d] = common[r]
        return out

    def turn_of(self, k: int, d: int) -> Arc | None:
        """The turn (clockwise, degrees) disc d makes before word k: old position minus new, as an arc of turns."""
        seg = self.segments()
        if k == 0 or seg[k][d] is None or seg[k - 1][d] is None:
            return None
        old, new = seg[k - 1][d], seg[k][d]
        return thread.arc(old[0] - new[1], old[1] - new[0])


def solve_free(slots: list[Slot], grouping: str, beam: int = BEAM) -> FreeSolution:
    """The fewest moves over a line, then the fewest pieces (the module, Free)."""
    engine = prepare(slots, disc_count(grouping))
    bound = int(run_layers(engine, None, beam)[-1].moves.min()) if beam else None
    layers = run_layers(engine, bound, None)
    return finish(slots, grouping, engine, layers)


def run_layers(engine: Engine, bound: int | None, beam: int | None, start: Layer | None = None, first: int = 0, restrict: tuple | None = None) -> list[Layer]:
    """The layers from slot `first` on (a slot without shapes passes the states on); restrict = (slot, allowed, force)."""
    layers = [start if start is not None else start_layer(engine.n)]
    for k in range(first, len(engine.words)):
        if not len(engine.words[k]["pieces"]):
            layers.append(passed(layers[-1]))
            continue
        allowed, force = (restrict[1], restrict[2]) if restrict is not None and restrict[0] == k else (None, None)
        layers.append(step_layer(layers[-1], engine, k, bound, beam, allowed, force))
        if not len(layers[-1]):
            break
    return layers


def passed(layer: Layer) -> Layer:
    return Layer(layer.ids, layer.moves, layer.pieces, np.arange(len(layer)), np.full(len(layer), -1), np.zeros(len(layer), dtype=np.int64))


def finish(slots: list[Slot], grouping: str, engine: Engine, layers: list[Layer]) -> FreeSolution:
    last = layers[-1]
    best = int(np.lexsort((last.pieces, last.moves))[0])
    path = []
    index = best
    for k in range(len(slots), 0, -1):
        layer = layers[k]
        path.append((int(layer.shape[index]), int(layer.turned[index])))
        index = int(layer.prev[index])
    path.reverse()
    inner = sum(slots[k].shapes[i].inner for k, (i, _) in enumerate(path) if i >= 0)
    skipped = tuple(k for k, slot in enumerate(slots) if not slot.shapes)
    return FreeSolution(grouping, slots, int(last.moves[best]), int(last.pieces[best]), inner, skipped, path, engine, layers)


def least_moves(solution: FreeSolution, k: int, allowed: np.ndarray | None = None, force: tuple[int, bool] | None = None) -> int | None:
    """The fewest moves of the line with slot k restricted; None when nothing spells it so."""
    layers = run_layers(solution.engine, solution.moves, None, solution.layers[k], k, (k, allowed, force))
    if len(layers) < len(solution.slots) - k + 1 or not len(layers[-1]):
        return None
    return int(layers[-1].moves.min())


@dataclass(frozen=True)
class Held:
    """What is the same at a word in every solution with the fewest moves: per disc 'turns' / 'stands' / 'either',
    and whether the split, the rings of the pieces and the composition are forced."""

    discs: tuple[str, ...]
    split: bool
    rings: bool
    composition: bool


def holds(solution: FreeSolution, k: int) -> Held | None:
    """By solving again with the word restricted to the opposite of the best path (the module, Free)."""
    shape = solution.shape(k)
    if shape is None:
        return None
    n = disc_count(solution.grouping)
    slot = solution.slots[k]
    turned = solution.turned_before(k)
    discs = []
    for d in range(n):
        if shape.entry[d] is None:
            discs.append("-")
            continue
        other = least_moves(solution, k, force=(d, d not in turned))
        discs.append(("turns" if d in turned else "stands") if other is None or other > solution.moves else "either")

    def forced(same) -> bool:
        allowed = np.array([not same(s) for s in slot.shapes])
        other = least_moves(solution, k, allowed=allowed) if allowed.any() else None
        return other is None or other > solution.moves

    return Held(
        tuple(discs),
        forced(lambda s: s.split == shape.split),
        forced(lambda s: s.rings == shape.rings),
        forced(lambda s: s.split == shape.split and s.spots == shape.spots),
    )


@dataclass(frozen=True)
class Step:
    """
    A step (the module, Step): turns(k) per disc the turn before word k >= 1 (degrees clockwise, None = a free turn);
    choice(shape, state) whether a word may take a shape at a state of the wheel (None = every shape).
    """

    name: str
    turns: Callable[[int], tuple[float | None, ...]]
    choice: Callable[[Shape, "WheelState"], bool] | None = None


@dataclass
class StepSolution:
    """
    The setting that writes the most words: per unknown its interval, the words written with their shape, and per
    word the position interval of every disc, the turns that carry an unknown to it (offsets) and the unknowns. One
    setting of the most words is kept; others with as many are not searched for.
    """

    grouping: str
    slots: list[Slot]
    written: dict[int, int]
    region: list[Arc | None]
    unknowns: list[tuple[int, ...]]
    offsets: list[tuple[float, ...]]

    def position(self, k: int, d: int) -> Arc | None:
        part = self.region[self.unknowns[k][d]]
        return None if part is None else thread.shifted(part, -self.offsets[k][d])

    def breaks(self, k: int) -> tuple[int, list[tuple[int, Arc]], Shape | None]:
        """
        Why word k is not written at the setting: the shape needing the fewest discs turned, then the least turn;
        (discs to turn, [(disc, turn arc clockwise)], shape); (-1, [], None) when the word has no shape at all.
        """
        best: tuple | None = None
        for shape in self.slots[k].shapes:
            if shape.inner:
                continue
            need = []
            for d, part in enumerate(shape.entry):
                here = self.position(k, d)
                if part is None or here is None or thread.meet(here, part) is not None:
                    continue
                need.append((d, thread.arc(here[0] - part[1], here[1] - part[0])))
            size = sum(min(abs(thread.signed(a[0])), abs(thread.signed(a[1]))) for _, a in need)
            key = (len(need), size, shape.pieces)
            if best is None or key < best[0]:
                best = (key, need, shape)
        if best is None:
            return -1, [], None
        return len(best[1]), best[1], best[2]


def unknowns_of(step: Step, size: int, n: int) -> tuple[list[tuple[int, ...]], list[tuple[float, ...]], int]:
    """Per word the unknown of every disc and the turn since that unknown began; the number of unknowns."""
    current = list(range(n))
    offset = [0.0] * n
    count = n
    unknowns, offsets = [], []
    for k in range(size):
        if k:
            for d, turn in enumerate(step.turns(k)):
                if turn is None:
                    current[d] = count
                    offset[d] = 0.0
                    count += 1
                else:
                    offset[d] += turn
        unknowns.append(tuple(current))
        offsets.append(tuple(offset))
    return unknowns, offsets, count


def cells(shape: Shape, grouping: str) -> list[Box]:
    """The entry box of a shape split at the glyph edges of the rings of every disc (the module, Step)."""
    parts = []
    for d, part in enumerate(shape.entry):
        if part is None:
            parts.append([None])
            continue
        edges = sorted({e for e in disc_edges(grouping, d) if 0 < (e - part[0]) % 360 < part[1] - part[0]}, key=lambda e: (e - part[0]) % 360)
        cuts = [part[0]] + [part[0] + (e - part[0]) % 360 for e in edges] + [part[1]]
        parts.append([thread.arc(a, b) for a, b in zip(cuts, cuts[1:]) if b - a > EPSILON])
    return [tuple(box) for box in itertools.product(*parts)]


_EDGES: dict = {}


def disc_edges(grouping: str, d: int) -> list[float]:
    key = (grouping, d)
    if key not in _EDGES:
        rings = disc.disc_rings(grouping)[d]
        _EDGES[key] = sorted({edge % 360 for ring in rings for item in thread.glyph_items(ring) for g in item.glyphs for edge in (g.start, g.end)})
    return _EDGES[key]


def chosen_boxes(slot: Slot, grouping: str, choice) -> list[tuple[int, Box]]:
    """(shape index, box) of every one-position shape of a word, cut to the cells where the choice allows it."""
    out = []
    for i, shape in enumerate(slot.shapes):
        if shape.inner:
            continue
        if choice is None:
            out.append((i, shape.entry))
            continue
        for box in cells(shape, grouping):
            state = wheel_state(tuple(None if part is None else (part[0] + (part[1] - part[0]) / 2) % 360 for part in box), grouping)
            if choice(shape, state):
                out.append((i, box))
    return out


def solve_step(slots: list[Slot], grouping: str, step: Step, beam: int = STEP_BEAM) -> StepSolution:
    """
    The setting that writes the most words (the module, Step): word by word the states (the interval of every unknown
    in use, the words written so far), a word written or not; equal states merged, dominated dropped (no more words
    and an interval inside); the bound from a narrow beam first. The region of an unknown no longer in use is
    recovered from the path.
    """
    n = disc_count(grouping)
    unknowns, offsets, count = unknowns_of(step, len(slots), n)
    tables = [DiscArcs() for _ in range(n)]
    words = []
    for k, slot in enumerate(slots):
        found = chosen_boxes(slot, grouping, step.choice)
        lo, width = arcs_of([box for _, box in found], n)
        words.append((np.array([i for i, _ in found], dtype=np.int64), intern_boxes(tables, lo + np.array(offsets[k])[None, :], width)))
    lower = int(step_layers(words, unknowns, tables, None, beam)[-1].count.max()) if beam else None
    layers = step_layers(words, unknowns, tables, lower, None)
    last = layers[-1]
    index = int(np.argmax(last.count))
    written: dict[int, int] = {}
    region: list[Arc | None] = [None] * count
    for k in range(len(slots), 0, -1):
        layer = layers[k]
        option = int(layer.option[index])
        if option >= 0:
            options, ids = words[k - 1]
            written[k - 1] = int(options[option])
            for d in range(n):
                if ids[option, d]:
                    u = unknowns[k - 1][d]
                    region[u] = thread.meet(region[u], tables[d].arc(int(ids[option, d])))
        index = int(layer.prev[index])
    return StepSolution(grouping, slots, dict(sorted(written.items())), region, unknowns, offsets)


@dataclass
class StepLayer:
    """The states of solve_step after a word: interval id per disc's unknown in use, words written, the state before, the option taken (-1: not written)."""

    ids: np.ndarray
    count: np.ndarray
    prev: np.ndarray
    option: np.ndarray

    def __len__(self) -> int:
        return len(self.count)

    def take(self, rows: np.ndarray) -> StepLayer:
        return StepLayer(self.ids[rows], self.count[rows], self.prev[rows], self.option[rows])


def step_layers(words: list[tuple[np.ndarray, np.ndarray]], unknowns: list[tuple[int, ...]], tables: list[DiscArcs], lower: int | None, beam: int | None) -> list[StepLayer]:
    """The layers of solve_step; lower: states that cannot reach that many words go; beam: the best `beam` states only."""
    n = len(tables)
    size = len(words)
    layers = [StepLayer(np.zeros((1, n), dtype=np.int64), np.zeros(1, dtype=np.int64), np.full(1, -1), np.full(1, -1))]
    for k, (_, options) in enumerate(words):
        before = layers[-1]
        state = before.ids.copy()
        if k:
            state[:, [d for d in range(n) if unknowns[k][d] != unknowns[k - 1][d]]] = 0
        parts = [StepLayer(state, before.count, np.arange(len(before)), np.full(len(before), -1))]
        plans = [table.meet_plan(state[:, d], options[:, d]) for d, table in enumerate(tables)]
        per = max(1, CHUNK // max(1, len(options) * n))
        unused = options == 0
        for first in range(0, len(state) if len(options) else 0, per):
            met = np.ones((min(per, len(state) - first), len(options)), dtype=bool)
            for d in range(n):
                met &= plans[d].met(first, first + per, unused[:, d])
            si, oi = np.nonzero(met)
            si += first
            new = np.stack([np.where(unused[oi, d], state[si, d], plans[d].pairs(si, oi)) for d in range(n)], axis=1)
            found = StepLayer(new, before.count[si] + 1, si, oi)
            if lower is not None:
                found = found.take(np.flatnonzero(found.count + (size - k - 1) >= lower))
            parts = merged_steps([*parts, found.take(best_per_state(found.ids, -found.count))], MERGE)
        layer = merged_steps(parts, 0)[0]
        if lower is not None:
            layer = layer.take(np.flatnonzero(layer.count + (size - k - 1) >= lower))
        _, width = gather(tables, layer.ids)
        order = np.lexsort((-width.sum(axis=1), -layer.count))
        if beam is not None:
            order = order[: beam * 8]
        layer = layer.take(order)
        layers.append(layer.take(most_written(Holding(tables, layer.ids), layer.count, beam)))
    return layers


def merged_steps(parts: list[StepLayer], most: int) -> list[StepLayer]:
    """The parts as one layer of distinct states (the most words) once they hold more than `most` rows."""
    if sum(len(part) for part in parts) <= most:
        return parts
    layer = StepLayer(*(np.concatenate(x) for x in zip(*((p.ids, p.count, p.prev, p.option) for p in parts))))
    return [layer.take(best_per_state(layer.ids, -layer.count))]


def most_written(holding: Holding, count: np.ndarray, beam: int | None = None) -> np.ndarray:
    """The states (sorted by words written, widest first) no earlier state dominates: as many words, every interval inside."""

    def dominates(rows: np.ndarray, earlier: np.ndarray) -> np.ndarray:
        return (holding.missed(rows, earlier) == 0) & (count[earlier][None, :] >= count[rows][:, None])

    return first_undominated(np.arange(len(count)), dominates, len(holding.local), beam)


@dataclass(frozen=True)
class WheelState:
    """What lies under the thread on every ring (text per ring, '' for a disc with no position) and where every beak points."""

    under: dict[int, str]
    beaks: tuple[str, ...]

    def describe(self) -> str:
        names = {data.OUTSIDE_RING: "dairal", data.CENTRE_RING: "centre"}
        parts = [f"{names.get(r, f'r{r}')} {self.under[r]}" for r in OUTSIDE_IN if self.under.get(r)]
        return "; ".join(parts) + ("; beaks: " + ", ".join(self.beaks) if self.beaks else "")


def under(ring: int, angle: float) -> str:
    """What the thread crosses on a ring at an angle of its drawing: the item with the glyph(s) on it in [], or the gap."""
    out = []
    for cut in disc.cuts_on_ring(list(thread.glyph_items(ring)), ring, angle % 360, 0.0, disc.FRONT):
        if cut.item is None:
            before, after = cut.neighbours
            out.append(f"gap {before.text}|{after.text}")
        else:
            text = lambda units: "".join(unit.eva for unit in units)
            out.append(f"{text(cut.before)}[{text(cut.on)}]{text(cut.after)}")
    return " ".join(out)


def wheel_state(positions: tuple[float | None, ...], grouping: str) -> WheelState:
    """The state at one position per disc (None = a disc with no position): under the thread, and the beaks."""
    of = thread.ring_disc(grouping)
    found = {ring: ("" if positions[of[ring]] is None else under(ring, positions[of[ring]])) for ring in OUTSIDE_IN}
    beaks = []
    for anchor in BEAK_ANCHORS:
        d = of[anchor.ring]
        if positions[d] is None:
            continue
        tip = geometry_vm.anchor_tip(geometry_vm.wheel_items()[anchor.ring][anchor.place])
        aims = []
        for target in (2, 1):
            e = of[target]
            if e == d or positions[e] is None:
                continue
            at = (tip - positions[d] + positions[e]) % 360
            aims.append(f"r{target} {under(target, at)}" if target == 1 else f"row {row_at(at)}")
        if aims:
            beaks.append(f"v r{anchor.ring} (disc {d + 1}) -> " + ", ".join(aims))
    return WheelState(found, tuple(beaks))


def row_at(angle: float) -> str:
    for p, item in enumerate(data.row()):
        if (angle - item.start) % 360 < (item.end - item.start) % 360:
            return thread.row_place(p)
    return "gap"


def middle(part: Arc | None) -> float | None:
    return None if part is None else (part[0] + (part[1] - part[0]) / 2) % 360


def turn_text(part: Arc) -> str:
    """A turn arc (clockwise degrees) in degrees, places of the row and quarters."""
    lo, hi = thread.signed(part[0]), thread.signed(part[0]) + (part[1] - part[0])
    mid = (lo + hi) / 2
    return f"{lo:+.1f}..{hi:+.1f} deg ({mid / thread.CLICK:+.1f} places, {mid / QUARTER:+.2f} quarter)"


@functools.cache
def beak_tip(ring: int) -> float:
    """The angle of the tip of the bare v of a ring (1, 3, 4) in its drawn frame (geometry_vm.anchor_tip)."""
    anchor = next(found for found in BEAK_ANCHORS if found.ring == ring)
    return geometry_vm.anchor_tip(geometry_vm.wheel_items()[anchor.ring][anchor.place])


@dataclass(frozen=True)
class Pointer:
    """What the column sets at the start of a line: the beak of ring `beak` aimed at ring `target`, or (beak None) the thread on ring `target` (the module, Hold)."""

    name: str
    beak: int | None
    target: int

    @property
    def discs(self) -> tuple[int, ...]:
        """The bound discs of 1|2|3|4: (b, e) for a beak, (e,) for the thread."""
        e = thread.BASIC_DISC[self.target]
        return (e,) if self.beak is None else (thread.BASIC_DISC[self.beak], e)

    def allowed(self, target: Arc) -> Arc:
        """The arc of pos_e - pos_b (of pos_e for the thread) that aims at a target arc of ring `target`."""
        return target if self.beak is None else thread.shifted(target, -beak_tip(self.beak))

    def binds(self, grouping: str) -> bool:
        """Whether the pointer binds anything under a grouping: a beak on its own disc points at its own drawing (pointer 1 under 12|3|4)."""
        of = thread.ring_disc(grouping)
        return self.beak is None or of[self.beak] != of[self.target]

    def discs_in(self, grouping: str) -> tuple[int, ...]:
        """
        The bound discs under a grouping (zadani_mene_disku 9 Nov 19:52, point 5): (b, e) for a beak, (e,) for the
        thread; a disc of grouped rings has one frame, the drawing's, so the beak condition is the same.

        Raises:
            ValueError: The beak and its target ring are one disc under the grouping.
        """
        if not self.binds(grouping):
            raise ValueError(f"{self.name}: r{self.beak} and r{self.target} are one disc under {grouping}")
        of = thread.ring_disc(grouping)
        e = of[self.target]
        return (e,) if self.beak is None else (of[self.beak], e)


def disc_names(grouping: str) -> tuple[str, ...]:
    """The discs of a grouping by their rings 1-4 (dairal and the centre left out): r1+r2, r3, r4 for 12|3|4."""
    return tuple("+".join(f"r{r}" for r in sorted(rings) if 1 <= r <= 4) for rings in disc.disc_rings(grouping))


def bound_boxes(found: list[thread.Composition], grouping: str) -> list[Box]:
    """The boxes of a word's compositions under a grouping (Composition.discs), those the grouping cannot spell left out."""
    return [box for box in (c.discs(grouping) for c in found) if box is not None]


POINTERS = (
    Pointer("beak r1 -> row", 1, 2),
    Pointer("beak r3 -> row", 3, 2),
    Pointer("beak r4 -> row", 4, 2),
    Pointer("thread on row", None, 2),
    Pointer("beak r3 -> r1", 3, 1),
    Pointer("beak r4 -> r1", 4, 1),
)
RING_NAMES = ("r1", "r2", "r3", "r4")


@functools.cache
def cell(ring: int, place: int) -> Arc:
    """
    The window of an item (a place of the row, a mark of ring 1) as a person aims at it: from halfway across the gap
    to the glyph before its first glyph to halfway across the gap to the glyph after its last (addendum 9 Nov 18:24; his
    "nastavit zobacek na pismeno easy": the beak is set on the nearest sign, not into the 1.5-3 degrees of its glyph).
    """
    items = thread.glyph_items(ring)
    own = items[place]
    first, last = own.glyphs[0].start, own.glyphs[-1].end
    others = [g for k, found in enumerate(items) if k != place for g in found.glyphs]
    before = min(others, key=lambda g: (first - g.end) % 360)
    after = min(others, key=lambda g: (g.start - last) % 360)
    lo = before.end + thread.signed(first - before.end) / 2
    hi = last + thread.signed(after.start - last) / 2
    return thread.arc(lo, hi)


@dataclass(frozen=True)
class Hold:
    """How far a setting holds: words written before the break (all of them when it holds), the breaking word, the disc that would have to turn ('beak' when both intervals hold but the beak leaves the target), the least turn in places of the row, and the first word every composition of which takes a bound disc (None: no such word)."""

    words: int
    breaker: int | None = None
    disc: str | None = None
    places: float | None = None
    bind: int | None = None


def hold(words: list[list[thread.Composition]], pointer: Pointer, target: Arc, grouping: str = thread.BASIC) -> Hold:
    """How many words of a line, from its start, the setting `pointer` at `target` writes (the module, Hold); under `grouping` the bound discs are the grouping's (Pointer.discs_in)."""
    discs = pointer.discs_in(grouping)
    names = disc_names(grouping)
    allowed = pointer.allowed(target)
    states: list[tuple[Arc | None, ...]] = [(None,) * len(discs)]
    bind = None
    for k, found in enumerate(words):
        boxes = bound_boxes(found, grouping)
        if not boxes:
            continue
        parts = {tuple(box[d] for d in discs) for box in boxes}
        if bind is None and all(any(a is not None for a in part) for part in parts):
            bind = k
        after, least = [], None
        for state in states:
            for part in parts:
                new, miss = narrowed(state, part, discs, allowed, names)
                if new is not None:
                    after.append(new)
                elif least is None or miss[0] < least[0]:
                    least = miss
        if not after:
            return Hold(k, k, least[1], least[0] / thread.CLICK, bind)
        states = widest(after)
    return Hold(len(words), bind=bind)


def hold_moving(words: list[list[thread.Composition]], pointer: Pointer, target: Arc | None, grouping: str = thread.BASIC) -> Hold:
    """
    The thread moves (second addendum 9 Nov 19:01, point 7; RemoteFox 8 Nov 02:22:06 "lita v tom nit"): the bound pair
    may turn together between words, which keeps the beak on its target and moves only the thread, so the setting is
    the mutual angle pos_e - pos_b alone. A word binds it only when every composition it keeps takes both bound discs:
    the angle must lie in J_e - J_b of one of them, and in X - tip_b, for every such word from the start. A word with
    one or none of the two discs passes. Where it breaks: the word and the least turn of the beak in places of the row.
    target None: no column, only whether the words that take both discs share one mutual angle (Fable 19:05, (i)).
    Under `grouping` the pair is the grouping's discs (Pointer.discs_in).

    Raises:
        ValueError: A pointer with one disc (the thread on the row has no mutual angle), or a beak on its own disc.
    """
    if pointer.beak is None:
        raise ValueError(f"{pointer.name} binds one disc; the thread moving leaves it nothing to hold")
    b, e = pointer.discs_in(grouping)
    states: list[Arc | None] = [None if target is None else pointer.allowed(target)]
    bind = None
    for k, found in enumerate(words):
        boxes = bound_boxes(found, grouping)
        if not boxes or any(x[b] is None or x[e] is None for x in boxes):
            continue
        if bind is None:
            bind = k
        angles = {thread.arc(x[e][0] - x[b][1], x[e][1] - x[b][0]) for x in boxes}
        after, least = [], None
        for state in states:
            for angle in angles:
                common = thread.meet(state, angle)
                if common is not None:
                    after.append(common)
                elif least is None or thread.gap(state, angle) < least:
                    least = thread.gap(state, angle)
        if not after:
            return Hold(k, k, "beak", least / thread.CLICK, bind)
        states = [s[0] for s in widest([(a,) for a in after])]
    return Hold(len(words), bind=bind)


def moving_step(pointer: Pointer, rng: np.random.Generator, n: int | None = None, grouping: str = thread.BASIC) -> Step:
    """The bound pair turns together by one angle drawn before every word (the beak stays, the thread moves), every other disc anew."""
    bound = set(pointer.discs_in(grouping))
    n = disc_count(grouping) if n is None else n
    angles: dict[int, float] = {}

    def turns(k: int) -> tuple[float | None, ...]:
        if k not in angles:
            angles[k] = float(rng.uniform(0, 360))
        return tuple(angles[k] if d in bound else None for d in range(n))

    return Step(f"{pointer.name}, the pair turning together", turns)


def narrowed(state: tuple[Arc | None, ...], part: tuple[Arc | None, ...], discs: tuple[int, ...], allowed: Arc, names: tuple[str, ...] = RING_NAMES) -> tuple[tuple[Arc | None, ...] | None, tuple[float, str] | None]:
    """The state after a composition, or None with the least turn (degrees, which disc) that would let it write."""
    new, misses = [], []
    for d, have, need in zip(discs, state, part):
        if need is None:
            new.append(have)
            continue
        common = thread.meet(have, need)
        if common is None:
            misses.append((thread.gap(have, need), names[d]))
        new.append(common)
    if misses:
        return None, (sum(g for g, _ in misses), "+".join(name for _, name in misses))
    if len(discs) == 1:
        beak = new[0]
    elif new[0] is None or new[1] is None:
        beak = None
    else:
        beak = thread.arc(new[1][0] - new[0][1], new[1][1] - new[0][0])
    if beak is not None and thread.meet(beak, allowed) is None:
        return None, (thread.gap(beak, allowed), "beak" if len(discs) == 2 else names[discs[0]])
    return tuple(new), None


def widest(states: list[tuple[Arc | None, ...]]) -> list[tuple[Arc | None, ...]]:
    """
    The states no other holds: a state whose every interval lies inside another state's is dropped; of states inside
    each other (equal within the tolerance of thread.inside) the first is kept.
    """
    unique = list(dict.fromkeys(states))
    return [unique[i] for i in outermost(unique, len(unique[0]))] if unique else []


def pinned_start(rng: np.random.Generator, pointer: Pointer, target: Arc | None, n: int | None = None, grouping: str = thread.BASIC) -> tuple[float | None, ...]:
    """
    The start of a planted line with the bound discs set (the others None, drawn by plant_line): the beak of the
    pointer on a point of `target` drawn uniformly, the reference disc drawn (b or e, by a coin), or the thread on the
    row in `target`; with `target` None both bound discs drawn freely (a start with no relation to the column). The
    discs are the grouping's (Pointer.discs_in).
    """
    discs = pointer.discs_in(grouping)
    positions: list[float | None] = [None] * (disc_count(grouping) if n is None else n)
    if target is None:
        for d in discs:
            positions[d] = float(rng.uniform(0, 360))
        return tuple(positions)
    x = float(rng.uniform(target[0], target[1])) % 360
    if pointer.beak is None:
        positions[discs[0]] = x
        return tuple(positions)
    b, e = discs
    tip = beak_tip(pointer.beak)
    if rng.random() < 0.5:
        positions[b] = float(rng.uniform(0, 360))
        positions[e] = (positions[b] + x - tip) % 360
    else:
        positions[e] = float(rng.uniform(0, 360))
        positions[b] = (positions[e] - x + tip) % 360
    return tuple(positions)


def held_step(pointer: Pointer, n: int | None = None, grouping: str = thread.BASIC) -> Step:
    """The bound discs stand the whole line, every other disc takes a new position before every word."""
    bound = set(pointer.discs_in(grouping))
    n = disc_count(grouping) if n is None else n
    return Step(f"{pointer.name} held", lambda k: tuple(0.0 if d in bound else None for d in range(n)))


PLANT_PIECES = {1: 22, 2: 100, 3: 103, 4: 36, 5: 26}
SLIP = 0.04


@functools.cache
def plant_spots(cuts: frozenset[str] = thread.PROTOTYPE_CUTS) -> tuple:
    """Every spot of the wheel a plant may take (no numbered sign, no bench opener), as (spots, lo, width) arrays."""
    found = [
        spot
        for letters, spots in thread.spot_index().items()
        for spot in spots
        if spot.cut in cuts and not spot.opener and all(len(x) > 1 or ord(x) < envelope.PRIVATE_USE for x in letters)
    ]
    lo = np.array([s.arc[0] % 360 for s in found])
    width = np.array([s.arc[1] - s.arc[0] for s in found])
    return tuple(found), lo, width


def plant_word(rng: np.random.Generator, positions: tuple[float, ...], grouping: str, length: int, cuts: frozenset[str] = thread.PROTOTYPE_CUTS, slip: float = SLIP, accept: Callable[[str, tuple[thread.Spot, ...]], bool] | None = None) -> tuple[str, tuple[thread.Spot, ...]] | None:
    """
    A word written at one position per disc, without filler: the number of pieces drawn first as on f66r
    (PLANT_PIECES) and kept, pieces of different items under the thread, from different discs while there are any;
    the first piece a left cut or whole, the last a right cut or whole; only a word that reads back into the same
    units (a cut inside a unit, chedaii of chedaiin before s, reads back as a + i + s and could never be found);
    with `accept`, only a word its reader reads back into the drawn pieces (rejection, before the slip);
    of 40 draws of that many pieces the one nearest `length` letters (fewer pieces when no draw of that many exists). With probability `slip` one piece is
    replaced by a piece from elsewhere or dropped (a slip of the scribe, local). None when nothing that reads back
    lies under the thread (every disc in a gap between items).
    """
    spots, lo, width = plant_spots(cuts)
    of = thread.ring_disc(grouping)
    rings = np.array([s.ring for s in spots])
    disc_of = np.array([of[r] for r in rings])
    here = np.mod(np.array(positions)[disc_of] - lo, 360.0) <= width
    under = np.flatnonzero(here)
    sizes, weights = zip(*PLANT_PIECES.items())
    best = None
    k = int(rng.choice(sizes, p=np.array(weights) / sum(weights)))
    while best is None and k > 0:
        for _ in range(40):
            chosen = draw(rng, [spots[i] for i in under], k, of)
            if not chosen or not reads_back(chosen):
                continue
            text = "".join(envelope.render(s.letters) for s in chosen)
            if accept is not None and not accept(text, chosen):
                continue
            if best is None or abs(len(text) - length) < abs(len(best[0]) - length):
                best = (text, chosen)
        k -= 1
    if best is None:
        return None
    text, chosen = best
    if rng.random() < slip:
        chosen = list(chosen)
        at = int(rng.integers(len(chosen)))
        if len(chosen) > 1 and rng.random() < 0.5:
            del chosen[at]
        else:
            chosen[at] = spots[int(rng.integers(len(spots)))]
        chosen = tuple(chosen)
        text = "".join(envelope.render(s.letters) for s in chosen)
    return text, chosen


def reads_back(chosen: tuple[thread.Spot, ...]) -> bool:
    """The written word reads back into the units of its pieces (some variant of the canon)."""
    letters = tuple(x for spot in chosen for x in spot.letters)
    text = "".join(envelope.render(spot.letters) for spot in chosen)
    return any(variant.letters == letters for variant in envelope.decompose_spellings((text,), rings=thread.RINGS))


def draw(rng: np.random.Generator, under: list[thread.Spot], k: int, of: dict[int, int]) -> tuple[thread.Spot, ...] | None:
    order = [under[i] for i in rng.permutation(len(under))]
    chosen: list[thread.Spot] = []
    for want in range(k):
        cuts = {thread.WHOLE} if k == 1 else {thread.LEFT, thread.WHOLE} if want == 0 else {thread.RIGHT, thread.WHOLE} if want == k - 1 else thread.PROTOTYPE_CUTS
        items = {(s.ring, s.place) for s in chosen}
        discs = {of[s.ring] for s in chosen}
        fits = [s for s in order if s.cut in cuts and (s.ring, s.place) not in items]
        fresh = [s for s in fits if of[s.ring] not in discs]
        pick = fresh or fits
        if not pick:
            return None
        chosen.append(pick[0])
    return tuple(chosen)


def plant_line(rng: np.random.Generator, lengths: list[int], grouping: str, step: Step, start: tuple[float | None, ...] | None = None, slip: float = SLIP, accept: Callable[[str, tuple[thread.Spot, ...]], bool] | None = None) -> tuple[list[str], list[tuple[float, ...]]]:
    """
    A line written by a step: the positions at the start drawn (or given; a None in `start` is drawn, pinned_start),
    the step's turns before every word (a free turn draws the disc's position afresh); the words and the positions
    they were written at; with `accept`, every word passes its reader (plant_word). Where nothing lies under the
    thread, the discs the step leaves free are drawn again; where the step fixes every disc, the line is written again
    from a new drawn start (a scribe would not set the wheel so).

    Raises:
        ValueError: When nothing lies under the thread, the step fixes every disc and the start was given.
    """
    while True:
        written = write_line(rng, lengths, grouping, step, start, slip, accept)
        if written is not None:
            return written
        if start is not None and None not in start:
            raise ValueError(f"nothing under the thread on the line from the start {start}, and the step fixes every disc there")


def write_line(rng: np.random.Generator, lengths: list[int], grouping: str, step: Step, start: tuple[float | None, ...] | None, slip: float, accept=None) -> tuple[list[str], list[tuple[float, ...]]] | None:
    n = disc_count(grouping)
    start = (None,) * n if start is None else start
    positions = [float(rng.uniform(0, 360)) if p is None else p for p in start]
    words, at = [], []
    for k, length in enumerate(lengths):
        if k:
            for d, turn in enumerate(step.turns(k)):
                positions[d] = rng.uniform(0, 360) if turn is None else (positions[d] - turn) % 360
        free = [d for d, turn in enumerate(step.turns(k)) if turn is None] if k else [d for d in range(n) if start[d] is None]
        word = plant_word(rng, tuple(positions), grouping, length, slip=slip, accept=accept)
        while word is None:
            if not free:
                return None
            for d in free:
                positions[d] = rng.uniform(0, 360)
            word = plant_word(rng, tuple(positions), grouping, length, slip=slip, accept=accept)
        words.append(word[0])
        at.append(tuple(positions))
    return words, at


HELD, TURNED, CRACK = "held", "turned", "crack"
TURN_WINDOWS = (("none", 0.0, 0.0), ("neighbour", 0.5, 1.5), ("quarter", 16.0, 18.0), ("half", 33.0, 35.0))


@dataclass(frozen=True)
class Reading:
    """One tie of a word for the lazy reader: the box it needs under a grouping and one composition that gives it."""

    box: Box
    composition: thread.Composition


def readings(found: list[thread.Composition], grouping: str) -> list[Reading]:
    """
    The ties of a word (readers.greedy) as the boxes they need under a grouping, one composition kept per box; a box
    inside another's is dropped (whatever it reads, the wider reads too, and the position it gives lies inside).
    """
    boxes: dict[Box, thread.Composition] = {}
    for composition in found:
        box = composition.discs(grouping)
        if box is not None and box not in boxes:
            boxes[box] = composition
    keys = list(boxes)
    return [Reading(keys[i], boxes[keys[i]]) for i in outermost(keys, disc_count(grouping))]


def outermost(boxes: list[Box], n: int) -> list[int]:
    """The boxes no other box holds (every arc inside the other's, None the whole circle); of equal ones the first (widest, vectorised)."""
    lo, width = box_arrays(boxes, n)
    out = []
    for start in range(0, len(boxes), 256):
        a_lo, a_w = lo[start : start + 256, None, :], width[start : start + 256, None, :]
        b_lo, b_w = lo[None, :, :], width[None, :, :]
        inside = (((a_lo - b_lo) % 360 + a_w <= b_w + INSIDE) | (b_w >= FULL - INSIDE)).all(axis=2)
        rows = np.arange(start, min(start + 256, len(boxes)))
        back = (((b_lo - a_lo) % 360 + b_w <= a_w + INSIDE) | (a_w >= FULL - INSIDE)).all(axis=2)
        later = np.arange(len(boxes))[None, :] < rows[:, None]
        held = inside & (~back | later)
        held[np.arange(len(rows)), rows] = False
        out.extend(rows[~held.any(axis=1)].tolist())
    return out


@dataclass(frozen=True)
class LazyWord:
    """
    A word as the lazy reader reads it (lazy_read): HELD (a tie fits the state), TURNED (the fewest discs turned, then
    the least turn), CRACK (no tie at all; the state passes on). turns: per turned disc the arcs of its turn (old
    position minus new, clockwise degrees) over the chosen candidates; ambiguous: two chosen candidates put a disc both
    use more than one place of the row apart; reading: one of them; candidates: how many states x ties were chosen.
    held: some tie reads the word with no turn; alone: per disc whether a turn of that disc alone (the others standing)
    reads it, by TURN_WINDOWS (the reader's choice plays no part in it); arcs: per disc those turns as arcs (only with
    detail=True).
    """

    kind: str
    ambiguous: bool = False
    turns: tuple[tuple[int, tuple[Arc, ...]], ...] = ()
    reading: Reading | None = None
    candidates: int = 0
    held: bool = False
    alone: tuple[tuple[bool, ...], ...] = ()
    arcs: tuple[tuple[Arc, ...], ...] = ()
    states: tuple[Box, ...] = ()

    def turned(self) -> tuple[int, ...]:
        return tuple(d for d, _ in self.turns)


def box_arrays(boxes: list[Box], n: int) -> tuple[np.ndarray, np.ndarray]:
    """Per box and disc the start and the width of its arc; a disc with no arc is the whole circle (width 360)."""
    lo = np.zeros((len(boxes), n))
    width = np.full((len(boxes), n), FULL)
    for i, box in enumerate(boxes):
        for d, part in enumerate(box):
            if part is not None:
                lo[i, d], width[i, d] = part[0] % 360, part[1] - part[0]
    return lo, width


def window_hits(lo: np.ndarray, width: np.ndarray, a: float, b: float) -> np.ndarray:
    """Whether arcs (lo, width) of turns meet the turns from a to b degrees (lo of the window in the arc, or the arc's start in the window)."""
    return ((a - lo) % 360 <= width + INSIDE) | ((lo - a) % 360 <= b - a + INSIDE)


def turn_hits(lo: np.ndarray, width: np.ndarray, window: tuple[str, float, float]) -> np.ndarray:
    """Whether turn arcs meet a window of TURN_WINDOWS (places of the row, either sign)."""
    _, a, b = window
    a, b = a * thread.CLICK, b * thread.CLICK
    return window_hits(lo, width, a, b) | window_hits(lo, width, -b, -a)


@dataclass(frozen=True, eq=False)
class Ties:
    """The readings of a word as arrays for lazy_read: per reading and disc the start and width of its arc, and whether the reading uses the disc."""

    readings: tuple[Reading, ...]
    lo: np.ndarray
    width: np.ndarray
    used: np.ndarray

    def turned(self, turns: np.ndarray) -> Ties:
        """Every arc of disc d turned by turns[d] (a null: the word moved on the wheel)."""
        return replace(self, lo=np.where(self.used, (self.lo + turns[None, :]) % 360, self.lo))

    def arc(self, j: int, d: int) -> Arc | None:
        return thread.arc(float(self.lo[j, d]), float(self.lo[j, d] + self.width[j, d])) if self.used[j, d] else None


def ties_of(found: list[Reading], n: int) -> Ties:
    lo, width = box_arrays([r.box for r in found], n)
    used = np.array([[part is not None for part in r.box] for r in found], dtype=bool).reshape(len(found), n)
    return Ties(tuple(found), lo, width, used)


WINDOW_EDGES = np.array([(sign * a, sign * b) if sign > 0 else (-b, -a) for _, a, b in TURN_WINDOWS for sign in (1, -1)]) * thread.CLICK


def windows_met(lo: np.ndarray, width: np.ndarray) -> tuple[bool, ...]:
    """Per window of TURN_WINDOWS whether any of the turn arcs (lo, width) meets it (turn_hits, all windows at once)."""
    if not len(lo):
        return (False,) * len(TURN_WINDOWS)
    a, b = WINDOW_EDGES[:, 0][None, :], WINDOW_EDGES[:, 1][None, :]
    hit = (((a - lo[:, None]) % 360 <= width[:, None] + INSIDE) | ((lo[:, None] - a) % 360 <= b - a + INSIDE)).any(axis=0)
    return tuple(bool(x) for x in hit.reshape(-1, 2).any(axis=1))


def lazy_read(words: list[Ties], n: int, detail: bool = False, start: tuple[Box, ...] | None = None) -> list[LazyWord]:
    """
    The lazy reader over a run of words (zadani_mene_disku 9 Nov 2026, point 1): the state is a set of boxes, per
    disc the interval of its position since its last turn (None before its first use: the setting at the start is
    free). A word is read with no turn when a tie fits a state (every disc it uses meets the state's interval, which
    narrows to the common part). Else the fewest discs turn, of as many the least sum of the gaps in degrees; a turned
    disc's interval starts afresh from the word. Every candidate (state, tie) of the least cost is kept: the states
    after the word are their boxes, a box inside another's dropped. Exact on intervals, nothing capped. A word with
    no tie is a CRACK and the state passes on.
    """
    states: list[Box] = list(start) if start is not None else [(None,) * n]
    out: list[LazyWord] = []
    for options in words:
        if not len(options.readings):
            out.append(LazyWord(CRACK, states=tuple(states)))
            continue
        word, states = lazy_word(states, options, n, detail)
        out.append(word)
    return out


def lazy_word(states: list[Box], options: Ties, n: int, detail: bool) -> tuple[LazyWord, list[Box]]:
    slo, sw = box_arrays(states, n)
    s_set = np.array([[part is not None for part in s] for s in states], dtype=bool).reshape(len(states), n)
    a_lo, a_w = slo[:, None, :], sw[:, None, :]
    b_lo, b_w = options.lo[None, :, :], options.width[None, :, :]
    met = ((b_lo - a_lo) % 360 < a_w + INSIDE) | ((a_lo - b_lo) % 360 < b_w + INSIDE)
    both = s_set[:, None, :] & options.used[None, :, :]
    miss = both & ~met
    gaps = np.where(miss, np.minimum((b_lo - (a_lo + a_w)) % 360, (a_lo - (b_lo + b_w)) % 360), 0.0)
    count = miss.sum(axis=2)
    total = gaps.sum(axis=2)
    turn_lo = (a_lo - (b_lo + b_w)) % 360
    turn_w = a_w + b_w
    alone, arcs = [], []
    others = count[:, :, None] - miss
    for d in range(n):
        can = both[:, :, d] & (others[:, :, d] == 0)
        lo, w = turn_lo[:, :, d][can], turn_w[:, :, d][can]
        alone.append(windows_met(lo, w))
        if detail:
            arcs.append(thread.merged([thread.arc(x, x + y) for x, y in zip(lo.tolist(), w.tolist())]) if len(lo) else ())
    least = int(count.min())
    cheapest = count == least
    best = total[cheapest].min()
    chosen = np.argwhere(cheapest & (total <= best + EPSILON))
    after: list[Box] = []
    turns: dict[int, list[Arc]] = {}
    used: dict[int, list[Arc]] = {}
    for i, j in chosen.tolist():
        state = states[i]
        new = list(state)
        for d in range(n):
            need = options.arc(j, d)
            if need is None:
                continue
            have = state[d]
            common = need if have is None else thread.meet(have, need)
            if common is None:
                turns.setdefault(d, []).append(thread.arc(have[0] - need[1], have[1] - need[0]))
                common = need
            new[d] = common
            used.setdefault(d, []).append(common)
        after.append(tuple(new))
    kept = widest(after)
    word = LazyWord(
        HELD if least == 0 else TURNED,
        any(apart(parts) for parts in used.values()),
        tuple((d, thread.merged(parts)) for d, parts in sorted(turns.items())),
        options.readings[int(chosen[0][1])],
        len(chosen),
        bool((count == 0).any()),
        tuple(alone),
        tuple(arcs),
        tuple(kept),
    )
    return word, kept


def apart(parts: list[Arc]) -> bool:
    """Whether two of the arcs lie more than one place of the row apart."""
    distinct = list(dict.fromkeys(parts))
    return any(thread.gap(a, b) > thread.CLICK for a, b in itertools.combinations(distinct, 2))


def planted_line(rng: np.random.Generator, lengths: list[int], grouping: str, step: Step, slip: float = SLIP, accept: Callable[[str, tuple[thread.Spot, ...]], bool] | None = None) -> tuple[list[str], list[tuple[float, ...]], list[tuple[thread.Spot, ...]]]:
    """
    A line written by a step from a drawn start, as plant_line, with the pieces of every word kept (after the slip):
    the words, the positions they were written at and their pieces. Where nothing lies under the thread the discs
    the step leaves free are drawn again; where the step fixes every disc the line is written again.
    """
    n = disc_count(grouping)
    while True:
        positions = [float(x) for x in rng.uniform(0, 360, n)]
        words, at, pieces = [], [], []
        for k, length in enumerate(lengths):
            if k:
                for d, turn in enumerate(step.turns(k)):
                    positions[d] = float(rng.uniform(0, 360)) if turn is None else (positions[d] - turn) % 360
            free = [d for d, turn in enumerate(step.turns(k)) if turn is None] if k else list(range(n))
            word = plant_word(rng, tuple(positions), grouping, length, slip=slip, accept=accept)
            while word is None and free:
                for d in free:
                    positions[d] = float(rng.uniform(0, 360))
                word = plant_word(rng, tuple(positions), grouping, length, slip=slip, accept=accept)
            if word is None:
                break
            words.append(word[0])
            at.append(tuple(positions))
            pieces.append(word[1])
        else:
            return words, at, pieces
