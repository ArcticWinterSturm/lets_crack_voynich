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
Point     where a line through an item crosses it: `point` is the fraction of the item's arc, 0.5 its middle (the
          default; RemoteFox 1 Nov 2026: "by default I would go for the middle of the sign. not the start nor the
          end."), 0 its start, 1 its end. It is where a pointer goes through its sign of the row and where an aim
          puts its target under the tip of the beak. The strips images/teorie/f57v_strips_q*.jpg draw their columns
          at the starts of the row signs (point 0): there 169v of quarters 2 and 4 has a gap above it, in the
          middle yty and shkeal.
Crossing  what a line at a drawn angle crosses on a ring: the item (its place on the ring from 0) or a gap (GAP,
          with the items left and right of the line). clearance is in degrees: positive inside the item (to its
          nearer end), negative in a gap (to the nearer item). tolerance (degrees, default 0) lets a gap closer
          than that count as the nearer item; such a crossing keeps its negative clearance, so the gap stays
          recognisable (the failure condition for a bench as an exception) and is never silently the nearest item.
Run       RemoteFox 1 Nov 2026: "v + r is not vr, but a separate sign v and a separate sign r", "this holds for all
          pairs of signs on the wheel. there is e.g. 'd o l'. it needs to support both 'dol' and three separate
          signs". A run is a maximal sequence of at least two neighbouring items of kind "mark" (box.sources.wheel)
          on one ring whose gaps are at most RunRule.gap glyph heights of the ring (median outer minus inner radius
          of its glyphs, so one rule fits rings of every radius). The default 1.2: every gap between two items of
          rings 1, 3 and 4 is at most 0.91 glyph heights but the two seams at the zero of rings 3 and 4 (1.47,
          1.50), so no run joins across the start of a ring. Ring 2 (the row, the pointer's ring) has no runs by
          default. Mode: separate (every item alone), joined (a run is one item: its signs joined, its arc from the
          start of its first item to the end of its last, cut inside by signs as a word), both (the default: the
          two readings are alternatives). Every crossing carries its joined reading (Crossing.joined,
          Crossing.readings(mode)); in joined and both mode an aim also targets a run (its point); step(...,
          joined=True) counts a run as one item. An anchor stays its item (v r1:35 aims, vr is a run).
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
1 back). Tables.dense() expands them to [rotation, place, side, ring] in one step. Unless the mode is separate,
every ring also has the joined reading (ring{k}_run and its cut, through, clearance, margin) and its runs.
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

from box.wheel import cut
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
NO_RUN = -1
MARK = "mark"
DEFAULT_POINT = 0.5
DEFAULT_TOLERANCE = 0.0
DEFAULT_UNDER = cut.NEARER
DEFAULT_RUN_GAP = 1.2
RUN_RINGS = (1, 3, 4)
SEPARATE = "separate"
JOINED = "joined"
BOTH = "both"
MODES = (SEPARATE, JOINED, BOTH)
DEFAULT_MODE = BOTH
FORMAT = "vm2_geometry/3"
OVERLAP_SLACK = 1e-6
TURNS_PER_CHUNK = 2048
ANGLE_DECIMALS = 9
SIDES_INDEX = (FRONT, BACK)
TABLE_FIELDS = ("item", "cut", "through", "clearance", "margin", "left", "right", "first", "last")
TABLE_TYPES = (np.int16, np.int8, np.int8, np.float32, np.float32, np.int16, np.int16, np.int8, np.int8)
RUN_FIELDS = ("run", "run_cut", "run_through", "run_clearance", "run_margin", "run_first", "run_last")
RUN_TYPES = (np.int16, np.int8, np.int8, np.float32, np.float32, np.int8, np.int8)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="python -m box.wheel.geometry_vm", description="The geometry of the wheel as data for VM2.")
    commands = parser.add_subparsers(dest="command", required=True)
    pointer_command = commands.add_parser("pointer", help="what a pointer on a place of the row crosses, the wheel as drawn")
    pointer_command.add_argument("place", type=int, help="place of the row, 0 to 67")
    pointer_command.add_argument("--kind", choices=tuple(POINTERS), default=RULER)
    pointer_command.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE)
    runs_command = commands.add_parser("runs", help="the runs of neighbouring marks on every ring")
    count_command = commands.add_parser("count", help="how many turns a layout has with the default anchors")
    count_command.add_argument("--layout", default=disc.DEFAULT_LAYOUT)
    tables_command = commands.add_parser("tables", help="build the tables of a layout and save them as .npz")
    tables_command.add_argument("out", type=Path)
    tables_command.add_argument("--layout", default=disc.DEFAULT_LAYOUT)
    tables_command.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE)
    for command in (pointer_command, count_command, tables_command):
        command.add_argument("--mode", choices=MODES, default=DEFAULT_MODE, help="runs of marks: separate, joined or both")
    for command in (pointer_command, tables_command):
        command.add_argument("--point", type=float, default=DEFAULT_POINT, help="fraction of an item's arc a line goes through: 0 start, 0.5 middle, 1 end")
    for command in (pointer_command, runs_command, count_command, tables_command):
        command.add_argument("--run-gap", type=float, default=DEFAULT_RUN_GAP, help="largest gap inside a run, in glyph heights of the ring")
    args = parser.parse_args(argv)
    rule = RunRule(args.run_gap)

    if args.command == "pointer":
        print(describe_pointer(Rotation.zero(disc.DEFAULT_LAYOUT), args.place, args.kind, args.point, args.tolerance, args.mode, rule))
    elif args.command == "runs":
        for ring in RINGS:
            for found in runs(ring, rule):
                print(found.describe())
    elif args.command == "count":
        for pair in pair_choices(args.layout, mode=args.mode, rule=rule):
            print(f"pair {pair.index} (disc {pair.index - 1} | disc {pair.index}): {len(pair.choices)} choices")
        print(f"rotations {rotation_count(args.layout, mode=args.mode, rule=rule)}")
    else:
        tables = build_tables(args.layout, point=args.point, tolerance=args.tolerance, mode=args.mode, rule=rule)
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


@dataclass(frozen=True)
class RunRule:
    """Which neighbouring marks form a run: the largest gap inside a run in glyph heights of the ring, and the rings that have runs."""

    gap: float = DEFAULT_RUN_GAP
    rings: tuple[int, ...] = RUN_RINGS


DEFAULT_RUN_RULE = RunRule()
NO_RUNS = RunRule(rings=())


def pair_choices(
    layout: str,
    anchors: tuple[Anchor, ...] = ANCHORS,
    target_rings: tuple[int, ...] = RINGS,
    point: float = DEFAULT_POINT,
    mode: str = DEFAULT_MODE,
    rule: RunRule = DEFAULT_RUN_RULE,
) -> tuple[Pair, ...]:
    """
    Every pair of neighbouring discs of the layout with its choices: choice 0 the drawn wheel, then every anchor of
    one disc aimed at every target of target_rings on the other (targets(ring, mode, rule): items, runs or both).

    Raises:
        ValueError: An unknown layout or mode, or an anchor whose text the wheel does not have at its place.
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
                        choices.extend(aim(layout, anchor, (ring, place), point, run) for place, run in targets(ring, mode, rule))
        pairs.append(Pair(index, tuple(choices)))
    return tuple(pairs)


def targets(ring: int, mode: str = DEFAULT_MODE, rule: RunRule = DEFAULT_RUN_RULE) -> tuple[tuple[int, Run | None], ...]:
    """
    What an aim can target on a ring, clockwise, as (place, run): separate every item (run None), joined the items
    outside runs and every run (at its first place), both every item and every run right after its first item.

    Raises:
        ValueError: An unknown mode.
    """
    if mode not in MODES:
        raise ValueError(f"unknown mode {mode!r}: one of {', '.join(MODES)}")

    of_item = item_runs(ring, rule)
    found = runs(ring, rule)
    out = []
    for place in range(len(wheel_items()[ring])):
        run = found[of_item[place]] if of_item[place] != NO_RUN else None
        if mode != JOINED or run is None:
            out.append((place, None))
        if mode != SEPARATE and run is not None and run.places[0] == place:
            out.append((place, run))
    return tuple(out)


def aim(layout: str, anchor: Anchor, target: tuple[int, int], point: float = DEFAULT_POINT, run: Run | None = None) -> Aim:
    """
    The turn that puts the target under the tip of the anchor (the item at target = (ring, place), or the run when
    given, its first place being target): the pair of the two discs and the turn of its inner disc against its
    outer one, in degrees from -180 to 180.

    Raises:
        ValueError: Anchor and target on the same disc, or on discs that are not neighbours.
    """
    groups = ring_groups(layout)
    anchor_disc = disc_of(groups, anchor.ring)
    target_disc = disc_of(groups, target[0])
    if abs(anchor_disc - target_disc) != 1:
        raise ValueError(f"anchor on disc {anchor_disc}, target on disc {target_disc} of {layout!r}: an aim joins neighbouring discs")

    tip = anchor_tip(wheel_items()[anchor.ring][anchor.place])
    at = point_of(wheel_items()[target[0]][target[1]] if run is None else run, point)
    turn = tip - at if target_disc > anchor_disc else at - tip
    return Aim(anchor, target, max(anchor_disc, target_disc), signed(turn), run)


def rotation_count(layout: str, anchors: tuple[Anchor, ...] = ANCHORS, target_rings: tuple[int, ...] = RINGS, mode: str = DEFAULT_MODE, rule: RunRule = DEFAULT_RUN_RULE) -> int:
    return int(np.prod([len(pair.choices) for pair in pair_choices(layout, anchors, target_rings, mode=mode, rule=rule)], dtype=np.int64))


def thread(
    rotation: Rotation,
    source: tuple[int, int],
    ring: int,
    side: int = FRONT,
    point: float = DEFAULT_POINT,
    tolerance: float = DEFAULT_TOLERANCE,
    rule: RunRule = DEFAULT_RUN_RULE,
    under: str = DEFAULT_UNDER,
) -> Crossing:
    """A line from the centre through the item `source` (ring, place) and what it crosses on `ring` (back: across the centre)."""
    item = wheel_items()[source[0]][source[1]]
    angle = point_of(item, point) - rotation.relative(ring, source[0]) + 180 * side
    return crossing_at(ring, angle, side, tolerance, rule, under)


def above(rotation: Rotation, source: tuple[int, int], point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE, rule: RunRule = DEFAULT_RUN_RULE) -> Crossing:
    """The neighbouring ring outward (ring 1 is outermost) at the same angle; on the strips the ring above."""
    if source[0] == RINGS[0]:
        raise ValueError(f"ring {source[0]} has no ring above it")
    return thread(rotation, source, source[0] - 1, FRONT, point, tolerance, rule)


def below(rotation: Rotation, source: tuple[int, int], point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE, rule: RunRule = DEFAULT_RUN_RULE) -> Crossing:
    """The neighbouring ring inward at the same angle; on the strips the ring below."""
    if source[0] == RINGS[-1]:
        raise ValueError(f"ring {source[0]} has no ring below it")
    return thread(rotation, source, source[0] + 1, FRONT, point, tolerance, rule)


def opposite(rotation: Rotation, source: tuple[int, int], ring: int, point: float = DEFAULT_POINT, tolerance: float = DEFAULT_TOLERANCE, rule: RunRule = DEFAULT_RUN_RULE) -> Crossing:
    return thread(rotation, source, ring, BACK, point, tolerance, rule)


def pointer(
    rotation: Rotation,
    place: int,
    kind: str = THREAD,
    rings: tuple[int, ...] = RINGS,
    point: float = DEFAULT_POINT,
    tolerance: float = DEFAULT_TOLERANCE,
    rule: RunRule = DEFAULT_RUN_RULE,
    under: str = DEFAULT_UNDER,
) -> tuple[Crossing, ...]:
    """What a thread or a ruler standing on a place of the row crosses: every side of the kind, every ring."""
    return tuple(thread(rotation, (POINTER_RING, place), ring, side, point, tolerance, rule, under) for side in POINTERS[kind] for ring in rings)


def step(crossing: Crossing, k: int, joined: bool = False, rule: RunRule = DEFAULT_RUN_RULE) -> int:
    """
    The place of the k-th item right (k > 0, clockwise, the way the ring reads) or left (k < 0) of a crossing; from
    a gap +1 is the item right of the line and -1 the item left of it. joined: a run is one item, standing for it
    is its first place (the crossing must come from the same rule).
    """
    firsts, unit_of = units(crossing.ring, rule if joined else NO_RUNS)
    count = len(firsts)
    if joined and crossing.joined is not None and crossing.joined.clearance >= 0:
        return firsts[(unit_of[crossing.joined.run.places[0]] + k) % count]
    if crossing.item != GAP and crossing.clearance >= 0:
        return firsts[(unit_of[crossing.item] + k) % count]
    if k > 0:
        return firsts[(unit_of[crossing.right] + k - 1) % count]
    return firsts[(unit_of[crossing.left] + k + 1) % count]


def find_sign(text: str, ring: int, fold: dict[str, str] | None = None) -> tuple[int, ...]:
    """The places of the items of a ring that are the sign `text` (fold: signs read as one, e.g. {"p": "f"}; none by default)."""
    fold = fold or {}
    return tuple(item.place for item in wheel_items()[ring] if fold.get(item.text, item.text) == fold.get(text, text))


def cross(rotation: Rotation, ring: int, world: float, side: int = FRONT, tolerance: float = DEFAULT_TOLERANCE, rule: RunRule = DEFAULT_RUN_RULE, under: str = DEFAULT_UNDER) -> Crossing:
    """What a line at the angle `world` (as the wheel stands) crosses on a ring."""
    return crossing_at(ring, (world - rotation.turn(ring)) % 360, side, tolerance, rule, under)


def crossing_at(ring: int, angle: float, side: int = FRONT, tolerance: float = DEFAULT_TOLERANCE, rule: RunRule = DEFAULT_RUN_RULE, under: str = DEFAULT_UNDER) -> Crossing:
    """What a line at a drawn angle of a ring crosses on it, with the joined reading when it is on a run."""
    angles = np.array([angle])
    separate = cross_angles(ring, angles, tolerance, under)
    nearer = separate if under == cut.NEARER else cross_angles(ring, angles, tolerance, cut.NEARER)
    run, *of_run = (value.item() for value in cross_runs(ring, angles, separate, tolerance, rule, under))
    run_nearer = cross_runs(ring, angles, nearer, tolerance, rule, cut.NEARER)[1].item()
    joined = None if run == NO_RUN else RunCrossing(runs(ring, rule)[run], side, angle % 360, *of_run, run_nearer)
    return Crossing(ring, side, angle % 360, *(value.item() for value in separate), nearer[1].item(), joined)


def cross_angles(ring: int, angles: np.ndarray, tolerance: float = DEFAULT_TOLERANCE, under: str = DEFAULT_UNDER) -> tuple[np.ndarray, ...]:
    """
    Crossings of a ring at drawn angles, vectorised: item (GAP in a gap beyond tolerance), cut, through, clearance,
    margin, left, right (left and right are the item itself inside it), first, last (TABLE_FIELDS).
    """
    return cross_layout(ring_layout(ring), angles, tolerance, under)


def cross_runs(ring: int, angles: np.ndarray, separate: tuple[np.ndarray, ...], tolerance: float = DEFAULT_TOLERANCE, rule: RunRule = DEFAULT_RUN_RULE, under: str = DEFAULT_UNDER) -> tuple[np.ndarray, ...]:
    """
    The joined reading of the crossings `separate` (cross_angles at the same angles): run (NO_RUN where the line is
    not on a run), cut, through, clearance, margin, first and last by the signs of the run (RUN_FIELDS). A line is on a run when the separate
    reading is one of its items (also taken by tolerance) or a gap between two of them.
    """
    found = runs(ring, rule)
    if not found:
        nothing = np.zeros(len(angles), dtype=np.int64)
        return np.full(len(angles), NO_RUN), nothing, np.full(len(angles), -1), np.full(len(angles), np.nan), np.full(len(angles), np.nan), nothing, nothing

    run, signs_left, through, clearance, margin, _, _, first, last = cross_layout(run_layout(ring, rule), angles, tolerance, under)
    item, _, _, _, _, left, right, _, _ = separate
    of_item = item_runs(ring, rule)
    on_item = (item != GAP) & (of_item[np.maximum(item, 0)] == run)
    in_gap = (item == GAP) & (of_item[left] == run) & (of_item[right] == run)
    valid = (run != GAP) & (on_item | in_gap)
    return (
        np.where(valid, run, NO_RUN),
        np.where(valid, signs_left, 0),
        np.where(valid, through, -1),
        np.where(valid, clearance, np.nan),
        np.where(valid, margin, np.nan),
        np.where(valid, first, 0),
        np.where(valid, last, 0),
    )


def cross_layout(layout: cut.Layout, angles: np.ndarray, tolerance: float, under: str = DEFAULT_UNDER) -> tuple[np.ndarray, ...]:
    """
    cross_angles over any layout: the items of a ring, or its runs (run_layout). What the line crosses is
    box.wheel.cut.cross_many. Two facts need no rule: `first`, the signs that lie whole before the line, and `last`,
    those and the sign under it (first == last between two signs); every rule of box.wheel.cut is a choice between
    them (Crossing.splits). `cut` is the one cut of the rule `under`, so only of a rule that gives one.

    Raises:
        ValueError: A rule for the sign under the line that does not give one cut (take first and last).
    """
    crossed = cut.cross_many(layout, angles, tolerance)
    if under == cut.NEARER:
        signs_left = crossed.nearer
    elif under == cut.BEFORE:
        signs_left = crossed.before + (crossed.through >= 0)
    elif under == cut.AFTER:
        signs_left = crossed.before
    else:
        raise ValueError(f"the field `cut` is one cut per line: the sign under it goes {cut.NEARER}, {cut.BEFORE} or {cut.AFTER}, not {under!r}; `first` and `last` hold every rule")
    last = crossed.before + (crossed.through >= 0)
    return crossed.item, signs_left, crossed.through, crossed.clearance, crossed.margin, crossed.left, crossed.right, crossed.before, last


def build_tables(
    layout: str = disc.DEFAULT_LAYOUT,
    anchors: tuple[Anchor, ...] = ANCHORS,
    target_rings: tuple[int, ...] = RINGS,
    rings: tuple[int, ...] = RINGS,
    point: float = DEFAULT_POINT,
    tolerance: float = DEFAULT_TOLERANCE,
    mode: str = DEFAULT_MODE,
    rule: RunRule = DEFAULT_RUN_RULE,
    row_points: tuple[float, ...] | None = None,
    under: str = DEFAULT_UNDER,
) -> Tables:
    """
    For every output ring, every combination of the choices of the pairs that move it against ring 2, every place
    of the row and both sides: what the pointer crosses (the format in README.md, "Tabulky pro VM2"); unless the
    mode is separate, also the joined reading and the runs of every ring.

    row_points: the points of the pointer inside its sign of the row as an axis (RemoteFox 7 Nov 2026: the point of
    the thread carries text; ROW_POINTS start, middle, end), the place axis then 68 x len(row_points), the point
    slowest (index point x 68 + place); `point` stays the point an aim puts under the beak. None: the pointer goes
    through `point`, 68 places, the tables as before.

    under: to which side the sign under the line goes in the field `cut` (box.wheel.cut: nearer, before or after);
    written into meta["under"]. The fields `first` and `last` hold the cut under every rule, also both and skip.

    Raises:
        ValueError: An unknown layout or mode, or a row point outside 0..1.
    """
    if row_points is not None and (not row_points or any(not 0 <= p <= 1 for p in row_points)):
        raise ValueError(f"row points are fractions of the sign's arc from 0 to 1, not {row_points!r}")

    pairs = pair_choices(layout, anchors, target_rings, point, mode, rule)
    groups = ring_groups(layout)
    row = wheel_items()[POINTER_RING]
    pointer_points = (point,) if row_points is None else row_points
    row_angles = np.array([point_of(item, at) for at in pointer_points for item in row])
    with_runs = mode != SEPARATE
    fields = tuple(zip(TABLE_FIELDS, TABLE_TYPES, strict=True)) + (tuple(zip(RUN_FIELDS, RUN_TYPES, strict=True)) if with_runs else ())
    arrays: dict[str, np.ndarray] = {}
    ring_meta = {}

    for ring in rings:
        between = pairs_between(groups, POINTER_RING, ring)
        turns = turns_against_row(pairs, groups, ring)
        shape = (len(turns), len(row_angles), len(SIDES_INDEX))
        for name, dtype in fields:
            arrays[f"ring{ring}_{name}"] = np.empty(shape, dtype=dtype)
        for first in range(0, len(turns), TURNS_PER_CHUNK):
            chunk = turns[first : first + TURNS_PER_CHUNK]
            angles = (row_angles[None, :, None] - chunk[:, None, None] + 180 * np.array(SIDES_INDEX)[None, None, :]).ravel()
            found = cross_angles(ring, angles, tolerance, under)
            if with_runs:
                found += cross_runs(ring, angles, found, tolerance, rule, under)
            for (name, _), values in zip(fields, found, strict=True):
                arrays[f"ring{ring}_{name}"][first : first + len(chunk)] = values.reshape(len(chunk), *shape[1:])
        arrays[f"ring{ring}_turn"] = turns
        ring_runs = runs(ring, rule) if with_runs else ()
        of_item = item_runs(ring, rule) if with_runs else np.full(len(wheel_items()[ring]), NO_RUN)
        if with_runs:
            arrays[f"ring{ring}_item_run"] = of_item.astype(np.int16)
            arrays[f"ring{ring}_runs"] = np.array([[run.places[0], len(run.places)] for run in ring_runs], dtype=np.int16).reshape(-1, 2)
        items = [item.meta() | {"run": int(of_item[item.place])} for item in wheel_items()[ring]]
        ring_meta[str(ring)] = {"pairs": list(between), "shape": list(shape), "items": items, "runs": [run.meta() for run in ring_runs]}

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
        "under": under,
        "runs": {"mode": mode, "gap": rule.gap, "gap_unit": "glyph heights of the ring", "rings": list(rule.rings), "fields": list(RUN_FIELDS) if with_runs else [], "no_run": NO_RUN},
        "gap": GAP,
        "anchors": [anchor_meta(anchor) for anchor in anchors],
        "target_rings": list(target_rings),
        "pairs": [pair.meta() for pair in pairs],
        "rings": ring_meta,
        "source": wheel_source(),
    }
    if row_points is not None:
        meta["row_points"] = list(row_points)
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


def describe_pointer(
    rotation: Rotation,
    place: int,
    kind: str = RULER,
    point: float = DEFAULT_POINT,
    tolerance: float = DEFAULT_TOLERANCE,
    mode: str = DEFAULT_MODE,
    rule: RunRule = DEFAULT_RUN_RULE,
) -> str:
    row = wheel_items()[POINTER_RING][place]
    lines = [f"{kind} on row place {place} {row.text} ({point_of(row, point):.2f}), {rotation.describe()}"]
    for crossing in pointer(rotation, place, kind, point=point, tolerance=tolerance, rule=rule):
        lines += [reading.describe() for reading in crossing.readings(mode)]
    return "\n".join(lines)


def point_of(item: RingItem | Run, point: float) -> float:
    return (item.start + point * item.length) % 360


@functools.cache
def runs(ring: int, rule: RunRule = DEFAULT_RUN_RULE) -> tuple[Run, ...]:
    """
    The runs of a ring: maximal sequences of at least two neighbouring items of kind mark whose gaps are at most
    rule.gap glyph heights of the ring, ordered by their first place; none on a ring outside rule.rings.

    Raises:
        ValueError: The whole ring would be one run.
    """
    if ring not in rule.rings:
        return ()

    items = wheel_items()[ring]
    count = len(items)
    joins = [items[place].kind == MARK and items[(place + 1) % count].kind == MARK and gap_in_heights(items[place], items[(place + 1) % count]) <= rule.gap for place in range(count)]
    if all(joins):
        raise ValueError(f"ring {ring}: every item is a mark within {rule.gap} glyph heights of the next, the whole ring would be one run")

    first = next(place for place in range(count) if not joins[place - 1])
    groups = [[first]]
    for offset in range(1, count):
        place = (first + offset) % count
        if joins[place - 1]:
            groups[-1].append(place)
        else:
            groups.append([place])

    found = sorted((group for group in groups if len(group) > 1), key=lambda group: group[0])
    return tuple(run_of(ring, index, tuple(group)) for index, group in enumerate(found))


def run_of(ring: int, index: int, places: tuple[int, ...]) -> Run:
    items = [wheel_items()[ring][place] for place in places]
    gaps = tuple(gap_in_heights(item, following) for item, following in itertools.pairwise(items))
    return Run(ring, index, places, "".join(item.text for item in items), items[0].start, items[-1].end, tuple(sign for item in items for sign in item.signs), gaps)


def gap_in_heights(item: RingItem, following: RingItem) -> float:
    """The gap between two items of a ring in glyph heights of the ring (negative when they overlap)."""
    radius, height = glyph_size(item.ring)
    return float(np.radians(signed(following.start - item.end)) * radius / height)


@functools.cache
def glyph_size(ring: int) -> tuple[float, float]:
    """The median radius of the glyphs of a ring (middle of each glyph) and their median height, in points of the scan."""
    glyphs = [glyph for item in data.glyphs(ring) for glyph in item.glyphs]
    return float(np.median([(glyph.inner + glyph.outer) / 2 for glyph in glyphs])), float(np.median([glyph.outer - glyph.inner for glyph in glyphs]))


@functools.cache
def item_runs(ring: int, rule: RunRule = DEFAULT_RUN_RULE) -> np.ndarray:
    """For every place of the ring the run it belongs to, NO_RUN outside runs."""
    out = np.full(len(wheel_items()[ring]), NO_RUN, dtype=np.int64)
    for run in runs(ring, rule):
        out[list(run.places)] = run.index
    return out


@functools.cache
def units(ring: int, rule: RunRule = DEFAULT_RUN_RULE) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """The ring with every run one item: the first place of every unit clockwise, and the unit of every place."""
    of_item = item_runs(ring, rule)
    firsts = []
    unit_of = []
    for place in range(len(of_item)):
        if of_item[place] == NO_RUN or runs(ring, rule)[of_item[place]].places[0] == place:
            firsts.append(place)
        unit_of.append(len(firsts) - 1)
    # A run across place 0 starts near the end of the ring: its places at the start belong to the last unit.
    if of_item[0] != NO_RUN and runs(ring, rule)[of_item[0]].places[0] != 0:
        unit_of = [len(firsts) - 1 if of_item[place] == of_item[0] else unit for place, unit in enumerate(unit_of)]
    return tuple(firsts), tuple(unit_of)


@functools.cache
def run_layout(ring: int, rule: RunRule = DEFAULT_RUN_RULE) -> cut.Layout:
    return ring_layout_of(runs(ring, rule))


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
    """The glyphs of an item joined into signs of the wheel (box.wheel.cut, SIGN atoms: ch, sh and 169v one sign each)."""
    out = []
    for atom in cut.atoms_of(item, cut.SIGN):
        first, last = atom.glyphs
        out.append(Sign(atom.text, atom.start, atom.end, functools.reduce(worse, (glyph.quality for glyph in item.glyphs[first:last]))))
    return tuple(out)


def worse(quality: str, other: str) -> str:
    return quality if quality == other else f"{quality}+{other}"


@functools.cache
def ring_layout(ring: int) -> cut.Layout:
    return ring_layout_of(wheel_items()[ring])


def ring_layout_of(items: tuple[RingItem, ...] | tuple[Run, ...]) -> cut.Layout:
    """
    The items of a ring, or its runs, as a layout of box.wheel.cut over their signs.

    Raises:
        ValueError: Items or signs that do not follow one another clockwise or overlap.
    """
    return cut.layout_of(tuple(tuple(cut.Atom(sign.text, (index, index + 1), sign.start, sign.end) for index, sign in enumerate(item.signs)) for item in items))


def wheel_source() -> dict:
    found = {data.paths.relative(data.paths.RINGS): data.rings()[1][0].source.sha256, data.paths.relative(data.paths.GLYPH_ANGLES): data.glyphs(1)[0].source.sha256}
    return {"files": found, "reading": "remotefox"}


@dataclass(frozen=True)
class Aim:
    """
    An anchor aimed at a target (ring, place), the item there or the run when given (target its first place): the
    pair it turns and the turn of its inner disc against its outer one.
    """

    anchor: Anchor
    target: tuple[int, int]
    pair: int
    turn: float
    run: Run | None = None

    def text(self) -> str:
        return wheel_items()[self.target[0]][self.target[1]].text if self.run is None else self.run.text

    def meta(self) -> dict:
        target = {"ring": self.target[0], "place": self.target[1], "text": self.text(), "run": NO_RUN if self.run is None else self.run.index}
        return {"anchor": anchor_meta(self.anchor), "target": target, "turn": self.turn}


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
        """The same position as a box.wheel.disc.Wheel (its rulers cut the canon's units, not the signs of the wheel)."""
        return disc.Wheel(self.layout, False, tuple(self.disc_turn(index) for index in range(len(self.turns) + 1)))

    def describe(self) -> str:
        if not any(self.aims):
            return f"discs {self.layout} as drawn"
        aims = "; ".join(f"pair {index + 1}: {chosen.anchor.text} r{chosen.anchor.ring}:{chosen.anchor.place} at r{chosen.target[0]}:{chosen.target[1]} {chosen.text()} {chosen.turn:+.2f}" for index, chosen in enumerate(self.aims) if chosen is not None)
        return f"discs {self.layout}, {aims}"


@dataclass(frozen=True)
class Crossing:
    """
    Where a line crosses a ring: the drawn angle on the ring, the item (its place, GAP in a gap), the cut (signs
    left of the line), the sign it passes through (-1 between signs), clearance (degrees: + inside, - in a gap),
    margin (degrees to the nearest middle of a sign, NaN outside an item), the items left and right of the line,
    first and last (the signs whole before the line, and those with the sign under it), nearer (the one of the two
    on the side that holds less of the sign: the cut under any rule, splits), and the joined reading when the line
    is on a run (None otherwise).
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
    first: int
    last: int
    nearer: int
    joined: RunCrossing | None = None

    @property
    def is_gap(self) -> bool:
        """The line falls between two items (also when a tolerance took the nearer one)."""
        return self.clearance < 0

    def readings(self, mode: str = DEFAULT_MODE) -> tuple[Crossing | RunCrossing, ...]:
        """
        What the line reads in a mode: separate the item (or gap), joined the run when on one, both the two.

        Raises:
            ValueError: An unknown mode.
        """
        if mode not in MODES:
            raise ValueError(f"unknown mode {mode!r}: one of {', '.join(MODES)}")
        if self.joined is None or mode == SEPARATE:
            return (self,)
        if mode == JOINED:
            return (self.joined,)
        return self, self.joined

    def text(self) -> str | None:
        return None if self.item == GAP else wheel_items()[self.ring][self.item].text

    def halves(self) -> tuple[str, str]:
        """The item cut by the line: the signs left of it and right of it."""
        if self.item == GAP:
            raise ValueError("a gap has no halves")
        signs = [sign.text for sign in wheel_items()[self.ring][self.item].signs]
        return "".join(signs[: self.cut]), "".join(signs[self.cut :])

    def splits(self, under: str) -> tuple[tuple[str, str], ...]:
        """
        The item cut by the line under a rule of box.wheel.cut for the sign under it: the piece before the line and
        the piece after it, one pair but two under `both`; `skip` leaves the sign out of both pieces.

        Raises:
            ValueError: A gap, or an unknown rule.
        """
        if self.item == GAP:
            raise ValueError("a gap has no pieces")
        return splits_of(tuple(sign.text for sign in wheel_items()[self.ring][self.item].signs), self.first, self.last, self.nearer, under)

    def describe(self) -> str:
        items = wheel_items()[self.ring]
        where = f"ring {self.ring} {SIDES[self.side]:<5} {self.angle:7.2f}"
        if self.item == GAP:
            return f"{where}  gap between {items[self.left].text} and {items[self.right].text} ({-self.clearance:.2f} to the nearer)"
        left, right = self.halves()
        near = f"  near: in a gap {-self.clearance:.2f} from it" if self.is_gap else f"  margin {self.margin:.2f}"
        return f"{where}  r{self.ring}:{self.item} {items[self.item].text:<10} {left}|{right}" + near


@dataclass(frozen=True)
class RunCrossing:
    """The joined reading of a line on a run: the run as one item, cut, through, clearance and margin by its signs."""

    run: Run
    side: int
    angle: float
    cut: int
    through: int
    clearance: float
    margin: float
    first: int
    last: int
    nearer: int

    @property
    def is_gap(self) -> bool:
        """Outside the run, taken by tolerance; a gap between two items of the run is inside it."""
        return self.clearance < 0

    def text(self) -> str:
        return self.run.text

    def halves(self) -> tuple[str, str]:
        signs = [sign.text for sign in self.run.signs]
        return "".join(signs[: self.cut]), "".join(signs[self.cut :])

    def splits(self, under: str) -> tuple[tuple[str, str], ...]:
        """The run cut by the line under a rule of box.wheel.cut (Crossing.splits)."""
        return splits_of(tuple(sign.text for sign in self.run.signs), self.first, self.last, self.nearer, under)

    def describe(self) -> str:
        left, right = self.halves()
        places = f"r{self.run.ring}:{self.run.places[0]}-{self.run.places[-1]}"
        near = f"  near: in a gap {-self.clearance:.2f} from it" if self.is_gap else f"  margin {self.margin:.2f}"
        return f"ring {self.run.ring} {SIDES[self.side]:<5} {self.angle:7.2f}  {places} run {self.run.index} {self.run.text:<6} {left}|{right}" + near


def splits_of(signs: tuple[str, ...], first: int, last: int, nearer: int, under: str) -> tuple[tuple[str, str], ...]:
    """
    The pieces before and after a line that leaves `first` signs whole before it and passes through the sign up to
    `last`, under a rule of box.wheel.cut (the same choice as cut.split, by signs).

    Raises:
        ValueError: An unknown rule.
    """
    if under not in cut.UNDERS:
        raise ValueError(f"unknown rule {under!r} for the sign under the line: one of {', '.join(cut.UNDERS)}")
    ends = {cut.BEFORE: ((last, last),), cut.AFTER: ((first, first),), cut.NEARER: ((nearer, nearer),), cut.SKIP: ((first, last),), cut.BOTH: ((first, first), (last, last))}[under]
    return tuple(dict.fromkeys(("".join(signs[:before]), "".join(signs[after:])) for before, after in ends))


@dataclass(frozen=True)
class Run:
    """
    Neighbouring marks of a ring read as one item: its index on the ring, the places of its items, their texts and
    signs joined, its arc from the start of the first item to the end of the last, the gaps inside in glyph heights.
    """

    ring: int
    index: int
    places: tuple[int, ...]
    text: str
    start: float
    end: float
    signs: tuple[Sign, ...]
    gaps: tuple[float, ...]

    @property
    def length(self) -> float:
        return (self.end - self.start) % 360

    def meta(self) -> dict:
        return {
            "index": self.index,
            "places": list(self.places),
            "text": self.text,
            "start": self.start,
            "end": self.end,
            "gaps": list(self.gaps),
            "signs": [[sign.text, sign.start, sign.end, sign.quality] for sign in self.signs],
        }

    def describe(self) -> str:
        items = " ".join(wheel_items()[self.ring][place].text for place in self.places)
        places = ", ".join(f"r{self.ring}:{place}" for place in self.places)
        gaps = ", ".join(f"{gap:.2f}" for gap in self.gaps)
        return f"ring {self.ring} run {self.index}: {self.text} ({items}) at {places}, {self.start:.2f} to {self.end:.2f}, gaps {gaps} glyph heights"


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
        fields = TABLE_FIELDS + tuple(self.meta["runs"]["fields"])
        return {name: self.arrays[f"ring{ring}_{name}"][at].item() for name in fields}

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
