"""
Discs set on signs of the row: what a knife cuts when a disc is turned until its mark lies on a sign of ring 2.

RemoteFox 10 Nov 2026: "co když prostě nastavíš něco (budu říkat zobáček, ale třeba to není zobáček ...) na písmeno co
chceš zašifrovat. ala zobáček na 3 nastavíš na "o" ve 2. pak nějaké další zobáčky a rotace dalších disků říkají co máš
uříznout z kterého slova, prostě to jen opíšeš z těch prstenců"; "určitě se nenastavují na uhel, ale na znak".

Place     one of the 68 signs of the row, counted from the `o` on the line of the beginning (place 0), clockwise;
          place // 17 is its quarter, place % 17 the sign of the row.
Dial      a marker (box.wheel.knife) of a turning disc. The disc is set on a place when the dial's line lies on the
          middle of that sign of the row; the row stands on the disc that does not turn (LAYOUT: rings 1 and 2).
Table     for a knife, a kind of piece and a rule: per place of the dial of the marker's disc and per place of the dial
          of the ring's disc, the piece the knife cuts (table). A disc without a dial stands as drawn and has one row
          or column. What is cut is box.wheel.cut; nothing is computed here again.
Kinds     whole, before and after the line (cut.pieces under the rule), `on`: the sign the line lies on, by itself,
          and `around`: the item without that sign (RemoteFox 8 Nov 2026: "pokud jo, tak vynechas znak").
          The rule `both` leaves the reader a choice and is refused: what is cut must follow from the wheel.
          `head` and `tail` cut by the sign under the line as steps.py's fixed cuts `before` and `after` do for the
          thread (round_trip_prefix.py): from the item's start to that sign with it, and from it to the item's end,
          the whole item when the sign is its last or first; between two signs the one whose middle is nearer. The
          rule's `under` plays no part in them.
Nearest   a line in the gap between two items cuts nothing, or (nearest=True, as steps.Wheel(aim="nearest") for the
          thread; RemoteFox 3 Nov 2026: a human would not drop half the programs for where a thread happens to fall)
          the nearer item as if the line lay on its edge sign: the first sign when the line falls before the item,
          the last when after it, and that sign is then the sign under the line for every kind.
Counts    (RemoteFox 24 Nov 2026, the wheel agent's chat: "takze se nejspis nekraji niti, ale pocitanim pismen") the
          line only picks the item; what is copied out of it is a number of its signs, wherever the line lies in
          it: `first<n>`, `last<n>` (an item shorter than n whole), `dropfirst<n>`, `droplast<n>` (nothing where
          that leaves nothing), n 1 to COUNT_MOST, named as steps.py's BY_EDGE.
Row       (the agent's axis of 24 Nov 2026, none of his words) the number counted on the row, which a copy of the
          wheel keeps where it does not keep the line inside an item: row_count_table's `firstrow` copies as many
          signs from the item's start as signs of the row lie under the item up to the line, the line's own sign
          among them; `lastrow` as many from its end as lie from the line to the item's end. A line in a gap taken
          as the nearer item (nearest) counts its edge sign: one.
"""

from __future__ import annotations

import functools
import dataclasses

import numpy as np

from box.wheel import cut
from box.wheel import knife

ROW = 2
PLACES = 68
QUARTER = 17
LAYOUT = "12|3|4"
AROUND = "around"
HEAD = "head"
TAIL = "tail"
COUNTED = ("first", "last", "dropfirst", "droplast")
COUNT_MOST = 6
BY_COUNT = tuple(f"{kind}{n}" for kind in COUNTED for n in range(1, COUNT_MOST + 1))
FIRST_ROW = "firstrow"
LAST_ROW = "lastrow"
BY_ROW = (FIRST_ROW, LAST_ROW)
KINDS = (cut.WHOLE, cut.BEFORE, cut.AFTER, cut.ON, AROUND, HEAD, TAIL, *BY_COUNT)
# A dial lies on the middle of a sign of the row; a sign whose middle the line passes through is under it.
ROW_SLACK = 1e-6
Letters = knife.Letters
Table = list[list[Letters | None]]
Reach = list[list[frozenset[Letters]]]
# What a line cuts out of an item depends on the item and the atoms the line lies on alone: cut once, kept.
KNOWN_PIECES: dict[tuple, Letters | None] = {}


@functools.cache
def place_angles() -> np.ndarray:
    """[68] the drawn angle of the middle of every sign of the row, place 0 first."""
    row = [atom for atoms in cut.ring_atoms(ROW, cut.SIGN) for atom in atoms]
    return np.array([(atom.start + ((atom.end - atom.start) % 360) / 2) % 360 for atom in row])


def turns(dial: knife.Marker | None) -> np.ndarray:
    """[68] the turn of the disc whose dial lies on each place of the row; [1] zero for a disc without a dial."""
    if dial is None:
        return np.zeros(1)

    return (place_angles() - dial.angle) % 360


def table(
    blade: knife.Knife,
    kind: str,
    rule: cut.Rule,
    marker_dial: knife.Marker | None,
    ring_dial: knife.Marker | None,
    nearest: bool = False,
) -> Table:
    """
    [places of the marker's disc][places of the ring's disc] the piece of `kind` the knife cuts, None where the line
    falls into a gap (nearest: onto the edge sign of the nearer item, module) or cuts no such piece. marker_dial is
    the dial of the disc that carries the knife's marker, ring_dial the dial of the disc of the ring it cuts; None
    for a disc that stands as drawn.

    Raises:
        ValueError: An unknown kind, the rule `both`, a dial on another disc than the one it is to set, or a dial
            for the disc that carries the row.
    """
    checked(blade, kind, rule, marker_dial, ring_dial)
    rows = crossed(blade, marker_dial, ring_dial, rule.atom, nearest)
    return [[piece_of(crossing, kind, rule) for crossing in row] for row in rows]


def checked(blade: knife.Knife, kind: str, rule: cut.Rule, marker_dial: knife.Marker | None, ring_dial: knife.Marker | None) -> None:
    if kind not in KINDS:
        raise ValueError(f"a piece is one of {', '.join(KINDS)}, not {kind!r}")
    if rule.under == cut.BOTH:
        raise ValueError("the rule `both` leaves the choice to the reader: a table takes one piece per standing")

    of = knife.disc_of(LAYOUT)
    for dial, ring in ((marker_dial, blade.marker.ring), (ring_dial, blade.ring)):
        if dial is not None and (of[dial.ring] != of[ring] or of[dial.ring] == of[ROW]):
            raise ValueError(f"the dial {dial.describe()} does not set the disc of ring {ring}")


@functools.lru_cache(maxsize=None)
def crossed(
    blade: knife.Knife, marker_dial: knife.Marker | None, ring_dial: knife.Marker | None, atom: str, nearest: bool = False
) -> tuple[tuple[cut.Crossing, ...], ...]:
    """
    [places of the marker's disc][places of the ring's disc] what the knife's line crosses on its ring (the fact,
    kept); nearest: a gap as the edge sign of the nearer item (module, Nearest).
    """
    lines = (blade.marker.angle + turns(marker_dial)[:, None] - turns(ring_dial)[None, :]) % 360
    found = cut.crossings(blade.ring, lines.ravel(), atom, tolerance=360.0 if nearest else 0.0)
    if nearest:
        found = [on_edge(crossing) for crossing in found]
    width = lines.shape[1]
    return tuple(tuple(found[at : at + width]) for at in range(0, len(found), width))


def on_edge(crossing: cut.Crossing) -> cut.Crossing:
    """A gap taken as the nearer item (cut.cross with a tolerance) with the line on that item's edge sign."""
    first, last = crossing.on
    if crossing.item is None or first != last or 0 < first < len(crossing.atoms) or crossing.clearance >= 0:
        return crossing
    edge = 0 if first == 0 else len(crossing.atoms) - 1
    return dataclasses.replace(crossing, on=(edge, edge + 1), nearer=edge + (first > 0))


def reach(blade: knife.Knife, kind: str, rule: cut.Rule, marker_dial: knife.Marker | None, ring_dial: knife.Marker | None) -> Reach:
    """
    table() with the dials lying anywhere on their signs, not on the middle alone: per pair of places every piece of
    `kind` the knife cuts while each dial stays on its sign. The signs of ring 4 are 1.2 to 2.5 degrees wide and a
    dial sits on a sign of the row within a degree or so of its middle, so the middle alone is sharper than a hand
    or the scan; this is the wider side, and a cell with more than one piece leaves that choice open.

    Raises:
        ValueError: As table().
    """
    checked(blade, kind, rule, marker_dial, ring_dial)
    return [
        [frozenset(piece for crossing in cell if (piece := piece_of(crossing, kind, rule))) for cell in row]
        for row in crossed_within(blade, marker_dial, ring_dial, rule.atom)
    ]


@functools.lru_cache(maxsize=None)
def crossed_within(
    blade: knife.Knife, marker_dial: knife.Marker | None, ring_dial: knife.Marker | None, atom: str
) -> tuple[tuple[tuple[cut.Crossing, ...], ...], ...]:
    """[places of the marker's disc][places of the ring's disc] everything the knife's line crosses while both dials stay on their signs."""
    starts, ends, found = stretches(blade.ring, atom)
    marker_from, marker_width = turn_arcs(marker_dial)
    ring_from, ring_width = turn_arcs(ring_dial)
    rows = []
    for at, wide in zip(marker_from, marker_width):
        row = []
        for other, other_wide in zip(ring_from, ring_width):
            first = (blade.marker.angle + at - other - other_wide) % 360
            inside = ((starts - first) % 360 <= wide + other_wide) | ((first - starts) % 360 < ends - starts)
            row.append(tuple(found[k] for k in np.flatnonzero(inside)))
        rows.append(tuple(row))
    return tuple(rows)


@functools.cache
def stretches(ring: int, atom: str) -> tuple[np.ndarray, np.ndarray, tuple[cut.Crossing, ...]]:
    """The ring as stretches inside which a line crosses the same thing (cut.walked): their starts, ends and crossings."""
    found = cut.walked(ring, atom, cut.CANON)
    return np.array([lo for lo, _, _ in found]), np.array([hi for _, hi, _ in found]), tuple(crossing for _, _, crossing in found)


def turn_arcs(dial: knife.Marker | None) -> tuple[np.ndarray, np.ndarray]:
    """[68] from which turn and over how many degrees the disc's dial lies on each sign of the row; one arc of no width for a disc without a dial."""
    if dial is None:
        return np.zeros(1), np.zeros(1)

    row = [atom for atoms in cut.ring_atoms(ROW, cut.SIGN) for atom in atoms]
    return np.array([(atom.start - dial.angle) % 360 for atom in row]), np.array([(atom.end - atom.start) % 360 for atom in row])


def piece_of(crossing: cut.Crossing, kind: str, rule: cut.Rule) -> Letters | None:
    """The piece of `kind` out of what the line crosses, as the texts of its atoms."""
    if crossing.item is None:
        return None

    key = (crossing.ring, crossing.place, crossing.on, crossing.nearer, kind, rule)
    if key not in KNOWN_PIECES:
        KNOWN_PIECES[key] = cut_piece(crossing, kind, rule)
    return KNOWN_PIECES[key]


def row_count_table(blade: knife.Knife, kind: str, rule: cut.Rule, marker_dial: knife.Marker | None, ring_dial: knife.Marker | None, nearest: bool = False) -> Table:
    """
    [places of the marker's disc][places of the ring's disc] the piece of `firstrow` or `lastrow` (module, Row): the
    item the line picks, so many of its atoms as signs of the row lie under it up to the line, or from the line on.

    Raises:
        ValueError: A kind other than BY_ROW, or as table().
    """
    if kind not in BY_ROW:
        raise ValueError(f"a piece counted on the row is one of {', '.join(BY_ROW)}, not {kind!r}")

    checked(blade, cut.WHOLE, rule, marker_dial, ring_dial)
    rows = crossed(blade, marker_dial, ring_dial, rule.atom, nearest)
    row_in_ring = (place_angles()[None, :] - turns(ring_dial)[:, None]) % 360
    return [[row_counted(crossing, kind, row_in_ring[column]) for column, crossing in enumerate(row)] for row in rows]


def row_counted(crossing: cut.Crossing, kind: str, row: np.ndarray) -> Letters | None:
    """The piece of row_count_table for one crossing, the middles of the row's signs given in the ring's frame."""
    if crossing.item is None:
        return None

    start = crossing.atoms[0].start
    width = (crossing.atoms[-1].end - start) % 360
    at = (crossing.angle - start) % 360
    if at > width:
        at = 0.0 if 360 - at < at - width else width
    under = (row - start) % 360
    under = under[under <= width]
    n = int((under <= at + ROW_SLACK).sum() if kind == FIRST_ROW else (under >= at - ROW_SLACK).sum())
    return counted(tuple(atom.text for atom in crossing.atoms), f"{'first' if kind == FIRST_ROW else 'last'}{max(1, n)}")


def counted(signs: Letters, kind: str) -> Letters | None:
    """A cut by count of BY_COUNT (module, Counts), None where it leaves nothing."""
    name = kind.rstrip("0123456789")
    n = int(kind[len(name) :])
    size = len(signs)
    piece = {"first": signs[:n], "last": signs[max(0, size - n) :], "dropfirst": signs[n:], "droplast": signs[: max(0, size - n)]}[name]
    return piece or None


def cut_piece(crossing: cut.Crossing, kind: str, rule: cut.Rule) -> Letters | None:
    if kind in BY_COUNT:
        return counted(tuple(atom.text for atom in crossing.atoms), kind)
    if kind in (HEAD, TAIL):
        k = sign_under(crossing)
        texts = tuple(atom.text for atom in crossing.atoms)
        return texts[: k + 1] if kind == HEAD else texts[k:]
    if kind == cut.ON:
        first, last = crossing.on
        return tuple(atom.text for atom in crossing.atoms[first:last]) or None
    if kind == AROUND:
        first, last = crossing.on
        left = tuple(atom.text for atom in crossing.atoms[:first] + crossing.atoms[last:])
        return left if first < last and left else None

    for piece in cut.pieces(crossing, rule):
        if piece.kind == kind:
            first, last = piece.atoms
            return tuple(atom.text for atom in crossing.atoms[first:last])
    return None


def sign_under(crossing: cut.Crossing) -> int:
    """The index of the sign under the line in its item: the one it passes through, else the one whose middle is nearer."""
    first, last = crossing.on
    if first < last:
        return first
    sides = [k for k in (first - 1, first) if 0 <= k < len(crossing.atoms)]
    return min(sides, key=lambda k: abs((crossing.atoms[k].middle - crossing.angle + 180) % 360 - 180))
