"""
The fifteen words on the margin of f66r as WORKED EXAMPLES of the wheel of f57v: the word is what the wheel gives when
it is set by the signs of the column beside it (block = word + its two or three signs). The opposite direction to
ring_choice (there the lines of the block were written from the place of the word). Shared by margin_table.py and
margin_test.py; the wheel as a value and the membership of a sign come from ring_choice_common.

State     the turn of each of the four rings and the angle of the thread on the page.
Setting   how the signs of a block make the state, one choice on every axis (none decided here):
            layout  1|2|34 | 1|2|3|4 | 12|3|4 (rings 1 and 2 stand together; in the other two the row turns too)
            multi   a sign on several rings sets: all | spare_row | row_stands (ring_choice_common.chosen_rings)
            action  what a turning sign does to a ring that holds it as an item: thread (the item is put under the
                    thread where it is; the thread starts at the zero line) | beak3 | beak4 (to the bare v of ring
                    3 / 4; the disc that carries that v puts the v on the row's copy of the sign) | rowsign (against
                    the same sign of the row)
            role    all_last | all_first (every sign turns, the thread ends on the ray of the last / first sign put)
                    | turn_thread (the last sign aims the thread at its copy on the row, the others turn) |
                    thread_turn (the first aims, the others turn) | which_where (the rings of the first sign are
                    put with it against the row's copy of the last) | where_which
            occ     which occurrence of a sign: first (from the zero line) | nearest (the smallest move)
            carry   the state is kept from block to block | every block starts from the drawn wheel
            step    none | r1+ r1- r4+ r4-: after the signs the ring moves so that the thread lies on the item one
                    place further (carried), or as many places further as the block's number (not carried); ring 3
                    is not stepped (the grid cut for time)
Copy      what is written from the state: up to three parts from different rings in order; a part is of the item
          under the thread on a ring (the nearest glyph when the thread falls in a gap): left (the glyphs before
          the one under the thread), left+ (with it), +right (from it), right (after it), whole, sign (the glyph).
          A copy of three parts takes only left, +right, whole and sign (the grid cut for time: 1992 copies).
Member    a Setting with a Copy; one member for all fifteen blocks.
Score     per block the letters of the output that stand at their place in the word, minus the letters written
          beyond the word's length (not below 0); exact when the output is the word. Letters are glyphs of the
          wheel (box.sources.wheel.glyphs) and the letters of the word (box.wheel.envelope.decompose).
Merged    195 is read as 172, 169 as the row's 169v (ring_choice_common.on_wheel); nothing else.
"""

from __future__ import annotations

import random
import functools
import itertools
from dataclasses import dataclass

import numpy as np

import ring_choice_common as choice
from box.sources import f66r
from box.wheel import thread
from box.wheel import envelope
from box.wheel import dealt_items
from box.sources import wheel as wheel_data

RINGS = (1, 2, 3, 4)
LAYOUTS = {"1|2|34": ((1,), (2,), (3, 4)), "1|2|3|4": ((1,), (2,), (3,), (4,)), "12|3|4": ((1, 2), (3,), (4,))}
STANDING = {"12|3|4": (1, 2)}
ACTIONS = ("thread", "beak3", "beak4", "rowsign")
TURN_ROLES = ("all_last", "all_first", "turn_thread", "thread_turn")
PAIR_ROLES = ("which_where", "where_which")
OCCS = ("first", "nearest")
STEPS = ("none", "r1+", "r1-", "r4+", "r4-")
KINDS = ("left", "left+", "+right", "right", "whole", "sign")
THREE_KINDS = ("left", "+right", "whole", "sign")
NO_PART = len(RINGS) * len(KINDS)
GRID = 0.05
WIDTH = 12


@dataclass(frozen=True, slots=True)
class Setting:
    layout: str
    multi: str
    action: str
    role: str
    occ: str
    carry: bool
    step: str

    def name(self) -> str:
        return f"layout={self.layout} multi={self.multi} action={self.action} role={self.role} occ={self.occ} carry={'yes' if self.carry else 'no'} step={self.step}"


@dataclass(frozen=True, slots=True)
class Block:
    word: str
    letters: tuple[str, ...]
    signs: tuple[str, ...]
    lines: tuple[str, ...]


@dataclass(frozen=True, eq=False)
class MarginWheel:
    """The wheel with its glyphs (drawn or dealt) and the same wheel as ring_choice_common.Wheel; hashed by identity."""

    items: dict
    value: choice.Wheel
    under: tuple[tuple[tuple[int, int], ...], ...]

    def parts(self, ring: int, place: int, glyph: int) -> tuple[tuple[str, ...], ...]:
        """The six parts (KINDS) of an item cut at one of its glyphs."""
        letters = tuple(found.text for found in self.items[ring][place].glyphs)
        return (letters[:glyph], letters[: glyph + 1], letters[glyph:], letters[glyph + 1 :], letters, letters[glyph : glyph + 1])


@functools.cache
def drawn() -> MarginWheel:
    return as_wheel({ring: tuple(wheel_data.glyphs(ring)) for ring in RINGS})


def dealt(seed: int) -> MarginWheel:
    """Rings 1, 3, 4 dealt matched (box.wheel.dealt_items), the row and the marks as drawn."""
    source = {ring: tuple(wheel_data.glyphs(ring)) for ring in dealt_items.DEALT_RINGS}
    found = dealt_items.dealt_rings(source, random.Random(seed), matched=True)
    found[2] = tuple(wheel_data.glyphs(2))
    return as_wheel(found)


def as_wheel(rings: dict) -> MarginWheel:
    return MarginWheel(rings, choice.as_wheel(rings), tuple(glyph_table(rings[ring]) for ring in RINGS))


def glyph_table(items: tuple) -> tuple[tuple[int, int], ...]:
    """For every GRID step of the ring's own frame the (place, glyph) under it, the nearest glyph when in a gap."""
    glyphs = [(found.start % 360, (found.end - found.start) % 360, place, k) for place, item in enumerate(items) for k, found in enumerate(item.glyphs)]
    starts = np.array([start for start, _, _, _ in glyphs])
    spans = np.array([size for _, size, _, _ in glyphs])
    angles = np.arange(0, 360, GRID)[:, None]
    after = (angles - starts[None, :]) % 360
    inside = after <= spans[None, :]
    distance = np.where(inside, 0.0, np.minimum(after - spans[None, :], 360 - after))
    nearest = distance.argmin(axis=1)
    return tuple((glyphs[k][2], glyphs[k][3]) for k in nearest)


@functools.cache
def blocks() -> tuple[Block, ...]:
    """
    The fifteen blocks of RemoteFox's paper reading (box.sources.f66r.blocks by paper).

    Raises:
        ValueError: A word on the margin with more than one reading in the alphabet of the wheel.
    """
    out = []
    for block in f66r.blocks("paper"):
        variants = envelope.decompose(block.word.word).variants
        if len(variants) != 1:
            raise ValueError(f"{block.word.word.written} has {len(variants)} readings")
        out.append(Block(block.word.word.written, variants[0].letters, tuple(sign.word.written for sign in block.signs), block.lines))
    return tuple(out)


def settings(steps: tuple[str, ...] = STEPS) -> tuple[Setting, ...]:
    out: dict[Setting, None] = {}
    grounds = [(layout, multi) for layout in ("1|2|34", "1|2|3|4") for multi in choice.MULTI] + [("12|3|4", "row_stands")]
    for (layout, multi), occ, carry, step in itertools.product(grounds, OCCS, (False, True), steps):
        if step != "none" and int(step[1]) in STANDING.get(layout, ()):
            continue
        for action, role in itertools.product(ACTIONS, TURN_ROLES):
            out[Setting(layout, multi, action, role, occ, carry, step)] = None
        for role in PAIR_ROLES:
            out[Setting(layout, multi, "thread", role, occ, carry, step)] = None
    return tuple(out)


@functools.cache
def copies() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Every copy rule as three arrays of part numbers (ring index * 6 + kind; NO_PART for a part not used)."""
    found = []
    for size in (1, 2, 3):
        kinds = THREE_KINDS if size == 3 else KINDS
        parts = [(ring, KINDS.index(kind)) for ring in range(len(RINGS)) for kind in kinds]
        for chosen in itertools.permutations(parts, size):
            if len({ring for ring, _ in chosen}) == size:
                found.append([ring * len(KINDS) + kind for ring, kind in chosen] + [NO_PART] * (3 - size))
    table = np.array(found)
    return table[:, 0], table[:, 1], table[:, 2]


def copy_name(rule: int) -> str:
    numbers = [int(column[rule]) for column in copies()]
    return " + ".join(f"r{RINGS[number // len(KINDS)]} {KINDS[number % len(KINDS)]}" for number in numbers if number != NO_PART)


@functools.cache
def copy_numbers() -> dict[str, int]:
    return {copy_name(rule): rule for rule in range(len(copies()[0]))}


Key = tuple[tuple[int, int], ...]


def keys(wheel: MarginWheel, setting: Setting, signs_of_blocks: tuple[tuple[str, ...], ...]) -> tuple[Key, ...]:
    """Per block the (place, glyph) under the thread on each of the four rings."""
    return tuple(key_of(wheel, turns, theta) for turns, theta in states(wheel, setting, signs_of_blocks))


def key_of(wheel: MarginWheel, turns: tuple[float, ...], theta: float) -> Key:
    return tuple(wheel.under[k][int(round(((theta - turns[k]) % 360) / GRID)) % len(wheel.under[k])] for k in range(len(RINGS)))


def states(wheel: MarginWheel, setting: Setting, signs_of_blocks: tuple[tuple[str, ...], ...]) -> list[tuple[tuple[float, ...], float]]:
    """The state after the signs of every block (module)."""
    start = ((0.0,) * 4, wheel.value.zero)
    state = start
    out = []
    for number, signs in enumerate(signs_of_blocks):
        turns, theta = after_signs(wheel, setting, *(state if setting.carry else start), signs)
        if setting.step != "none":
            turns = stepped(wheel, setting, turns, theta, 1 if setting.carry else number)
        state = (turns, theta)
        out.append(state)
    return out


@functools.lru_cache(maxsize=1 << 19)
def after_signs(wheel: MarginWheel, setting: Setting, turns: tuple[float, ...], theta: float, signs: tuple[str, ...]) -> tuple[tuple[float, ...], float]:
    known = [sign for sign in (choice.on_wheel(sign, True) for sign in signs) if sign is not None]
    if setting.role in PAIR_ROLES:
        if len(known) < 2:
            return turns, theta
        which, where = (known[0], known[-1]) if setting.role == "which_where" else (known[-1], known[0])
        aim = row_copy(wheel, setting.occ, turns, where, theta)
        if aim is None:
            return turns, theta
        found = list(turns)
        for ring in turning_rings(wheel, setting, which):
            if ring != 2:
                put(wheel, setting, found, ring, which, aim)
        return tuple(found), aim

    aimer = None
    if setting.role == "turn_thread" and len(known) > 1:
        aimer = known.pop()
    if setting.role == "thread_turn" and len(known) > 1:
        aimer = known.pop(0)
        theta = aimed(wheel, setting, turns, aimer, theta)

    found = list(turns)
    rays: list[float] = []
    for sign in known:
        rays += turned(wheel, setting, found, theta, sign)
    if setting.role == "turn_thread" and aimer is not None:
        theta = aimed(wheel, setting, tuple(found), aimer, theta)
    elif setting.role in ("all_last", "all_first") and rays:
        theta = rays[-1] if setting.role == "all_last" else rays[0]
    return tuple(found), round(theta % 360, 3)


def aimed(wheel: MarginWheel, setting: Setting, turns, sign: str, theta: float) -> float:
    copy = row_copy(wheel, setting.occ, turns, sign, theta)
    return theta if copy is None else copy


def turned(wheel: MarginWheel, setting: Setting, turns: list[float], theta: float, sign: str) -> list[float]:
    """One turning sign: every ring it sets is put by the action of the setting; returns the rays the sign was put on."""
    beak = int(setting.action[-1]) if setting.action.startswith("beak") else 0
    discs = LAYOUTS[setting.layout]
    rays = []
    done: set[tuple[int, ...]] = set()
    for ring in sorted(turning_rings(wheel, setting, sign), key=lambda ring: beak not in disc_of(discs, ring)):
        disc = disc_of(discs, ring)
        if disc in done:
            continue
        done.add(disc)
        aim = theta
        if setting.action == "rowsign" and ring != 2:
            aim = aimed(wheel, setting, turns, sign, theta)
        if beak:
            tip = (wheel.value.beak(beak) + turns[beak - 1]) % 360
            if beak in disc:
                copy = row_copy(wheel, setting.occ, turns, sign, tip)
                if copy is None:
                    continue
                for bound in disc:
                    turns[bound - 1] = round((copy - wheel.value.beak(beak)) % 360, 3)
                rays.append(copy)
                continue
            aim = tip
        put(wheel, setting, turns, ring, sign, aim)
        rays.append(aim)
    return rays


def put(wheel: MarginWheel, setting: Setting, turns: list[float], ring: int, sign: str, aim: float) -> None:
    occurrence = choice.pick(wheel.value, setting.occ, turns, ring, sign, aim)
    for bound in disc_of(LAYOUTS[setting.layout], ring):
        turns[bound - 1] = round((aim - occurrence) % 360, 3)


def turning_rings(wheel: MarginWheel, setting: Setting, sign: str) -> tuple[int, ...]:
    standing = STANDING.get(setting.layout, ())
    return tuple(ring for ring in choice.chosen_rings(wheel.value, sign, setting.multi) if ring not in standing)


def disc_of(discs: tuple[tuple[int, ...], ...], ring: int) -> tuple[int, ...]:
    return next(disc for disc in discs if ring in disc)


def row_copy(wheel: MarginWheel, occ: str, turns, sign: str, near: float) -> float | None:
    """Where the row's copy of a sign stands on the page: the first from the row's start, or the nearest to an angle."""
    found = [(mark.middle + turns[1]) % 360 for mark in wheel.value.marks(sign) if mark.ring == 2]
    if not found:
        return None
    if occ == "first":
        return round(found[0], 3)
    return round(min(found, key=lambda angle: (abs(thread.signed(angle - near)), angle)), 3)


def stepped(wheel: MarginWheel, setting: Setting, turns: tuple[float, ...], theta: float, places: int) -> tuple[float, ...]:
    ring = int(setting.step[1])
    way = 1 if setting.step[2] == "+" else -1
    items = wheel.items[ring]
    place, _ = key_of(wheel, turns, theta)[ring - 1]
    target = items[(place + way * places) % len(items)]
    middle = (target.start + ((target.end - target.start) % 360) / 2) % 360
    found = list(turns)
    for bound in disc_of(LAYOUTS[setting.layout], ring):
        found[bound - 1] = round((theta - middle) % 360, 3)
    return tuple(found)


@functools.cache
def alphabet() -> dict[str, int]:
    letters = {found.text for ring in RINGS for item in wheel_data.glyphs(ring) for found in item.glyphs}
    return {letter: number for number, letter in enumerate(sorted(letters))}


def coded(letters: tuple[str, ...]) -> tuple[int, ...]:
    """Letters as numbers of the wheel's alphabet; a letter the wheel does not have gets a number of its own."""
    known = alphabet()
    return tuple(known.get(letter, 1000 + hash(letter) % 1000) for letter in letters)


@functools.lru_cache(maxsize=60000)
def scores(wheel: MarginWheel, word: tuple[int, ...], key: Key) -> tuple[np.ndarray, np.ndarray]:
    """For one word and one state every copy rule's score (module) and whether it writes the word exactly, as int8."""
    grid = np.full((NO_PART + 1, WIDTH), -2, dtype=np.int16)
    sizes = np.zeros(NO_PART + 1, dtype=np.int16)
    for k, ring in enumerate(RINGS):
        for kind, letters in enumerate(wheel.parts(ring, *key[k])):
            number = k * len(KINDS) + kind
            sizes[number] = len(letters)
            grid[number, : min(len(letters), WIDTH)] = coded(letters)[:WIDTH]

    padded = np.full(2 * WIDTH + 1, -1, dtype=np.int16)
    padded[: len(word)] = word
    windows = np.lib.stride_tricks.sliding_window_view(padded, WIDTH)
    matches = (grid[:, None, :] == windows[None, :, :]).sum(axis=2).astype(np.int16)

    first, second, third = copies()
    size_1, size_2, size_3 = sizes[first], sizes[second], sizes[third]
    at_2 = np.minimum(size_1, WIDTH)
    at_3 = np.minimum(size_1 + size_2, WIDTH)
    hits = matches[first, 0] + matches[second, at_2] + matches[third, at_3]
    written = size_1 + size_2 + size_3
    exact = (hits == len(word)) & (written == len(word))
    score = np.maximum(hits - np.maximum(written - len(word), 0), 0)
    return score.astype(np.int8), exact.astype(np.int8)


def totals(wheel: MarginWheel, words: tuple[tuple[int, ...], ...], found: tuple[Key, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Over the blocks: per copy rule the letters given and the words given exactly."""
    letters = np.zeros(len(copies()[0]), dtype=np.int16)
    exact = np.zeros(len(copies()[0]), dtype=np.int16)
    for word, key in zip(words, found, strict=True):
        score, whole = scores(wheel, word, key)
        letters += score
        exact += whole
    return letters, exact


@dataclass(frozen=True, slots=True)
class Best:
    """The best of the family: the most words exact and the most letters (each over all members), and where."""

    exact: int
    letters: int
    exact_at: tuple[tuple[Setting, int], ...]
    letters_at: tuple[tuple[Setting, int], ...]
    above: int


def search(
    wheel: MarginWheel,
    family: tuple[Setting, ...],
    words: tuple[tuple[int, ...], ...],
    signs_of_blocks: tuple[tuple[str, ...], ...],
    count_above: int | None = None,
    keys_of: dict | None = None,
) -> Best:
    """
    The whole family on fifteen words. count_above: also count the members with more words exact than this number
    (the rank of a planted member). keys_of: the states per setting when they are already known for these signs.
    """
    best_exact, best_letters = -1, -1
    exact_at: list[tuple[Setting, int]] = []
    letters_at: list[tuple[Setting, int]] = []
    above = 0
    same_states: dict[tuple[Key, ...], list[Setting]] = {}
    for setting in family:
        found = keys_of[setting] if keys_of is not None else keys(wheel, setting, signs_of_blocks)
        same_states.setdefault(found, []).append(setting)
    for found, members in same_states.items():
        letters, exact = totals(wheel, words, found)
        top_exact, top_letters = int(exact.max()), int(letters.max())
        if count_above is not None:
            above += len(members) * int((exact > count_above).sum())
        if top_exact > best_exact:
            best_exact, exact_at = top_exact, []
        if top_exact == best_exact and len(exact_at) < 400:
            exact_at += [(setting, int(rule)) for setting in members for rule in np.flatnonzero(exact == top_exact)[:20]]
        if top_letters > best_letters:
            best_letters, letters_at = top_letters, []
        if top_letters == best_letters and len(letters_at) < 400:
            letters_at += [(setting, int(rule)) for setting in members for rule in np.flatnonzero(letters == top_letters)[:20]]
    return Best(best_exact, best_letters, tuple(exact_at), tuple(letters_at), above)


def all_keys(wheel: MarginWheel, family: tuple[Setting, ...], signs_of_blocks: tuple[tuple[str, ...], ...]) -> dict:
    return {setting: keys(wheel, setting, signs_of_blocks) for setting in family}


def written(wheel: MarginWheel, key: Key, rule: int) -> tuple[str, ...]:
    """What one copy rule writes from one state."""
    out: tuple[str, ...] = ()
    for column in copies():
        number = int(column[rule])
        if number != NO_PART:
            ring = number // len(KINDS)
            out += wheel.parts(RINGS[ring], *key[ring])[number % len(KINDS)]
    return out


def forget() -> None:
    scores.cache_clear()
    after_signs.cache_clear()
