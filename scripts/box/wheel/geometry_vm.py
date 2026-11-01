"""
The geometry of the wheel of f57v as data for VM2, layer 1 (docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md,
"Požadavky 1. 11. 2026"): turns of the discs aimed by beaks, the strokes a scribe makes from a sign to an output
ring, and tables of what a pointer standing on a place of the row crosses on every ring under every turn.

Turn      RemoteFox 1 Nov 2026: "almost certainly the beaks turn it, 100 % not by some exact step, it is not a
          clockwork, it is drawn by hand ... you take the beak on 2 and aim it at the next letter on 3. It is not
          a table, it never was a table. It is a wheel." A layout (box.wheel.disc.LAYOUTS, "12|34": rings 1 and 2
          one disc, 3 and 4 another; at most three discs) has a pair of discs between every two neighbours; the
          turn of a pair is chosen by an aim: an anchor (a beak, ANCHORS, configurable) on one disc of the pair
          pointed at an item on the other. The relative turn is the drawn angle of the tip of the anchor minus the
          drawn angle of the point of the target, so that after the turn the target stands under the tip. Choice 0
          of every pair is the drawn wheel (turn 0). No grid of 68 steps: every turn comes from drawn angles.
Anchor    the tip of a beak is the middle of the v glyph of the anchor item (vs, vo: their first glyph), measured on
          the scan (box.sources.wheel.glyphs). Anchors pair only neighbouring discs.
Pointer   RemoteFox 1 Nov 2026: "two kinds of pointers (one for each program); the ruler and the thread. and
          stepping the ruler and the thread as a program counter", "it would step along row 2". A pointer stands on
          a place of the row (ring 2, 68 places) and goes through the centre: a thread crosses the rings on its own
          side (front), a ruler on both (front and back, + 180 degrees). It moves with the disc of ring 2.
Point     where a line through an item crosses it: `point` is the fraction of the item's arc (0 its start, the
          default). The strips images/teorie/f57v_strips_q*.jpg draw a column at the start of every row sign and
          RemoteFox reads above and below it; with the middle instead, 169v of quarters 2 and 4 would have yty and
          shkeal above it, not the gap he reads.
Crossing  what a line at a drawn angle crosses on a ring: the item (its place on the ring from 0) or a gap (GAP,
          with the items left and right of the line). clearance is in degrees: positive inside the item (to its
          nearer end), negative in a gap (to the nearer item). tolerance (degrees, default 0) lets a gap closer
          than that count as the nearer item; such a crossing keeps its negative clearance, so the gap stays
          recognisable (the failure condition for a bench as an exception) and is never silently the nearest item.
Cut       RemoteFox 1 Nov 2026: "stepping the positions of the sign by the thread would give a good plan which word
          above / below the row to cut how". The item is cut where the line crosses it, by signs of the wheel:
          the measured glyphs (box.sources.wheel.glyphs), with ch, sh and 169v one sign each. cut = the signs left
          of the line (before it clockwise); a sign the line passes through goes to the side that holds more of it.
          through = the sign the line passes through (-1 when it falls in the ink gap between two signs); margin =
          degrees from the line to the nearest middle of a sign, where the cut would flip (the precision of the
          measured cuts is about 0.1 to 0.35 degrees, box/wheel/README.md).
Centre    the angles are polar around box.sources.wheel.SCAN_CENTRE; the eight circles fitted to the scan have their
          centres 0.6 to 4 points off it, which moves an angle by at most 0.25 degrees (ring 4; f57v_glyph_angles
          run), below the precision of the cuts. A line is taken straight through SCAN_CENTRE.
Strokes   from any item (ring, place): thread() onto a ring at the same angle (front) or across the centre (back),
          above() / below() the neighbouring ring outward / inward, step() the k-th item right (clockwise) or left
          of a crossing (from a gap, +1 is the item right of the line, -1 the item left), find_sign() the items of a
          ring that are the same sign. No stroke along the input ring (RemoteFox: "no rot1").

Tables (build_tables, Tables.save / Tables.load; README.md beside this file, "Tabulky pro VM2"): one .npz, every
array named in the README, and the JSON `meta`. A rotation is a tuple of choices, one per pair; the crossing on
ring k depends only on the choices of the pairs between the disc of ring 2 and the disc of ring k, so every ring
has its own table indexed by those choices (raveled), then the place of the row (68), then the side (0 front,
1 back). Tables.dense() expands them to [rotation, place, side, ring] in one step.
"""

from __future__ import annotations

import sys
import json
import argparse
import functools
import itertools
import numpy as np
from pathlib import Path
from dataclasses import dataclass

from box.wheel import disc
from box.sources import wheel as data

RINGS = (1, 2, 3, 4)
POINTER_RING = data.ROW_RING
FRONT = 0
BACK = 1
SIDES = ("front", "back")
THREAD = "thread"
RULER = "ruler"
POINTERS = {THREAD: (FRONT,), RULER: (FRONT, BACK)}
GAP = -1
DEFAULT_POINT = 0.0
DEFAULT_TOLERANCE = 0.0
FORMAT = "vm2_geometry/1"
MERGED = (("c", "h"), ("s", "h"), ("@169;", "v"))
OVERLAP_SLACK = 1e-6
TURNS_PER_CHUNK = 2048
ANGLE_DECIMALS = 9
SIDES_INDEX = (FRONT, BACK)
TABLE_FIELDS = ("item", "cut", "through", "clearance", "margin", "left", "right")
TABLE_TYPES = (np.int16, np.int8, np.int8, np.float32, np.float32, np.int16, np.int16)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="python -m box.wheel.geometry_vm", description="The geometry of the wheel as data for VM2.")
    commands = parser.add_subparsers(dest="command", required=True)
    pointer_command = commands.add_parser("pointer", help="what a pointer on a place of the row crosses, the wheel as drawn")
    pointer_command.add_argument("place", type=int, help="place of the row, 0 to 67")
    pointer_command.add_argument("--kind", choices=tuple(POINTERS), default=RULER)
    pointer_command.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE)
    count_command = commands.add_parser("count", help="how many turns a layout has with the default anchors")
    count_command.add_argument("--layout", default=disc.DEFAULT_LAYOUT)
    tables_command = commands.add_parser("tables", help="build the tables of a layout and save them as .npz")
    tables_command.add_argument("out", type=Path)
    tables_command.add_argument("--layout", default=disc.DEFAULT_LAYOUT)
    tables_command.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE)
    args = parser.parse_args(argv)

    if args.command == "pointer":
        print(describe_pointer(Rotation.zero(disc.DEFAULT_LAYOUT), args.place, args.kind, tolerance=args.tolerance))
    elif args.command == "count":
        for pair in pair_choices(args.layout):
            print(f"pair {pair.index} (disc {pair.index - 1} | disc {pair.index}): {len(pair.choices)} choices")
        print(f"rotations {rotation_count(args.layout)}")
    else:
        tables = build_tables(args.layout, tolerance=args.tolerance)
        tables.save(args.out)
        print(f"{args.out}: {tables.describe()}")


@dataclass(frozen=True)
class Anchor:
    """An item that can aim (a beak): its ring, its place on the ring from 0, its text as a check, and a label."""

    ring: int
    place: int
    text: str
    label: str


ANCHORS = (
    Anchor(1, 0, "v", "bare v at zero, ring 1 (308)"),
    Anchor(4, 1, "v", "bare v at zero, ring 4 (305)"),
    Anchor(3, 30, "v", "bare v at zero, ring 3 (292)"),
    Anchor(1, 3, "vs", "v with s, ring 1 (332), above v of the row"),
    Anchor(1, 35, "v", "v with r beside it, ring 1 (195), above 170 of the row"),
    Anchor(3, 20, "vo", "v with o, ring 3 (173), below p of the row"),
    Anchor(2, 4, "v", "v of the row, quarter 1"),
    Anchor(2, 21, "v", "v of the row, quarter 2"),
    Anchor(2, 38, "v", "v of the row, quarter 3"),
    Anchor(2, 55, "v", "v of the row, quarter 4"),
)


def pair_choices(layout: str, anchors: tuple[Anchor, ...] = ANCHORS, target_rings: tuple[int, ...] = RINGS, point: float = DEFAULT_POINT) -> tuple[Pair, ...]:
    """
    Every pair of neighbouring discs of the layout with its choices: choice 0 the drawn wheel, then every anchor of
    one disc aimed at every item of target_rings on the other.

    Raises:
        ValueError: An unknown layout, or an anchor whose text the wheel does not have at its place.
    """
    groups = ring_groups(layout)
    items = wheel_items()
    for anchor in anchors:
        if items[anchor.ring][anchor.place].text != anchor.text:
            raise ValueError(f"anchor {anchor}: ring {anchor.ring} place {anchor.place} is {items[anchor.ring][anchor.place].text!r}")

    pairs = []
    for index in range(1, len(groups)):
        choices: list[Aim | None] = [None]
        for side, other in ((index - 1, index), (index, index - 1)):
            for anchor in anchors:
                if anchor.ring not in groups[side]:
                    continue
                for ring in groups[other]:
                    if ring in target_rings:
                        choices.extend(aim(layout, anchor, (ring, place), point) for place in range(len(items[ring])))
        pairs.append(Pair(index, tuple(choices)))
    return tuple(pairs)


def aim(layout: str, anchor: Anchor, target: tuple[int, int], point: float = DEFAULT_POINT) -> Aim:
    """
    The turn that puts the target item under the tip of the anchor: the pair of the two discs and the turn of its
    inner disc against its outer one, in degrees from -180 to 180.

    Raises:
        ValueError: Anchor and target on the same disc, or on discs that are not neighbours.
    """
    groups = ring_groups(layout)
    anchor_disc = disc_of(groups, anchor.ring)
    target_disc = disc_of(groups, target[0])
    if abs(anchor_disc - target_disc) != 1:
        raise ValueError(f"anchor on disc {anchor_disc}, target on disc {target_disc} of {layout!r}: an aim joins neighbouring discs")

    tip = anchor_tip(wheel_items()[anchor.ring][anchor.place])
    at = point_of(wheel_items()[target[0]][target[1]], point)
    turn = tip - at if target_disc > anchor_disc else at - tip
    return Aim(anchor, target, max(anchor_disc, target_disc), signed(turn))


def rotation_count(layout: str, anchors: tuple[Anchor, ...] = ANCHORS, target_rings: tuple[int, ...] = RINGS) -> int:
    return int(np.prod([len(pair.choices) for pair in pair_choices(layout, anchors, target_rings)], dtype=np.int64))


def thread(rotation: Rotation, source: tuple[int, int], ring: int, side: int = FRONT, point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE) -> Crossing:
    """A line from the centre through the item `source` (ring, place) and what it crosses on `ring` (back: across the centre)."""
    item = wheel_items()[source[0]][source[1]]
    angle = point_of(item, point) - rotation.relative(ring, source[0]) + 180 * side
    return crossing_at(ring, angle, side, tolerance)


def above(rotation: Rotation, source: tuple[int, int], point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE) -> Crossing:
    """The neighbouring ring outward (ring 1 is outermost) at the same angle; on the strips the ring above."""
    if source[0] == RINGS[0]:
        raise ValueError(f"ring {source[0]} has no ring above it")
    return thread(rotation, source, source[0] - 1, FRONT, point, tolerance)


def below(rotation: Rotation, source: tuple[int, int], point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE) -> Crossing:
    """The neighbouring ring inward at the same angle; on the strips the ring below."""
    if source[0] == RINGS[-1]:
        raise ValueError(f"ring {source[0]} has no ring below it")
    return thread(rotation, source, source[0] + 1, FRONT, point, tolerance)


def opposite(rotation: Rotation, source: tuple[int, int], ring: int, point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE) -> Crossing:
    return thread(rotation, source, ring, BACK, point, tolerance)


def pointer(rotation: Rotation, place: int, kind: str = THREAD, rings: tuple[int, ...] = RINGS, point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE) -> tuple[Crossing, ...]:
    """What a thread or a ruler standing on a place of the row crosses: every side of the kind, every ring."""
    return tuple(thread(rotation, (POINTER_RING, place), ring, side, point, tolerance) for side in POINTERS[kind] for ring in rings)


def step(crossing: Crossing, k: int) -> int:
    """
    The place of the k-th item right (k > 0, clockwise, the way the ring reads) or left (k < 0) of a crossing; from
    a gap +1 is the item right of the line and -1 the item left of it.
    """
    count = len(wheel_items()[crossing.ring])
    if crossing.item != GAP and crossing.clearance >= 0:
        return (crossing.item + k) % count
    if k > 0:
        return (crossing.right + k - 1) % count
    return (crossing.left + k + 1) % count


def find_sign(text: str, ring: int, fold: dict[str, str] | None = None) -> tuple[int, ...]:
    """The places of the items of a ring that are the sign `text` (fold: signs read as one, e.g. {"p": "f"}; none by default)."""
    fold = fold or {}
    return tuple(item.place for item in wheel_items()[ring] if fold.get(item.text, item.text) == fold.get(text, text))


def cross(rotation: Rotation, ring: int, world: float, side: int = FRONT, tolerance: float = DEFAULT_TOLERANCE) -> Crossing:
    """What a line at the angle `world` (as the wheel stands) crosses on a ring."""
    return crossing_at(ring, (world - rotation.turn(ring)) % 360, side, tolerance)


def crossing_at(ring: int, angle: float, side: int = FRONT, tolerance: float = DEFAULT_TOLERANCE) -> Crossing:
    """What a line at a drawn angle of a ring crosses on it."""
    found = cross_angles(ring, np.array([angle]), tolerance)
    return Crossing(ring, side, angle % 360, *(value.item() for value in found))


def cross_angles(ring: int, angles: np.ndarray, tolerance: float = DEFAULT_TOLERANCE) -> tuple[np.ndarray, ...]:
    """
    Crossings of a ring at drawn angles, vectorised: item (GAP in a gap beyond tolerance), cut, through, clearance,
    margin, left, right (left and right are the item itself inside it).
    """
    layout = ring_layout(ring)
    offset = np.round((angles - layout.origin) % 360, ANGLE_DECIMALS) % 360
    index = np.searchsorted(layout.starts, offset, side="right") - 1
    inside = offset - layout.starts[index] < layout.lengths[index]
    after_left = offset - layout.ends[index]
    right = (index + 1) % len(layout.starts)
    before_right = (layout.starts[right] - offset) % 360

    item = np.where(inside, index, GAP)
    clearance = np.where(inside, np.minimum(offset - layout.starts[index], layout.ends[index] - offset), -np.minimum(after_left, before_right))
    right_out = np.where(inside, index, right)
    cut = np.zeros(len(angles), dtype=np.int64)
    through = np.full(len(angles), -1, dtype=np.int64)
    margin = np.full(len(angles), np.nan)

    for place in np.unique(index[inside]):
        mask = inside & (index == place)
        signs = layout.signs[place]
        at = offset[mask] - layout.starts[place]
        middles = (signs[:, 0] + signs[:, 1]) / 2
        cut[mask] = np.searchsorted(middles, at, side="left")
        holder = np.searchsorted(signs[:, 0], at, side="right") - 1
        held = (holder >= 0) & (at < signs[np.maximum(holder, 0), 1])
        through[mask] = np.where(held, holder, -1)
        margin[mask] = np.min(np.abs(at[:, None] - middles[None, :]), axis=1)

    near = ~inside & (-clearance <= tolerance)
    take_left = near & (after_left <= before_right)
    take_right = near & ~take_left
    item = np.where(take_left, index, np.where(take_right, right, item))
    cut = np.where(take_left, layout.sign_counts[index], cut)
    return item, cut, through, clearance, margin, index, right_out


def build_tables(
    layout: str = disc.DEFAULT_LAYOUT,
    anchors: tuple[Anchor, ...] = ANCHORS,
    target_rings: tuple[int, ...] = RINGS,
    rings: tuple[int, ...] = RINGS,
    point: float = DEFAULT_POINT,
    tolerance: float = DEFAULT_TOLERANCE,
) -> Tables:
    """
    For every output ring, every combination of the choices of the pairs that move it against ring 2, every place
    of the row and both sides: what the pointer crosses (the format in README.md, "Tabulky pro VM2").
    """
    pairs = pair_choices(layout, anchors, target_rings, point)
    groups = ring_groups(layout)
    row = wheel_items()[POINTER_RING]
    row_angles = np.array([point_of(item, point) for item in row])
    arrays: dict[str, np.ndarray] = {}
    ring_meta = {}

    for ring in rings:
        between = pairs_between(groups, POINTER_RING, ring)
        turns = turns_against_row(pairs, groups, ring)
        shape = (len(turns), len(row), len(SIDES_INDEX))
        for name, dtype in zip(TABLE_FIELDS, TABLE_TYPES, strict=True):
            arrays[f"ring{ring}_{name}"] = np.empty(shape, dtype=dtype)
        for first in range(0, len(turns), TURNS_PER_CHUNK):
            chunk = turns[first : first + TURNS_PER_CHUNK]
            angles = row_angles[None, :, None] - chunk[:, None, None] + 180 * np.array(SIDES_INDEX)[None, None, :]
            for name, values in zip(TABLE_FIELDS, cross_angles(ring, angles.ravel(), tolerance), strict=True):
                arrays[f"ring{ring}_{name}"][first : first + len(chunk)] = values.reshape(angles.shape)
        arrays[f"ring{ring}_turn"] = turns
        ring_meta[str(ring)] = {"pairs": list(between), "shape": list(shape), "items": [item.meta() for item in wheel_items()[ring]]}

    arrays["same_sign"] = same_sign_table()
    meta = {
        "format": FORMAT,
        "layout": layout,
        "discs": [list(group) for group in groups],
        "pointer_ring": POINTER_RING,
        "sides": list(SIDES),
        "pointers": {kind: list(sides) for kind, sides in POINTERS.items()},
        "point": point,
        "tolerance": tolerance,
        "gap": GAP,
        "anchors": [anchor_meta(anchor) for anchor in anchors],
        "target_rings": list(target_rings),
        "pairs": [pair.meta() for pair in pairs],
        "rings": ring_meta,
        "source": wheel_source(),
    }
    return Tables(meta, arrays)


def turns_against_row(pairs: tuple[Pair, ...], groups: tuple[tuple[int, ...], ...], ring: int) -> np.ndarray:
    """
    The turn of the disc of a ring against the disc of ring 2 for every combination of the choices of the pairs
    between them (raveled, the first pair slowest); [0] when the ring turns with ring 2.
    """
    between = pairs_between(groups, POINTER_RING, ring)
    sign = 1 if disc_of(groups, ring) > disc_of(groups, POINTER_RING) else -1
    combos = itertools.product(*(range(len(pairs[index - 1].choices)) for index in between))
    return np.array([sign * sum((pairs[index - 1].turn(choice) for index, choice in zip(between, combo, strict=True)), 0.0) for combo in combos])


def same_sign_table(fold: dict[str, str] | None = None) -> np.ndarray:
    """[68, 4, width]: for every place of the row, the places on rings 1 to 4 of the same sign, padded with GAP."""
    row = wheel_items()[POINTER_RING]
    found = [[find_sign(item.text, ring, fold) for ring in RINGS] for item in row]
    width = max(1, max(len(places) for per_ring in found for places in per_ring))
    out = np.full((len(row), len(RINGS), width), GAP, dtype=np.int16)
    for place, per_ring in enumerate(found):
        for column, places in enumerate(per_ring):
            out[place, column, : len(places)] = places
    return out


def describe_pointer(rotation: Rotation, place: int, kind: str = RULER, point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE) -> str:
    row = wheel_items()[POINTER_RING][place]
    lines = [f"{kind} on row place {place} {row.text} ({point_of(row, point):.2f}), {rotation.describe()}"]
    lines += [crossing.describe() for crossing in pointer(rotation, place, kind, point=point, tolerance=tolerance)]
    return "\n".join(lines)


def point_of(item: RingItem, point: float) -> float:
    return (item.start + point * item.length) % 360


def anchor_tip(item: RingItem) -> float:
    """The tip of a beak: the middle of the first v glyph of the item."""
    glyph = next(sign for sign in item.glyphs if sign.text == "v")
    return (glyph.start + ((glyph.end - glyph.start) % 360) / 2) % 360


def signed(angle: float) -> float:
    """The angle in degrees between -180 (excluded) and 180."""
    return 180 - (180 - angle) % 360


def anchor_meta(anchor: Anchor) -> dict:
    return {"ring": anchor.ring, "place": anchor.place, "text": anchor.text, "label": anchor.label}


@functools.cache
def ring_groups(layout: str) -> tuple[tuple[int, ...], ...]:
    """
    The rings 1 to 4 of every disc of the layout, the outermost disc first.

    Raises:
        ValueError: An unknown layout.
    """
    if layout not in disc.LAYOUTS:
        raise ValueError(f"unknown layout of discs {layout!r}: one of {', '.join(disc.LAYOUTS)}")
    return tuple(tuple(ring for ring in group if ring in RINGS) for group in disc.disc_rings(layout))


def disc_of(groups: tuple[tuple[int, ...], ...], ring: int) -> int:
    return next(index for index, group in enumerate(groups) if ring in group)


def pairs_between(groups: tuple[tuple[int, ...], ...], ring: int, other: int) -> tuple[int, ...]:
    """The pairs (1 to discs - 1) whose turns lie between the discs of two rings."""
    low, high = sorted((disc_of(groups, ring), disc_of(groups, other)))
    return tuple(range(low + 1, high + 1))


@functools.cache
def wheel_items() -> dict[int, tuple[RingItem, ...]]:
    """
    The items of rings 1 to 4 with their signs of the wheel and the measured arcs of their glyphs.

    Raises:
        ValueError: Items of a ring that do not follow one another clockwise or overlap.
    """
    kinds = {ring: [item.kind for item in found] for ring, found in data.rings().items()}
    out = {}
    for ring in RINGS:
        out[ring] = tuple(RingItem(item.ring, item.place, item.text, kinds[ring][item.place], item.start, item.end, tuple(Sign(glyph.text, glyph.start, glyph.end, glyph.quality) for glyph in item.glyphs), signs_of(item)) for item in data.glyphs(ring))
        ring_layout_of(out[ring])
    return out


def signs_of(item: data.GlyphItem) -> tuple[Sign, ...]:
    """The glyphs of an item joined into signs of the wheel: ch, sh and 169v one sign each."""
    glyphs = list(item.glyphs)
    out = []
    index = 0
    while index < len(glyphs):
        glyph = glyphs[index]
        if index + 1 < len(glyphs) and (glyph.text, glyphs[index + 1].text) in MERGED:
            following = glyphs[index + 1]
            out.append(Sign(glyph.text + following.text, glyph.start, following.end, worse(glyph.quality, following.quality)))
            index += 2
            continue
        out.append(Sign(glyph.text, glyph.start, glyph.end, glyph.quality))
        index += 1
    return tuple(out)


def worse(quality: str, other: str) -> str:
    return quality if quality == other else f"{quality}+{other}"


@functools.cache
def ring_layout(ring: int) -> RingLayout:
    return ring_layout_of(wheel_items()[ring])


def ring_layout_of(items: tuple[RingItem, ...]) -> RingLayout:
    origin = items[0].start
    starts = np.round([(item.start - origin) % 360 for item in items], ANGLE_DECIMALS)
    lengths = np.round([item.length for item in items], ANGLE_DECIMALS)
    ends = starts + lengths
    if np.any(np.diff(starts) <= 0) or np.any(ends[:-1] > starts[1:] + OVERLAP_SLACK) or ends[-1] > 360 + OVERLAP_SLACK:
        raise ValueError(f"ring {items[0].ring}: the items do not follow one another clockwise without overlap")

    signs = tuple(np.array([((sign.start - item.start) % 360, (sign.start - item.start) % 360 + (sign.end - sign.start) % 360) for sign in item.signs]) for item in items)
    return RingLayout(origin, starts, lengths, ends, signs, np.array([len(item.signs) for item in items]))


def wheel_source() -> dict:
    found = {data.paths.relative(data.paths.RINGS): data.rings()[1][0].source.sha256, data.paths.relative(data.paths.GLYPH_ANGLES): data.glyphs(1)[0].source.sha256}
    return {"files": found, "reading": "remotefox"}


@dataclass(frozen=True)
class Aim:
    """An anchor aimed at a target item (ring, place): the pair it turns and the turn of its inner disc against its outer one."""

    anchor: Anchor
    target: tuple[int, int]
    pair: int
    turn: float

    def meta(self) -> dict:
        target = wheel_items()[self.target[0]][self.target[1]]
        return {"anchor": anchor_meta(self.anchor), "target": {"ring": self.target[0], "place": self.target[1], "text": target.text}, "turn": self.turn}


@dataclass(frozen=True)
class Pair:
    """Two neighbouring discs (index - 1 outer, index inner) and the choices of their turn; choice 0 is the drawn wheel."""

    index: int
    choices: tuple[Aim | None, ...]

    def turn(self, choice: int) -> float:
        found = self.choices[choice]
        return 0.0 if found is None else found.turn

    def meta(self) -> dict:
        return {"pair": self.index, "outer_disc": self.index - 1, "inner_disc": self.index, "choices": [None if found is None else found.meta() for found in self.choices]}


@dataclass(frozen=True)
class Rotation:
    """
    The discs of a layout as they stand: the turn of every pair (inner disc against outer), and the aim that chose
    it (None: drawn). Rotation.zero(layout) is the wheel as drawn.
    """

    layout: str
    turns: tuple[float, ...]
    aims: tuple[Aim | None, ...]

    @classmethod
    def zero(cls, layout: str = disc.DEFAULT_LAYOUT) -> Rotation:
        count = len(ring_groups(layout)) - 1
        return cls(layout, (0.0,) * count, (None,) * count)

    @classmethod
    def of(cls, layout: str, *aims: Aim) -> Rotation:
        """
        The rotation chosen by aims, at most one per pair; the other pairs stay drawn.

        Raises:
            ValueError: Two aims for one pair.
        """
        found = list(cls.zero(layout).aims)
        for chosen in aims:
            if found[chosen.pair - 1] is not None:
                raise ValueError(f"two aims for pair {chosen.pair}")
            found[chosen.pair - 1] = chosen
        return cls(layout, tuple(0.0 if chosen is None else chosen.turn for chosen in found), tuple(found))

    def disc_turn(self, index: int) -> float:
        """The turn of a disc against the outermost one (disc 0)."""
        return sum(self.turns[:index]) % 360

    def turn(self, ring: int) -> float:
        return self.disc_turn(disc_of(ring_groups(self.layout), ring))

    def relative(self, ring: int, other: int) -> float:
        """The turn of the disc of `ring` against the disc of `other`: exactly 0 on one disc, summed as the tables sum it."""
        groups = ring_groups(self.layout)
        sign = 1 if disc_of(groups, ring) > disc_of(groups, other) else -1
        return sign * sum((self.turns[index - 1] for index in pairs_between(groups, ring, other)), 0.0)

    def wheel(self) -> disc.Wheel:
        """The same position as a box.wheel.disc.Wheel (its rulers cut units the old way, ch = e e)."""
        return disc.Wheel(self.layout, False, tuple(self.disc_turn(index) for index in range(len(self.turns) + 1)))

    def describe(self) -> str:
        if not any(self.aims):
            return f"discs {self.layout} as drawn"
        aims = "; ".join(f"pair {index + 1}: {chosen.anchor.text} r{chosen.anchor.ring}:{chosen.anchor.place} at r{chosen.target[0]}:{chosen.target[1]} {chosen.turn:+.2f}" for index, chosen in enumerate(self.aims) if chosen is not None)
        return f"discs {self.layout}, {aims}"


@dataclass(frozen=True)
class Crossing:
    """
    Where a line crosses a ring: the drawn angle on the ring, the item (its place, GAP in a gap), the cut (signs
    left of the line), the sign it passes through (-1 between signs), clearance (degrees: + inside, - in a gap),
    margin (degrees to the nearest middle of a sign, NaN outside an item), the items left and right of the line.
    """

    ring: int
    side: int
    angle: float
    item: int
    cut: int
    through: int
    clearance: float
    margin: float
    left: int
    right: int

    @property
    def is_gap(self) -> bool:
        """The line falls between two items (also when a tolerance took the nearer one)."""
        return self.clearance < 0

    def text(self) -> str | None:
        return None if self.item == GAP else wheel_items()[self.ring][self.item].text

    def halves(self) -> tuple[str, str]:
        """The item cut by the line: the signs left of it and right of it."""
        if self.item == GAP:
            raise ValueError("a gap has no halves")
        signs = [sign.text for sign in wheel_items()[self.ring][self.item].signs]
        return "".join(signs[: self.cut]), "".join(signs[self.cut :])

    def describe(self) -> str:
        items = wheel_items()[self.ring]
        where = f"ring {self.ring} {SIDES[self.side]:<5} {self.angle:7.2f}"
        if self.item == GAP:
            return f"{where}  gap between {items[self.left].text} and {items[self.right].text} ({-self.clearance:.2f} to the nearer)"
        left, right = self.halves()
        near = f"  near: in a gap {-self.clearance:.2f} from it" if self.is_gap else f"  margin {self.margin:.2f}"
        return f"{where}  r{self.ring}:{self.item} {items[self.item].text:<10} {left}|{right}" + near


@dataclass(frozen=True)
class Sign:
    text: str
    start: float
    end: float
    quality: str


@dataclass(frozen=True)
class RingItem:
    """An item of rings 1 to 4: its measured glyphs and its signs of the wheel (ch, sh, 169v joined)."""

    ring: int
    place: int
    text: str
    kind: str
    start: float
    end: float
    glyphs: tuple[Sign, ...]
    signs: tuple[Sign, ...]

    @property
    def length(self) -> float:
        return (self.end - self.start) % 360

    def meta(self) -> dict:
        return {
            "place": self.place,
            "text": self.text,
            "kind": self.kind,
            "start": self.start,
            "end": self.end,
            "signs": [[sign.text, sign.start, sign.end, sign.quality] for sign in self.signs],
        }


@dataclass(frozen=True, eq=False)
class RingLayout:
    """A ring in degrees from the start of its place 0: starts, lengths and ends of its items, the arcs of their signs."""

    origin: float
    starts: np.ndarray
    lengths: np.ndarray
    ends: np.ndarray
    signs: tuple[np.ndarray, ...]
    sign_counts: np.ndarray


@dataclass(frozen=True)
class Tables:
    """The tables of a layout: meta (JSON) and the arrays named in README.md, "Tabulky pro VM2"."""

    meta: dict
    arrays: dict[str, np.ndarray]

    def save(self, path: Path) -> None:
        np.savez_compressed(path, meta=np.array(json.dumps(self.meta, ensure_ascii=False)), **self.arrays)

    @classmethod
    def load(cls, path: Path) -> Tables:
        """
        Raises:
            ValueError: A file of another format.
        """
        with np.load(path) as found:
            meta = json.loads(str(found["meta"]))
            if meta.get("format") != FORMAT:
                raise ValueError(f"{path}: format {meta.get('format')!r}, expected {FORMAT!r}")
            return cls(meta, {name: found[name] for name in found.files if name != "meta"})

    @property
    def choice_counts(self) -> tuple[int, ...]:
        return tuple(len(pair["choices"]) for pair in self.meta["pairs"])

    def index(self, ring: int, choices: tuple[int, ...]) -> int:
        """The first index of ring k's tables for a rotation given as one choice per pair."""
        between = self.meta["rings"][str(ring)]["pairs"]
        if not between:
            return 0
        return int(np.ravel_multi_index(tuple(choices[index - 1] for index in between), tuple(self.choice_counts[index - 1] for index in between)))

    def lookup(self, ring: int, choices: tuple[int, ...], place: int, side: int = FRONT) -> dict[str, float | int]:
        at = (self.index(ring, choices), place, side)
        return {name: self.arrays[f"ring{ring}_{name}"][at].item() for name in TABLE_FIELDS}

    def dense(self, name: str = "item") -> np.ndarray:
        """One field for every rotation (the raveled choices of all pairs), place, side and ring 1 to 4: [rotation, 68, 2, 4]."""
        counts = self.choice_counts
        every = np.indices(counts).reshape(len(counts), -1) if counts else np.zeros((0, 1), dtype=np.int64)
        out = []
        for ring in RINGS:
            between = self.meta["rings"][str(ring)]["pairs"]
            index = np.ravel_multi_index(tuple(every[pair - 1] for pair in between), tuple(counts[pair - 1] for pair in between)) if between else np.zeros(every.shape[1], dtype=np.int64)
            out.append(self.arrays[f"ring{ring}_{name}"][index])
        return np.stack(out, axis=-1)

    def nbytes(self) -> int:
        return sum(array.nbytes for array in self.arrays.values())

    def describe(self) -> str:
        shapes = ", ".join(f"ring {ring} {self.meta['rings'][str(ring)]['shape']}" for ring in RINGS if str(ring) in self.meta["rings"])
        rotations = int(np.prod(self.choice_counts, dtype=np.int64))
        return f"layout {self.meta['layout']}, pairs {list(self.choice_counts)} choices, {rotations} rotations; {shapes}; {self.nbytes() / 1e6:.2f} MB in memory"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
