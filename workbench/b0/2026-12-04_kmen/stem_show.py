"""
The flow "carrier stem and adjustment" shown on words, whatever the gate of stem_walk.py says: the longest walks of
the book, the three lines the hypothesis was read from, the longest run of a line against a shuffled ring and the
adjustments f66r writes of every item of ring 3. A description: nothing here is registered and nothing is a verdict.

Walk      stem_common.py: consecutive words of a line with an item of the ring each and every step 0 or one item in
          the direction read; its size is the number of moving steps, then of words. One walk per line, the best.
Shown     1  the ten largest walks of the book at N2, N3 and N4 over rings 1, 3, 4 and the centre and both
             directions (exact match, every item a place), each with the adjustment of every word (prefix / runs of
             `e` / ending) and with how many lines of the book have a walk at least as large on the ring in a
             random order (null b, 200 wheels)
          2  per unit of the gate the longest run of steps of 0 or one (in words) against null b
          3  f66r.50, f86v5.7, f108v.20 word by word at every level: the stem, the items of ring 3, the walk and
             where it breaks; the best walk on the other rings
          4  f66r (paper, every line): per item of ring 3 the words with its stem and their adjustments
          5  per unit of the gate, ring 3: which neighbouring items the steps of one stand on, in which order the
             text writes them and with which words
Text      the whole manuscript, the text of paragraphs, as box.sources gives it; f66r from the paper transcript.
Merged    what the level says (stem_common.py, Stem); every reading of a word counts.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_show.py > results/2026-12-04_carrier_stem_walk/show_run.txt
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass

import numpy as np

import stem_common as stems
import order_common as order
from box import sources

SEED = 1204
EYE_PICKED = ("f66r.50", "f86v5.7", "f108v.20")
EYE_PAGES = ("f86v5", "f108v")
SHOWN_LEVELS = ("N2", "N3", "N4")
TABLE_LEVELS = ("N2", "N4")
TOP = 10


@dataclass(frozen=True)
class Found:
    """The best walk of one line on one ring read one way."""

    chain: stems.Chain
    variant: stems.Variant
    direction: str
    line: stems.Line


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=200, help="wheels of null b")
    args = parser.parse_args()

    whole = sources.pages()
    whole_b = sources.pages(language="B")
    page = stems.paper_f66r()
    print(sources.banner(whole, list(sources.wheel.glyphs(3))))
    print(f"a description, no registration; null b {args.draws} wheels per ring, seed {SEED}")
    shuffled = {ring: stems.null_places(ring, "b", args.draws, SEED) for ring in stems.RINGS}

    book = stems.pages_text("book", whole)
    for level in SHOWN_LEVELS:
        show_largest(book, level, shuffled)

    b_text = stems.pages_text("B", whole_b).without(EYE_PICKED)
    units = (
        page.without(EYE_PICKED),
        b_text.only("B other lines", first=False),
        b_text.only("B first lines", first=True),
    )
    for unit in units:
        show_longest_runs(unit, shuffled)
    for unit in units:
        for level in TABLE_LEVELS:
            show_neighbours(unit, stems.Variant(3, level))

    eye = {line.locus: line for line in page.lines}
    for name in EYE_PAGES:
        eye.update({line.locus: line for line in stems.pages_text(name, sources.page(name)).lines})
    for locus in EYE_PICKED:
        show_line(eye[locus])

    for level in TABLE_LEVELS:
        show_adjustments(page, stems.Variant(3, level))


def walks_of(text: stems.Text, variant: stems.Variant, direction: str) -> list[Found]:
    size = len(stems.kept_items(variant.ring, variant.view))
    places = stems.drawn_places(variant.ring)[0]
    out = []
    for line, sets in zip(text.lines, stems.sets_of(text, variant)):
        chain = stems.best_chain(sets, places, size, direction)
        if chain is not None and chain.moves:
            out.append(Found(chain, variant, direction, line))
    return out


def show_largest(book: stems.Text, level: str, shuffled: dict[int, np.ndarray]) -> None:
    found = []
    for ring in stems.RINGS:
        for direction in stems.DIRECTIONS:
            found.extend(walks_of(book, stems.Variant(ring, level), direction))
    found.sort(key=lambda walk: (-walk.chain.moves, -walk.chain.words))
    sizes = collections.Counter(walk.chain.moves for walk in found)
    print(
        f"\nLARGEST WALKS of the book at {level} (exact match, every item a place): lines with a walk per moving steps,"
        f" over 4 rings x 2 directions: {dict(sorted(sizes.items()))}"
    )
    counted: dict[tuple[int, str], tuple[collections.Counter, list[collections.Counter]]] = {}
    for walk in found[:TOP]:
        key = (walk.variant.ring, walk.direction)
        if key not in counted:
            counted[key] = null_sizes(book, walk.variant, walk.direction, shuffled[walk.variant.ring])
        drawn, nulls = counted[key]
        at_least = [at_least_as_large(sizes_, walk.chain) for sizes_ in nulls]
        eye = " (one of the three lines the hypothesis was read from)" if walk.line.locus in EYE_PICKED else ""
        print(
            f"  {walk.line.locus}{eye}: {walk.variant} {walk.direction}, {walk.chain.moves} moving steps over {walk.chain.words} words;"
            f" lines of the book with a walk at least as large: drawn {at_least_as_large(drawn, walk.chain)},"
            f" null b mean {np.mean(at_least):.2f}, wheels with at least one {np.mean([count > 0 for count in at_least]):.2f}"
        )
        print_chain(walk)


def null_sizes(
    book: stems.Text, variant: stems.Variant, direction: str, places: np.ndarray
) -> tuple[collections.Counter, list[collections.Counter]]:
    segments = stems.segments_of(stems.sets_of(book, variant))
    size = len(stems.kept_items(variant.ring, variant.view))
    drawn = stems.chain_sizes(segments, stems.drawn_places(variant.ring)[0], size, direction)
    return drawn, [stems.chain_sizes(segments, wheel, size, direction) for wheel in places]


def at_least_as_large(sizes: collections.Counter, chain: stems.Chain) -> int:
    return sum(count for size, count in sizes.items() if size >= (chain.moves, chain.words))


def print_chain(walk: Found) -> None:
    items = order.items_of(walk.variant.ring)
    before = None
    for at, item in enumerate(walk.chain.items, walk.chain.start):
        reading = matching_reading(walk.line.words[at], walk.variant, item)
        step = "start" if before is None else signed_step(before, item, len(items), walk.direction)
        print(
            f"      {walk.line.written[at]:14s} {stems.adjustment(reading)!s:16s} stem {' '.join(stems.stem(reading, walk.variant.level)):14s}"
            f" -> {item}:{''.join(items[item]):10s} {step}"
        )
        before = item
    rest = [
        written
        for at, written in enumerate(walk.line.written)
        if not walk.chain.start <= at < walk.chain.start + walk.chain.words
    ]
    print(f"      the line: {' '.join(walk.line.written)}  (outside the walk: {len(rest)} words)")


def signed_step(before: int, item: int, size: int, direction: str) -> str:
    if direction == "forward":
        return f"{(item - before) % size:+d}"
    return f"{-((before - item) % size):+d}"


def matching_reading(word: stems.Word, variant: stems.Variant, item: int) -> stems.Units:
    """The first reading of the word whose stem is the stem of the item; the first reading when none is."""
    wanted = stems.ring_stems(variant.ring, variant.level)[item]
    return next((reading for reading in word if stems.stem(reading, variant.level) == wanted), word[0])


def show_longest_runs(text: stems.Text, shuffled: dict[int, np.ndarray]) -> None:
    print(
        f"\nLONGEST RUN of steps of 0 or one in a line, {text.name} ({len(text.lines)} lines): words in the run, drawn;"
        " null b mean and the share of wheels with a run at least as long"
    )
    for ring in stems.RINGS:
        size = len(order.items_of(ring))
        for level in stems.LEVELS:
            segments = stems.segments_of(stems.sets_of(text, stems.Variant(ring, level)))
            cells = []
            for direction in stems.DIRECTIONS:
                drawn = longest(stems.chain_sizes(segments, stems.drawn_places(ring)[0], size, direction, longest=True))
                nulls = [
                    longest(stems.chain_sizes(segments, wheel, size, direction, longest=True))
                    for wheel in shuffled[ring]
                ]
                cells.append(
                    f"{direction} {drawn} (b {np.mean(nulls):.2f}, {np.mean([null >= drawn for null in nulls]):.2f})"
                )
            print(f"  ring {ring or 'centre':>6} {level}: {'  '.join(cells)}")


def show_neighbours(text: stems.Text, variant: stems.Variant) -> None:
    """The pairs of consecutive words that step one item on the ring, per pair of neighbouring items and order."""
    items = order.items_of(variant.ring)
    places = stems.drawn_places(variant.ring)
    steps: dict[tuple[int, int], collections.Counter] = collections.defaultdict(collections.Counter)
    pairs = 0
    for line, sets in zip(text.lines, stems.sets_of(text, variant)):
        for at in range(len(sets) - 1):
            first, second = sets[at], sets[at + 1]
            if not (first and second):
                continue

            pairs += 1
            bits = int(stems.pair_bits(first, second, places, len(items))[0])
            if bits & stems.STAND or not bits & (stems.FORWARD | stems.BACKWARD):
                continue
            sign = 1 if bits & stems.FORWARD else -1
            a, b = next((a, b) for a in first for b in second if (b - a) % len(items) == sign % len(items))
            steps[a, b][f"{line.written[at]} {line.written[at + 1]}"] += 1

    moved = sum(sum(found.values()) for found in steps.values())
    print(
        f"\nNEIGHBOURS {text.name}, {variant}: {pairs} pairs of consecutive words with an item, {moved} step one item; per pair of items in the order written"
    )
    for (a, b), found in sorted(steps.items(), key=lambda step: -sum(step[1].values())):
        way = "forward" if (b - a) % len(items) == 1 else "backward"
        other = sum(steps.get((b, a), {}).values())
        shown = ", ".join(f"{words} x{count}" for words, count in found.most_common(6))
        print(
            f"  {a}:{''.join(items[a])} -> {b}:{''.join(items[b])} ({way}): {sum(found.values())} (the other order {other}); {shown}"
        )


def longest(sizes: collections.Counter) -> int:
    return max((words for _, words in sizes), default=0)


def show_line(line: stems.Line) -> None:
    print(f"\nLINE {line.locus}: {' '.join(line.written)}")
    for level in stems.LEVELS:
        variant = stems.Variant(3, level)
        items = order.items_of(3)
        sets = tuple(stems.item_set(word, variant) for word in line.words)
        chain = stems.best_chain(sets, stems.drawn_places(3)[0], len(items), "forward")
        print(f"  ring 3 {level}: word, adjustment, stem -> items of ring 3 (place:item) -> step from the word before")
        before: tuple[int, ...] = ()
        for written, word, found in zip(line.written, line.words, sets):
            reading = matching_reading(word, variant, found[0]) if found else word[0]
            named = " ".join(f"{item}:{''.join(items[item])}" for item in found) or "no item"
            step = ""
            if found and before:
                bits = int(stems.pair_bits(before, found, stems.drawn_places(3), len(items))[0])
                step = (
                    "stands"
                    if bits & stems.STAND
                    else "+1" if bits & stems.FORWARD else "-1" if bits & stems.BACKWARD else "far"
                )
            elif found:
                step = "start"
            print(
                f"    {written:14s} {stems.adjustment(reading)!s:16s} {' '.join(stems.stem(reading, level)):16s} -> {named:24s} {step}"
            )
            before = found
        print(f"    the walk forward: {describe(chain, line)}")
    for ring in (1, 4, 0):
        cells = []
        for level in stems.LEVELS:
            variant = stems.Variant(ring, level)
            sets = tuple(stems.item_set(word, variant) for word in line.words)
            matched = [
                f"{written}={'/'.join(''.join(order.items_of(ring)[item]) for item in found)}"
                for written, found in zip(line.written, sets)
                if found
            ]
            best = max(
                (
                    stems.best_chain(sets, stems.drawn_places(ring)[0], len(order.items_of(ring)), direction)
                    for direction in stems.DIRECTIONS
                ),
                key=lambda chain: (chain.moves, chain.words) if chain else (-1, 0),
            )
            cells.append(f"{level}: {', '.join(matched) or 'no word with an item'}; best walk {describe(best, line)}")
        print(f"  ring {ring or 'centre'}: " + " | ".join(cells))


def describe(chain: stems.Chain | None, line: stems.Line) -> str:
    if chain is None:
        return "none (no two consecutive words with an item)"
    last = chain.start + chain.words
    after = line.written[last] if last < len(line.written) else "the end of the line"
    return f"{' '.join(line.written[chain.start:last])} ({chain.moves} moving steps over {chain.words} words), breaks at {after}"


def show_adjustments(page: stems.Text, variant: stems.Variant) -> None:
    items = order.items_of(variant.ring)
    table: dict[int, collections.Counter] = collections.defaultdict(collections.Counter)
    for line in page.lines:
        for written, word in zip(line.written, line.words):
            for item in stems.item_set(word, variant):
                table[item][str(stems.adjustment(matching_reading(word, variant, item))), written] += 1

    words = sum(sum(found.values()) for found in table.values())
    print(
        f"\nADJUSTMENTS on f66r (paper, every line), {variant}: item of ring 3 x adjustment (prefix/runs of e/ending);"
        f" {words} word-item matches, a word with the stem of two items counts under both"
    )
    for item in sorted(table):
        adjustments = collections.Counter()
        for (adjusted, _), count in table[item].items():
            adjustments[adjusted] += count
        print(
            f"  {item}:{''.join(items[item])} (stem {' '.join(stems.ring_stems(variant.ring, variant.level)[item])}): {sum(adjustments.values())} words, {len(adjustments)} adjustments"
        )
        for adjusted, count in adjustments.most_common():
            written = sorted({word for (found, word) in table[item] if found == adjusted})
            print(f"      {adjusted:16s} {count:3d}  {' '.join(written)}")


if __name__ == "__main__":
    main()
