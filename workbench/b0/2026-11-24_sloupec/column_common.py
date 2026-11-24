"""
The column of signs of f66r and the 32 lines of text beside it, with the two assignments of sign to line that the
repo holds (an axis, never one of them silently), the envelope of every word, and what lies on the ray of a beak
of the wheel of f57v at a given turn of its discs.

Assignments  "order": the signs in the order of RemoteFox's paper reading (box.sources.f66r.paper_rows: a row with a
             sign and text pairs them; a row with a sign and no text is an o without text, signs 18 and 26 of the
             column), the assignment of colops and docs/pozorovani/kolo_pouziti_2026-11-04.md. "height": every sign
             to the line nearest to it on the scan (data/f66r_sloupce.tsv through box.sources.f66r.column, the
             assignment of column_beak): lines 28 and 30 get no sign, lines 18, 24, 26 and 29 get two.
Paragraphs   box.sources.manuscript.page("f66r").paragraphs: lines 1-7, 8-13, 14-17, 18-20, 21-32.
Blocks       the words of the column of words over two or three lines: by paper (order) and by the line of the
             nearest sign of each word's first sign (height).
Rays         a turning disc with the bare v of its beak ring (box.wheel.thread.beak_tip) set on a place of the row
             (box.wheel.thread.turn_of); on its ray every ring shows the item its glyph lies in, or both items around
             a gap (box.wheel.thread.point_at in the ring's own frame).
"""

from __future__ import annotations

import functools
from dataclasses import dataclass

from box.sources import f66r
from box.wheel import thread
from box.wheel import envelope
from box.sources import manuscript
from box.sources import wheel as wheel_data

LINES = 32
SPECIAL = ("x", "@169;", "@172;", "@195;")
NO_TEXT_O = (18, 26)
LAYOUTS = {
    "12|3|4": ((3,), (4,)),
    "1|2|34": ((1,), (3, 4)),
    "1|2|3|4": ((1,), (3,), (4,)),
}
OUTPUT_RINGS = (1, 3, 4)


@dataclass(frozen=True, slots=True)
class ColumnSign:
    """A sign of the column: its order (1..34), his text, the line of the order assignment (None: no text), the line of the height assignment."""

    order: int
    text: str
    order_line: int | None
    height_line: int


@functools.cache
def column_signs() -> tuple[ColumnSign, ...]:
    """
    The 34 signs with both assignments, checked against each other's sources.

    Raises:
        ValueError: When the paper rows and the table of the leaf disagree on the signs.
    """
    signs = [sign for sign in f66r.column() if sign.kind == "sign"]
    rows = [row for row in f66r.paper_rows() if row.sign]
    if len(rows) != len(signs):
        raise ValueError(f"paper has {len(rows)} signs, the table {len(signs)}")

    out, line = [], 0
    for sign, row in zip(signs, rows, strict=True):
        order_line = None
        if row.text:
            line += 1
            order_line = line
        out.append(ColumnSign(sign.order, sign.word.written, order_line, sign.line))
    if line != LINES:
        raise ValueError(f"paper pairs {line} lines, not {LINES}")
    return tuple(out)


@functools.cache
def paragraph_of() -> tuple[int, ...]:
    """The paragraph (0..4) of every line 1..32 (index 0 is line 1)."""
    page = manuscript.page("f66r")[0]
    out = []
    for number, paragraph in enumerate(page.paragraphs):
        out += [number] * len(paragraph)
    if len(out) != LINES:
        raise ValueError(f"f66r has {len(out)} lines in paragraphs, not {LINES}")
    return tuple(out)


@functools.cache
def lines() -> tuple[tuple, ...]:
    """The 32 lines of his reading as Words."""
    return tuple(tuple(line) for line in f66r.lines("remotefox"))


@functools.cache
def envelopes() -> tuple[tuple[envelope.Envelope, ...], ...]:
    """The envelope of every word of every line (mode wheel, rings 1 to 4)."""
    return tuple(tuple(envelope.decompose(word) for word in line) for line in lines())


def block_starts(assignment: str) -> frozenset[int]:
    """
    The lines that open a block of the column of words. order: the line beside the word on paper; height: the line
    of the first sign of the block by heights (box.sources.f66r.blocks by height).
    """
    if assignment == "order":
        starts, line = set(), 0
        for row in f66r.paper_rows():
            if row.text:
                line += 1
                if row.word:
                    starts.add(line)
        return frozenset(starts)

    by_order = {sign.order: sign for sign in column_signs()}
    return frozenset(by_order[block.signs[0].order].height_line for block in f66r.blocks("height") if block.signs)


def signs_of_line(assignment: str) -> dict[int, tuple[ColumnSign, ...]]:
    """Line 1..32 to the signs the assignment gives it (order: one each; height: zero to two)."""
    out: dict[int, list[ColumnSign]] = {line: [] for line in range(1, LINES + 1)}
    for sign in column_signs():
        line = sign.order_line if assignment == "order" else sign.height_line
        if line is not None:
            out[line].append(sign)
    return {line: tuple(found) for line, found in out.items()}


def events(assignment: str) -> tuple[tuple[str, int], ...]:
    """
    The column as a stream: ("sign", position 0..33) and ("line", 1..32), in the order the scribe meets them. Every
    sign is applied before the line it stands by; an o without text (order) before the next line.
    """
    out: list[tuple[str, int]] = []
    signs = column_signs()
    if assignment == "order":
        for position, sign in enumerate(signs):
            out.append(("sign", position))
            if sign.order_line is not None:
                out.append(("line", sign.order_line))
        return tuple(out)

    at = 0
    for line in range(1, LINES + 1):
        while at < len(signs) and signs[at].height_line <= line:
            out.append(("sign", at))
            at += 1
        out.append(("line", line))
    return tuple(out)


@functools.cache
def row_texts() -> tuple[str, ...]:
    return tuple(item.text for item in wheel_data.row())


@functools.cache
def copies(sign: str) -> tuple[int, ...]:
    """The places of the row (0..67) that carry a sign of the column (@169; is the row's @169;v); () off the row."""
    return tuple(place for place, text in enumerate(row_texts()) if text in (sign, sign + "v"))


def beak_ring(rings: tuple[int, ...]) -> int:
    """The ring whose bare v is the beak of a turning disc: the one nearest the row (box.wheel.thread.beak_ring)."""
    found = thread.beak_ring(rings)
    if found is None:
        raise ValueError(f"disc {rings} has no beak")
    return found


@functools.cache
def turn(place: int, rings: tuple[int, ...]) -> float:
    return thread.turn_of(place, beak_ring(rings))


@functools.cache
def items_at(ring: int, frame_angle: float) -> tuple[tuple[int, int], ...]:
    """The item(s) of a ring at an angle of its own drawn frame: the one a glyph there belongs to, else both around the gap."""
    pointed = thread.point_at(ring, frame_angle % 360)
    if pointed.within is not None:
        return ((ring, pointed.within[0]),)
    return tuple(dict.fromkeys(((ring, pointed.place), (ring, pointed.neighbour[0]))))


@functools.cache
def ray_items(
    layout: str, places: tuple[int | None, ...], rings: tuple[int, ...] = OUTPUT_RINGS, window: str = "ray"
) -> frozenset[tuple[int, int]]:
    """
    What lies by the beaks of every turning disc of a layout, its beak on a place of the row (None = the drawn
    position, turn 0): on every ring of `rings` the item(s) at the ray of the beak in that ring's frame, and with a
    window (WINDOWS) also at the middles of the places of the row around the place the beak points at (+-1, +-2, +-4
    places, or the whole quarter of that place).
    """
    discs = LAYOUTS[layout]
    deltas = {ring: 0.0 for ring in (1, 2, 3, 4)}
    for disc, place in zip(discs, places, strict=True):
        for ring in disc:
            deltas[ring] = 0.0 if place is None else turn(place, disc)

    found: set[tuple[int, int]] = set()
    for disc in discs:
        tip = thread.beak_tip(beak_ring(disc)) + deltas[disc[0]]
        for angle in (tip, *window_angles(tip, window)):
            for ring in rings:
                found.update(items_at(ring, round((angle - deltas[ring]) % 360, 3)))
    return frozenset(found)


WINDOWS = ("ray", "1", "2", "4", "quarter")


def window_angles(tip: float, window: str) -> tuple[float, ...]:
    """The middles of the places of the row in a window around the place a beak at `tip` points at (the row stands)."""
    if window == "ray":
        return ()
    centre = thread.point_at(wheel_data.ROW_RING, tip % 360).place
    if window == "quarter":
        chosen = range(17 * (centre // 17), 17 * (centre // 17) + 17)
    else:
        chosen = range(centre - int(window), centre + int(window) + 1)
    return tuple(row_middle(place % wheel_data.ROW_ITEMS) for place in chosen)


@functools.cache
def row_middle(place: int) -> float:
    item = wheel_data.row()[place]
    return (item.start + ((item.end - item.start) % 360) / 2) % 360


@functools.cache
def item_pieces() -> dict[tuple[int, int], frozenset[tuple[str, ...]]]:
    """Every item (ring, place) of rings 1 to 4 to the pieces of the envelope index that stand in it."""
    out: dict[tuple[int, int], set[tuple[str, ...]]] = {}
    for piece, locations in envelope.index().items():
        for location in locations:
            out.setdefault((location.ring, location.place), set()).add(piece)
    return {key: frozenset(found) for key, found in out.items()}


def show_items(keys: frozenset[tuple[int, int]]) -> str:
    return " ".join(f"r{ring}:{wheel_data.items(ring)[place].text}" for ring, place in sorted(keys))
