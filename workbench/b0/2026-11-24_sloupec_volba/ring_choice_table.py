"""
Which rings of the wheel of f57v hold each sign of the column of f66r and each label of f49v as an item of their
own, and what the two (or three) signs of a block of f66r have in common on the wheel.

Tables   1  every sign: the rings that hold it as an item, how many times and where (place, middle angle); the signs
            only the row holds; the signs no ring holds.
         a  every block of f66r (the word on the margin with its signs): the rings of each sign and the rings that
            hold all of them.
         b  every block: are two of its signs neighbours on one ring (items next to each other), or on one ray over
            two rings in the drawn position (their arcs overlap)? The number of such blocks against the column with
            its signs dealt over its positions and against the wheel dealt matched. A count of the drawn position
            only: the row can turn against ring 1, so the hypothesis is not judged by it.
         c  every block: where its word, or the longest pieces of it, stands on the wheel, and which signs of the
            block stand under it (on the row or as an item of another ring within the arc of that item).
Null     b, c: the 34 signs of the column permuted over its positions (SHUFFLES draws); b also: rings 1, 3, 4 dealt
         matched (box.wheel.dealt_items, DEALS seeds; the row and the marks x, v, 169 to 172 stay).
Reading  195 is counted as 172 here (the other reading: no ring holds it); 169 is the row's 169v.
No planted text: these are counts on 15 blocks, read after looking at the scan; the test is ring_choice.py.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec_volba/ring_choice_table.py
"""

from __future__ import annotations

import random
import functools
import itertools
import statistics

import column_common as common
import ring_choice_common as choice
from box.sources import f66r
from box.sources import manuscript

SHUFFLES = 2000
DEALS = 200


def main() -> None:
    wheel = choice.drawn()
    layout = choice.f66r_layout()
    column = tuple(sign.text for sign in common.column_signs())
    labels = tuple(line[0].written for line in manuscript.page("f49v", kind="L").lines())
    words = tuple(block.word.word for block in f66r.blocks("paper"))
    if len(words) != len(layout.blocks):
        raise ValueError(f"{len(words)} words on the margin, {len(layout.blocks)} blocks")

    print(
        f"wheel: box.sources.wheel.glyphs, zero line {wheel.zero:.2f}; column: box.sources.f66r, labels of f49v: box.sources.manuscript (his readings)"
    )
    membership("f66r column", column, wheel)
    membership("f49v labels", labels, wheel)
    blocks_table(layout, column, words, wheel)
    neighbours(layout, column, words, wheel)
    under_the_word(layout, column, words, wheel)


def membership(title: str, signs: tuple[str, ...], wheel: choice.Wheel) -> None:
    print(
        f"\n######## 1. {title}: {len(signs)} signs, {len(set(signs))} different; rings that hold the sign as an item"
    )
    print(f"{'sign':<7}{'times':>6}  rings   where (ring:place@middle angle)")
    only_row, none = [], []
    for sign in dict.fromkeys(signs):
        read = choice.on_wheel(sign, s195=True)
        marks = wheel.marks(read)
        rings = wheel.rings_of(read)
        where = " ".join(f"r{mark.ring}:{mark.place}@{mark.middle:.0f}" for mark in marks)
        counts = " ".join(f"r{ring}x{sum(mark.ring == ring for mark in marks)}" for ring in rings)
        note = " (read as 172)" if sign == "@195;" else ""
        print(f"{sign:<7}{signs.count(sign):>6}  {counts or '-':<22} {where}{note}")
        if rings == (2,):
            only_row.append(sign)
        if not rings:
            none.append(sign)
    print(f"only the row holds: {' '.join(only_row) or '-'}")
    print(f"no ring holds: {' '.join(none) or '-'}")
    narrowed = {sign: wheel.rings_of(choice.on_wheel(sign, True)) for sign in dict.fromkeys(signs)}
    print(
        "membership names a ring or narrows: "
        + "; ".join(f"{sign} {rings}" for sign, rings in narrowed.items() if rings and rings != choice.RINGS)
    )
    print(f"on all four rings: {' '.join(sign for sign, rings in narrowed.items() if rings == choice.RINGS)}")


def blocks_table(layout: choice.Layout, column: tuple[str, ...], words: tuple, wheel: choice.Wheel) -> None:
    print("\n######## a. blocks of f66r: the rings of each sign and the rings that hold every sign of the block")
    for word, (positions, lines) in zip(words, layout.blocks, strict=True):
        signs = [column[k] for k in positions]
        rings = [wheel.rings_of(choice.on_wheel(sign, True)) for sign in signs]
        known = [set(found) for found in rings if found]
        common_rings = sorted(set.intersection(*known)) if known else []
        shown = ", ".join(f"{sign} {''.join(map(str, found)) or 'none'}" for sign, found in zip(signs, rings))
        loci = f"f66r.{49 + lines[0]}-.{49 + lines[-1]}"
        print(
            f"{word.written:<8}{loci:<14}{shown:<40} all: {''.join(map(str, common_rings)) or '-'}   without the row: {''.join(str(r) for r in common_rings if r != 2) or '-'}"
        )


def neighbours(layout: choice.Layout, column: tuple[str, ...], words: tuple, wheel: choice.Wheel) -> None:
    print("\n######## b. two signs of a block as neighbours on one ring, or on one ray over two rings (drawn position)")
    for word, (positions, _) in zip(words, layout.blocks, strict=True):
        found = pair_relations(wheel, [column[k] for k in positions])
        print(f"{word.written:<8}{' '.join(column[k] for k in positions):<14}{'; '.join(found) or '-'}")

    true = block_counts(wheel, layout, column)
    print(f"\nblocks with neighbours on the row / neighbours on ring 1, 3 or 4 / one ray over two rings / any: {true}")
    rng = random.Random(1124)
    shuffled = [block_counts(wheel, layout, tuple(rng.sample(column, len(column)))) for _ in range(SHUFFLES)]
    against("column permuted over its positions", true, shuffled)
    dealt = [block_counts(choice.dealt(seed), layout, column) for seed in range(DEALS)]
    against("wheel dealt matched (the row stands, so its column is the true count)", true, dealt)


def pair_relations(wheel: choice.Wheel, signs: list[str]) -> list[str]:
    out = []
    read = [choice.on_wheel(sign, True) for sign in signs]
    for first, second in itertools.combinations([sign for sign in read if sign], 2):
        for a, b in itertools.product(wheel.marks(first), wheel.marks(second)):
            if a.ring == b.ring and (a.place - b.place) % len(wheel.items(a.ring)) in (1, len(wheel.items(a.ring)) - 1):
                out.append(f"{first},{second} neighbours r{a.ring}:{a.place},{b.place}")
            elif a.ring != b.ring and overlap(a, b):
                out.append(f"{first},{second} one ray r{a.ring}:{a.place} r{b.ring}:{b.place} @{a.middle:.0f}")
    return out


def overlap(a: choice.Mark, b: choice.Mark) -> bool:
    return (b.start - a.start) % 360 <= (a.end - a.start) % 360 or (a.start - b.start) % 360 <= (b.end - b.start) % 360


def block_counts(wheel: choice.Wheel, layout: choice.Layout, column: tuple[str, ...]) -> tuple[int, int, int, int]:
    row = other = ray = any_kind = 0
    for positions, _ in layout.blocks:
        found = pair_relations(wheel, [column[k] for k in positions])
        on_row = any("neighbours r2" in text for text in found)
        on_other = any("neighbours" in text and "neighbours r2" not in text for text in found)
        on_ray = any("one ray" in text for text in found)
        row += on_row
        other += on_other
        ray += on_ray
        any_kind += bool(found)
    return row, other, ray, any_kind


def against(title: str, true: tuple[int, ...], null: list[tuple[int, ...]]) -> None:
    cells = []
    for k, value in enumerate(true):
        xs = [draw[k] for draw in null]
        p = (1 + sum(x >= value for x in xs)) / (1 + len(xs))
        cells.append(f"{value} vs mean {statistics.fmean(xs):.2f} (max {max(xs)}), p {p:.3f}")
    print(f"  {title}, {len(null)} draws: " + " / ".join(cells))


def under_the_word(layout: choice.Layout, column: tuple[str, ...], words: tuple, wheel: choice.Wheel) -> None:
    print(
        "\n######## c. the word of the block on the wheel (whole item, else its longest pieces) and the block's signs under it"
    )
    places = [[found[:3] for found in choice.word_places(word)] for word in words]
    for word, found, (positions, _) in zip(words, places, layout.blocks, strict=True):
        signs = [choice.on_wheel(column[k], True) for k in positions]
        print(f"{word.written:<8}signs {' '.join(column[k] for k in positions)}")
        for piece, ring, place in found:
            below = signs_under(wheel, ring, place)
            hit = [sign for sign in signs if sign in below]
            print(
                f"   {piece:<8} r{ring}:{place} {wheel.items(ring)[place][0]:<10} under it: {' '.join(sorted(below))}   block's signs: {' '.join(hit) or '-'}"
            )

    true = under_counts(wheel, layout, column, places)
    print(f"\nblocks with a sign of theirs under a place of the word / with every sign under one place: {true}")
    rng = random.Random(1125)
    shuffled = [under_counts(wheel, layout, tuple(rng.sample(column, len(column))), places) for _ in range(SHUFFLES)]
    against("column permuted over its positions", true, shuffled)


@functools.cache
def sign_texts() -> frozenset[str]:
    """What can stand in the column: the signs of the row, and sh."""
    return frozenset(common.row_texts()) | {"sh"}


@functools.cache
def signs_under(wheel: choice.Wheel, ring: int, place: int) -> frozenset[str]:
    """The single-sign items of the other rings (the row among them) whose middle lies within the arc of an item."""
    _, start, end = wheel.items(ring)[place]
    out = set()
    for other in choice.RINGS:
        if other == ring:
            continue
        for text, a, b in wheel.items(other):
            middle = (a + ((b - a) % 360) / 2) % 360
            if (middle - start) % 360 <= (end - start) % 360 and (other == 2 or text in sign_texts()):
                out.add(text)
    return frozenset(out)


def under_counts(wheel: choice.Wheel, layout: choice.Layout, column: tuple[str, ...], places: list) -> tuple[int, int]:
    some = every = 0
    for found, (positions, _) in zip(places, layout.blocks, strict=True):
        signs = [choice.on_wheel(column[k], True) for k in positions]
        signs = [sign for sign in signs if sign]
        hits = [sum(sign in signs_under(wheel, ring, place) for sign in signs) for _, ring, place in found]
        some += any(hits)
        every += any(hit == len(signs) for hit in hits) if signs else 0
    return some, every


if __name__ == "__main__":
    main()
