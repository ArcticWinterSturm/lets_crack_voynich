"""
A showing, no statistic: every way to put each of the fifteen words on the margin of f66r together from at most three
pieces of items of the wheel of f57v, and how the rings would have to stand for the pieces to lie on one ray.

Pieces    box.wheel.thread.spots with the cuts whole, left, right (the start of an item, its end, or the whole
          item; an item of one sign only whole), rings 1, 3, 4 and the row. The ray of a piece is the middle of the
          interval of the thread that cuts it out (drawn frame of its ring).
Way       a split of the word into one to three pieces in order, no two from one ring (two pieces of one ring never
          lie on one ray). The outermost ring of the way is the reference; every other ring's turn is what brings
          its piece onto the reference's ray ("as drawn" when the intervals meet without a turn, "one place" when
          the turn is at most one place of the row, 5.3 degrees).
Row sign  the sign of the row on the ray: the row's own piece when the way has one, else the sign of the row under
          the reference's ray with the row as drawn; marked * when it is one of the signs of the block.
Blocks    RemoteFox's paper reading (box.sources.f66r.blocks by paper); where the table of heights
          (data/f66r_sloupce.tsv) gives a block other signs, it is printed.
Seen      the three things the wheel agent saw by eye, checked from the data: the thread through d of the row cuts
          ring 1 as sal|y; f, s, y are neighbours on ring 4; the series of the words.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba:../workbench/b0/2026-11-25_okraj ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_okraj/margin_table.py
"""

from __future__ import annotations

import itertools
from collections import Counter
from dataclasses import dataclass

import margin_common as margin
import ring_choice_common as choice
from box.sources import f66r
from box.wheel import thread
from box.wheel import envelope
from box.wheel.arcs import meet

TABLE_RINGS = (1, 2, 3, 4)
MOST_SHOWN = 40


@dataclass(frozen=True, slots=True)
class Way:
    spots: tuple[thread.Spot, ...]
    turns: tuple[float, ...]
    row_sign: str
    in_block: bool

    @property
    def worst(self) -> float:
        return max((abs(turn) for turn in self.turns), default=0.0)

    def kind(self) -> str:
        if self.worst == 0:
            return "as drawn"
        return "one place" if self.worst <= thread.CLICK else "turned"


def main() -> None:
    wheel = margin.drawn()
    blocks = margin.blocks()
    print("blocks of the paper reading against the table of heights (signs):")
    for block, other in zip(blocks, f66r.blocks("height"), strict=True):
        theirs = tuple(sign.word.written for sign in other.signs)
        note = "" if theirs == block.signs else f"   heights: {' '.join(theirs) or '-'}"
        print(f"  {block.word:<7} {' '.join(block.signs):<12} {block.lines[0]}-{block.lines[-1]}{note}")

    print(
        "\nways per word: all / as drawn / within one place / with a sign of the block on the ray / the same and within one place; pieces 1, 2, 3"
    )
    found = {block.word: ways(wheel, block) for block in blocks}
    for block in blocks:
        mine = found[block.word]
        sizes = Counter(len(way.spots) for way in mine)
        near = [way for way in mine if way.worst <= thread.CLICK]
        print(
            f"  {block.word:<7} [{' '.join(block.signs)}]: {len(mine)} / {sum(way.worst == 0 for way in mine)} / {len(near)} / {sum(way.in_block for way in mine)} / {sum(way.in_block for way in near)}; pieces {sizes[1]}, {sizes[2]}, {sizes[3]}"
        )

    for block in blocks:
        mine = sorted(found[block.word], key=lambda way: (len(way.spots), not way.in_block, way.worst))
        print(
            f"\n{block.word} [{' '.join(block.signs)}]: {len(mine)} ways; shown the first {min(len(mine), MOST_SHOWN)} (fewest pieces, a sign of the block on the ray, least turn)"
        )
        for way in mine[:MOST_SHOWN]:
            print("  " + described(way))

    seen(wheel, blocks)


def ways(wheel: margin.MarginWheel, block: margin.Block) -> list[Way]:
    letters = block.letters
    signs = {choice.on_wheel(sign, True) for sign in block.signs}
    out = []
    for size in (1, 2, 3):
        for bounds in itertools.combinations(range(1, len(letters)), size - 1):
            edges = (0, *bounds, len(letters))
            options = [pieces(letters[start:end]) for start, end in zip(edges, edges[1:])]
            for chosen in itertools.product(*options):
                if len({spot.ring for spot in chosen}) < len(chosen):
                    continue
                out.append(way_of(wheel, chosen, signs))
    return out


def pieces(letters: tuple[str, ...]) -> list[thread.Spot]:
    """The spots of a piece on rings 1 to 4, one per (item, glyphs): the widest interval of the thread."""
    best: dict[tuple, thread.Spot] = {}
    for spot in thread.spots(letters, thread.PROTOTYPE_CUTS):
        if spot.ring not in TABLE_RINGS:
            continue
        held = best.get(spot.key)
        if held is None or width(spot) > width(held):
            best[spot.key] = spot
    return list(best.values())


def width(spot: thread.Spot) -> float:
    return (spot.arc[1] - spot.arc[0]) % 360


def middle(spot: thread.Spot) -> float:
    return (spot.arc[0] + width(spot) / 2) % 360


def way_of(wheel: margin.MarginWheel, chosen: tuple[thread.Spot, ...], signs: set) -> Way:
    reference = min(chosen, key=lambda spot: spot.ring)
    turns = tuple(
        0.0 if meet(reference.arc, spot.arc) is not None else round(thread.signed(middle(reference) - middle(spot)), 1)
        for spot in chosen
    )
    row = next((spot for spot in chosen if spot.ring == 2), None)
    if row is not None:
        row_sign = row.item
    else:
        place, _ = wheel.under[1][int(round(middle(reference) / margin.GRID)) % len(wheel.under[1])]
        row_sign = wheel.items[2][place].text
    return Way(chosen, turns, row_sign, row_sign in signs)


def described(way: Way) -> str:
    parts = []
    for spot, turn in zip(way.spots, way.turns):
        where = f"r{spot.ring}:{spot.place} {spot.item} {spot.cut} at {middle(spot):.1f}"
        parts.append(f"{envelope.render(spot.letters)} ({where}{'' if turn == 0 else f', turn {turn:+.1f}'})")
    return f"{' + '.join(parts)}; {way.kind()}; row sign {way.row_sign}{'*' if way.in_block else ''}"


def seen(wheel: margin.MarginWheel, blocks: tuple[margin.Block, ...]) -> None:
    print("\nseen by eye, checked from the data")
    print("1. the thread through every copy of d on the row, the row as drawn: what it cuts")
    for mark in wheel.value.marks("d"):
        if mark.ring != 2:
            continue
        key = margin.key_of(wheel, (0.0,) * 4, mark.middle)
        cuts = "; ".join(f"r{ring} {cut_shown(wheel, ring, *key[ring - 1])}" for ring in (1, 3, 4))
        print(f"   d place {mark.place} at {mark.middle:.1f}: {cuts}")
    print("   blocks with the sign d: " + ", ".join(block.word for block in blocks if "d" in block.signs))

    print("2. ring 4, items 8 to 12 and the turn of ring 4 that puts each under the thread through d of quarter 1")
    d_first = next(mark.middle for mark in wheel.value.marks("d") if mark.ring == 2)
    for place in range(8, 13):
        item = wheel.items[4][place]
        centre = (item.start + ((item.end - item.start) % 360) / 2) % 360
        print(f"   r4:{place} {item.text} at {centre:.1f}: turn {thread.signed(d_first - centre):+.1f}")
    for word in ("sals", "saly", "salf"):
        block = next(block for block in blocks if block.word == word)
        print(
            f"   {word}: last letter {block.letters[-1]}, signs {' '.join(block.signs)}, last letter among the signs: {block.letters[-1] in block.signs}"
        )

    print("3. the series: pieces the words share and where the wheel has them (rings 1 to 4; whole, left, right)")
    for piece in (
        ("s", "a", "l"),
        ("a", "r", "y"),
        ("a", "r"),
        ("q", "o"),
        ("y", "k"),
        ("r", "a", "r"),
        ("a", "l", "y"),
    ):
        where = ", ".join(f"r{spot.ring}:{spot.place} {spot.item} {spot.cut}" for spot in pieces(piece)) or "nowhere"
        words = " ".join(block.word for block in blocks if contains(block.letters, piece))
        print(f"   {envelope.render(piece)} (in {words}): {where}")


def contains(letters: tuple[str, ...], piece: tuple[str, ...]) -> bool:
    return any(letters[start : start + len(piece)] == piece for start in range(len(letters) - len(piece) + 1))


def cut_shown(wheel: margin.MarginWheel, ring: int, place: int, glyph: int) -> str:
    left, _, _, right, _, sign = wheel.parts(ring, place, glyph)
    return f"{place}:{''.join(left)}[{''.join(sign)}]{''.join(right)}"


if __name__ == "__main__":
    main()
