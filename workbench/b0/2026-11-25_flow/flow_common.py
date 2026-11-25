"""
A whole flow with the wheel of f57v, writer and reader, with no thread and no angle: four redrawn rings pinned in the
middle, every reading SIGN AGAINST SIGN, every piece cut by a COUNT of signs. Shared by flow_show.py, flow_f66r.py and
flow_redrawn.py.

Who said  RemoteFox, 25 Nov 2026 (the wheel agent's chat), quoted in the README of the result: a theory that deciphers
          needs the whole flow (how the plain text enters, what is done in between, what is copied, how it is
          inverted, why the words of the book look as they do, f66r as the tutorial); and no thread: the wheel has to
          be redrawn on four sheets, cut out and pinned, nobody keeps it to a degree. 24 Nov 2026: the cut is rather a
          count of letters than a thread. Everything below (the three flows, the kinds of count, the stations, the
          dials) is the agents' reading of that, an axis of the family, none of it his choice.
Wheel     a value: the items of rings 1, 3, 4 with their arcs and units (box.sources.wheel.glyphs), and the middles of
          the 68 signs of the row (box.wheel.dialing.place_angles). drawn(), dealt(seed) (box.wheel.dealt_items,
          matched, within each ring; the marks stay), redrawn(wheel, rng, share): every item, and every sign of the
          row, moved by up to +-share of a place of the row (360 / 68 degrees), each on its own.
Place     one of the 68 signs of the row; place % 17 is the sign, place // 17 the quarter.
Dial      a single sign of ring 3 or 4 (a beak `v` or another mark). The disc is set when the dial stands on a sign
          of the row. Rings 3 and 4 are one disc where the dial and the ring read are different rings.
Station   a sign of the row at which the items above it (ring 1) and below it (ring 3 or 4) are read: the item whose
          arc holds the middle of that sign; no item there is a gap.
Counts    what is copied out of an item is a number of its units, never where a line falls in it:
            whole      the item
            firstrow   as many units from its start as signs of the row stand under the item up to the station, the
                       station's own sign among them
            lastrow    as many from its end as signs of the row stand under it from the station on
            droprow    the item without its first `firstrow` units
            first<n>, last<n>   a number fixed for the stretch (a setting)
Flows     one plain letter writes one word = head + tail. A gap under the tail gives the head's item whole, a gap
          under the head the tail alone, both gaps nothing (the letter is lost).
            A   ring 1 stands. The station is a setting of the stretch (the state). The letter turns the disc: its
                dial goes on the letter's sign. Head: ring 1 at the station. Tail: ring 3 or 4 at the station.
                With a step the dial goes `step` signs further for every word written.
            B1  the letter enters as the station: head = ring 1 over the letter's sign, tail = ring 3 or 4 under it.
                The disc's dial stands on a sign of the row (the state) and goes `step` signs on after every word.
            B2  two discs. The beak of ring 3 goes on the letter's sign, the head is ring 3 at a fixed station. The
                beak of ring 4 stands on a sign of the row (the state) and steps after every word; tail = ring 4 at
                the station.
          A table is [state][place of the letter] -> word; table() builds it, written() enciphers, read() deciphers.
Marks     the head item when it is a mark of ring 1 (not a word): `item` copies it as any item, `gap` takes it as a
          gap.
"""

from __future__ import annotations

import random
import functools
from dataclasses import dataclass

import numpy as np

from box.wheel import dialing
from box.wheel import dealt_items
from box.sources import wheel as wheel_data

PLACES = 68
SIGNS = 17
CLICK = 360 / PLACES
SLACK = 1e-6
OUTPUT_RINGS = (1, 3, 4)
DISC_RINGS = (3, 4)
ROW_NAMES = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "169v", "t", "s", "170", "171", "y", "e", "172")
HEAD_KINDS = ("whole", "firstrow", "first1", "first2", "first3")
TAIL_KINDS = ("whole", "lastrow", "droprow", "last1", "last2", "last3", "last4")
MARKS = ("item", "gap")
FAMILIES = ("A", "B1", "B2")
STEPS = (0, 1, -1)
POLICIES = ("q1", "q2", "q3", "q4", "alt", "free")


@dataclass(frozen=True, slots=True)
class Item:
    units: tuple[str, ...]
    start: float
    end: float
    mark: bool

    @property
    def text(self) -> str:
        return "".join(self.units)


@dataclass(frozen=True, slots=True)
class Dial:
    ring: int
    place: int

    def name(self, wheel: Wheel) -> str:
        return f"r{self.ring}:{self.place}`{wheel.rings[self.ring][self.place].text}`"


V4 = Dial(4, 1)
V3 = Dial(3, 30)
VO3 = Dial(3, 20)
X4 = Dial(4, 14)
X3 = Dial(3, 18)
NAMED_DIALS = (V4, V3, VO3, X4, X3)


@dataclass(frozen=True, eq=False)
class Wheel:
    """Rings 1, 3, 4 as items and the middles of the row's signs; compared and hashed by identity."""

    rings: dict[int, tuple[Item, ...]]
    row: np.ndarray

    @functools.cache
    def arcs(self, ring: int) -> tuple[np.ndarray, np.ndarray]:
        items = self.rings[ring]
        starts = np.array([item.start for item in items])
        return starts, np.array([(item.end - item.start) % 360 for item in items])

    def middle(self, dial: Dial) -> float:
        item = self.rings[dial.ring][dial.place]
        return (item.start + ((item.end - item.start) % 360) / 2) % 360


@dataclass(frozen=True, slots=True)
class Config:
    family: str
    tail_ring: int
    dial: Dial
    head_kind: str
    tail_kind: str
    marks: str
    station: int | None = None

    def name(self, wheel: Wheel) -> str:
        station = "" if self.station is None else f" station={place_name(self.station)}"
        return f"{self.family} tail=r{self.tail_ring} dial={self.dial.name(wheel)} head={self.head_kind} tail_cut={self.tail_kind} marks={self.marks}{station}"


def place_name(place: int) -> str:
    return f"{ROW_NAMES[place % SIGNS]} q{place // SIGNS + 1}"


@functools.cache
def drawn() -> Wheel:
    return as_wheel({ring: tuple(wheel_data.glyphs(ring)) for ring in OUTPUT_RINGS})


def dealt(seed: int, pooled: bool = False) -> Wheel:
    """The items dealt matched within each ring, or (pooled) among rings 1, 3, 4 too; the marks stay."""
    source = {ring: tuple(wheel_data.glyphs(ring)) for ring in OUTPUT_RINGS}
    return as_wheel(dealt_items.dealt_rings(source, random.Random(seed), pooled=pooled, matched=True))


def as_wheel(rings: dict) -> Wheel:
    return Wheel(
        {
            ring: tuple(
                Item(tuple(unit.eva for unit in item.units), item.start, item.end, item.kind != "word")
                for item in rings[ring]
            )
            for ring in OUTPUT_RINGS
        },
        dialing.place_angles(),
    )


def redrawn(wheel: Wheel, rng: random.Random, share: float, row: bool = True) -> Wheel:
    """Every item (and with `row` every sign of the row) moved by up to +-share of a place, each on its own."""
    reach = share * CLICK
    rings = {}
    for ring, items in wheel.rings.items():
        moved = []
        for item in items:
            by = rng.uniform(-reach, reach)
            moved.append(Item(item.units, (item.start + by) % 360, (item.end + by) % 360, item.mark))
        rings[ring] = tuple(moved)
    signs = wheel.row
    if row:
        signs = np.array([(angle + rng.uniform(-reach, reach)) % 360 for angle in wheel.row])
    return Wheel(rings, signs)


def single_signs(wheel: Wheel) -> tuple[Dial, ...]:
    """Every item of rings 3 and 4 that is one sign: what can stand on a sign of the row as a dial."""
    return tuple(
        Dial(ring, place) for ring in DISC_RINGS for place, item in enumerate(wheel.rings[ring]) if len(item.units) == 1
    )


def under(
    wheel: Wheel, ring: int, turns: np.ndarray, stations: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Per pair (turn of the ring, angle of the station): the item of the ring that holds the station (-1 a gap), the
    number of signs of the row under that item up to the station and from the station on, the station's with both.
    """
    starts, widths = wheel.arcs(ring)
    at = (stations - turns) % 360
    inside = (at[:, None] - starts[None, :]) % 360 <= widths[None, :]
    item = np.where(inside.any(axis=1), inside.argmax(axis=1), -1)
    start = starts[item]
    width = widths[item]
    row = (wheel.row[None, :] - turns[:, None] - start[:, None]) % 360
    below = row <= width[:, None]
    here = (at - start) % 360
    first = (below & (row <= here[:, None] + SLACK)).sum(axis=1)
    last = (below & (row >= here[:, None] - SLACK)).sum(axis=1)
    return item, first, last


def cut(units: tuple[str, ...], kind: str, first: int, last: int) -> str:
    if kind == "whole":
        return "".join(units)
    if kind == "firstrow":
        return "".join(units[:first])
    if kind == "lastrow":
        return "".join(units[max(0, len(units) - last) :])
    if kind == "droprow":
        return "".join(units[first:])

    n = int(kind[-1])
    return "".join(units[:n] if kind.startswith("first") else units[max(0, len(units) - n) :])


@functools.lru_cache(maxsize=4096)
def disc_pieces(wheel: Wheel, ring: int, dial: Dial, kind: str) -> tuple[tuple[tuple[str, str] | None, ...], ...]:
    """[station][place the dial stands on] (the piece of `kind`, the item whole) of a ring of the disc; None a gap."""
    item, first, last = disc_cells(wheel, ring, dial)
    items = wheel.rings[ring]
    return tuple(
        tuple(
            (
                None
                if item[s, d] < 0
                else (cut(items[item[s, d]].units, kind, first[s, d], last[s, d]), items[item[s, d]].text)
            )
            for d in range(PLACES)
        )
        for s in range(PLACES)
    )


@functools.lru_cache(maxsize=256)
def disc_cells(wheel: Wheel, ring: int, dial: Dial) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    stations = np.repeat(wheel.row, PLACES)
    turns = np.tile((wheel.row - wheel.middle(dial)) % 360, PLACES)
    return tuple(found.reshape(PLACES, PLACES) for found in under(wheel, ring, turns, stations))


@functools.lru_cache(maxsize=256)
def standing_pieces(wheel: Wheel, kind: str, marks: str) -> tuple[tuple[str, str] | None, ...]:
    """[station] (the piece of `kind`, the item whole) of ring 1 as it stands over the row; None a gap."""
    item, first, last = under(wheel, 1, np.zeros(PLACES), wheel.row)
    items = wheel.rings[1]
    out = []
    for s in range(PLACES):
        if item[s] < 0 or (marks == "gap" and items[item[s]].mark):
            out.append(None)
            continue
        out.append((cut(items[item[s]].units, kind, first[s], last[s]), items[item[s]].text))
    return tuple(out)


def joined(head: tuple[str, str] | None, tail: tuple[str, str] | None) -> str:
    if tail is None:
        return head[1] if head else ""
    if head is None:
        return tail[0]
    return head[0] + tail[0]


@functools.lru_cache(maxsize=64)
def table(wheel: Wheel, config: Config) -> tuple[tuple[str, ...], ...]:
    """[state][place of the letter] the word the flow writes (module, Flows); "" where the letter is lost."""
    if config.family == "B2":
        heads = disc_pieces(wheel, 3, V3, config.head_kind)[config.station]
        tails = disc_pieces(wheel, 4, V4, config.tail_kind)[config.station]
        return tuple(tuple(joined(heads[place], tails[state]) for place in range(PLACES)) for state in range(PLACES))

    heads = standing_pieces(wheel, config.head_kind, config.marks)
    tails = disc_pieces(wheel, config.tail_ring, config.dial, config.tail_kind)
    if config.family == "A":
        return tuple(
            tuple(joined(heads[state], tails[state][place]) for place in range(PLACES)) for state in range(PLACES)
        )
    return tuple(tuple(joined(heads[place], tails[place][state]) for place in range(PLACES)) for state in range(PLACES))


def forget(wheel: Wheel) -> None:
    """Drop what is kept of every wheel (the caches hold wheels by identity)."""
    disc_pieces.cache_clear()
    disc_cells.cache_clear()
    standing_pieces.cache_clear()
    table.cache_clear()


def cell(family: str, state: int, step: int, place: int, t: int) -> tuple[int, int]:
    """The row and column of the table that word number t with the letter on `place` is written from."""
    if family == "A":
        return state, (place + step * t) % PLACES
    return (state + step * t) % PLACES, place


def quarters_of(policy: str, t: int) -> tuple[int, ...]:
    if policy == "free":
        return (0, 1, 2, 3)
    if policy == "alt":
        return (t % 4,)
    return (int(policy[1]) - 1,)


def written(
    words: tuple[tuple[str, ...], ...],
    family: str,
    state: int,
    step: int,
    policy: str,
    signs: list[int],
    rng: random.Random,
    start: int = 0,
) -> list[str]:
    """The plain letters (as signs of the row, 0 to 16) enciphered one word each; under `free` the writer draws the quarter."""
    out = []
    for t, sign in enumerate(signs, start):
        quarter = rng.choice(quarters_of(policy, t))
        row, column = cell(family, state, step, quarter * SIGNS + sign, t)
        out.append(words[row][column])
    return out


def read(
    words: tuple[tuple[str, ...], ...], family: str, state: int, step: int, policy: str, word: str, t: int
) -> frozenset[int]:
    """Every sign of the row whose letter writes `word` as word number t: what the reader with the same setting is left with."""
    found = set()
    if not word:
        return frozenset()
    for quarter in quarters_of(policy, t):
        for sign in range(SIGNS):
            row, column = cell(family, state, step, quarter * SIGNS + sign, t)
            if words[row][column] == word:
                found.add(sign)
    return frozenset(found)


def numbered(words: tuple[tuple[str, ...], ...]) -> np.ndarray:
    """The table as numbers: the same word the same number, 0 the lost letter."""
    known = {"": 0}
    return np.array([[known.setdefault(word, len(known)) for word in row] for row in words])


WINDOWS = (np.arange(PLACES)[:, None] + np.arange(SIGNS)[None, :]) % PLACES
OTHER_SIGN = (np.arange(PLACES)[:, None] - np.arange(PLACES)[None, :]) % SIGNS != 0


SIGN_OF = (np.arange(PLACES)[None, :] - np.arange(SIGNS)[:, None]) % SIGNS


def unique_masks(ids: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Which letters the reader gets back as one letter, before the weights of the letters:
      alone [row][offset][sign]  the 17 letters stand on columns offset .. offset + 16 (a quarter the reader knows:
                                 offset 17 q; under a step of flow A every offset comes in turn) and this sign's word
                                 is written by no other sign of them
      lost  [row][offset][sign]  the sign writes nothing there
      good  [row][column]        the word of the column is written by no column of another sign (the writer draws
                                 the quarter, the reader does not know it)
    """
    seen = ids[:, WINDOWS]
    alone = ((seen[..., :, None] == seen[..., None, :]).sum(axis=-1) == 1) & (seen > 0)
    clash = ((ids[:, :, None] == ids[:, None, :]) & OTHER_SIGN[None]).any(axis=-1)
    return alone, seen == 0, ~clash & (ids > 0)


def unique_shares(
    masks: tuple[np.ndarray, np.ndarray, np.ndarray], weights: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    The share of plain letters read back as one letter by the weights of the 17 signs (the frequencies of the
    letters laid on them): windows [row][offset 0..67], free [row][offset 0..16], lost [row][offset 0..67].
    """
    alone, lost, good = masks
    free = (good[:, None, :] * weights[SIGN_OF][None]).sum(axis=-1) / 4
    return alone @ weights, free, lost @ weights


def configs(
    dials: tuple[Dial, ...],
    families: tuple[str, ...] = FAMILIES,
    head_kinds: tuple[str, ...] = HEAD_KINDS,
    tail_kinds: tuple[str, ...] = TAIL_KINDS,
) -> tuple[Config, ...]:
    """The family: every flow over the dials given; B2 has its two beaks fixed and a station of its own per member."""
    out = []
    for family in families:
        if family == "B2":
            out += [
                Config("B2", 4, V4, head, tail, "item", station)
                for head in head_kinds
                for tail in tail_kinds
                if not (head[-1].isdigit() or tail[-1].isdigit())
                for station in range(PLACES)
            ]
            continue
        out += [
            Config(family, ring, dial, head, tail, marks)
            for ring in DISC_RINGS
            for dial in dials
            for head in head_kinds
            for tail in tail_kinds
            for marks in MARKS
        ]
    return tuple(out)
