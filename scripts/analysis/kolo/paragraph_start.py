"""
The first line of a paragraph against the wheel: whole words of the wheel first and crumbling after, or not?

RemoteFox 14 Nov 2026: "mozna zobacky ze zacatku ukazuji na cely slova? a teprve po par krocich vznikne nejaka
fragmentace?" In the drawn standing the beak of ring 4 points at the start of ring 3, of ring 1 and of the row, so a
piece cut there is a whole item. Beside it the agent's reading of the same night, that the first lines of the
paragraphs of f66r go along a stretch of a ring (f66r.50 after `daiin otey ofchey`): seen in three lines, measured
here over all.

Measure   per word of his pages (box.wheel.envelope, output rings 1, 3, 4; the row is input only):
            pieces  the fewest pieces of the wheel the word is spelt from, per glyph; the words of one piece; the
                    words that are one whole item;
            items   the word holds a whole item of 3+ glyphs in order and has at most MORE signs more (`f` read as
                    `p`);
            single  the word holds a run of 3+ signs that stands at one place of the wheel only.
          Shown by the line of the paragraph and by the place of the word from its start.
Null      as many lines of every page as it has paragraphs, drawn as its first lines: the first lines less the
          other lines, against the draws. The words of a line stay together.
Benches   `benches`: every bench gallows with what stands before and after it in its word and in its line, and how
          many stand on a first line, by gallows (RemoteFox 14 Nov 2026: "porad ignoujes cth a dalsi lavice; ty ti
          neco rikaj"). A list, no null.
Control   nothing planted: counts over the text against draws of its own lines.
Text      his readings (box.sources).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/paragraph_start.py run --show > results/<dir>/paragraph_start_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/paragraph_start.py benches > results/<dir>/paragraph_start_benches_run.txt
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import functools
import statistics
import collections
from dataclasses import dataclass

from box import sources
from box.wheel import envelope
from box.control import streams
from analysis.kolo.line_ways import SEED

PAGES = "f66r,f58r,f49v,f85r1"
RINGS = (1, 3, 4)
LEAST = 3
MORE = 2
DRAWS = 2000
SAME = {"f": "p"}
BENCH = re.compile(r"c([ktpf])h")
LINES = ((0, 0), (1, 1), (2, 2), (3, 5), (6, 1_000))
STEPS = ((1, 3), (4, 6), (7, 9), (10, 18), (19, 36), (37, 10_000))
Letters = tuple[str, ...]


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    print(sources.banner(*[sources.page(name) for name in pages]))
    if args.command == "benches":
        print(describe_benches(pages))
        return

    seen = [one for name in pages for one in seen_on(name)]
    print(f"{len(seen)} words, {sum(one.step == 1 for one in seen)} paragraphs; output rings {RINGS}; {len(whole_items())} whole items of {LEAST}+ glyphs")
    print("\nby the line of the paragraph (0 = its first line)")
    print(describe(seen, LINES, lambda one: one.line))
    print("\nby the place of the word from the start of its paragraph")
    print(describe(seen, STEPS, lambda one: one.step))
    print("\nwithout the words with f or p, by the line of the paragraph")
    print(describe([one for one in seen if "f" not in one.written and "p" not in one.written], LINES, lambda one: one.line))
    rngs = [streams.rng(SEED, "paragraph_start", "lines", args.pages, draw) for draw in range(args.draws)]
    print(f"\nthe first lines less the other lines, against {args.draws} draws of as many lines of every page")
    print(describe_against(seen, rngs))
    if args.show:
        print("\nthe first lines word by word: the pieces, and the item held with the signs more")
        print(describe_first_lines(seen))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="the pieces, the items held and the runs of one place, by the line of the paragraph, against drawn lines")
    run.add_argument("--draws", type=int, default=DRAWS)
    run.add_argument("--show", action="store_true", help="the first lines word by word")
    benches = commands.add_parser("benches", help="every bench gallows with what stands around it")
    for command in (run, benches):
        command.add_argument("--pages", default=PAGES)
    return parser.parse_args()


def seen_on(name: str) -> list[Seen]:
    """Every word of a page with its place in its paragraph and what the wheel makes of it."""
    found = []
    for page in sources.page(name):
        for paragraph in page.paragraphs:
            step = 0
            for line, words in enumerate(paragraph):
                for word in words:
                    step += 1
                    found.append(seen_of(word, page.name, line, step))
    return found


def seen_of(word: sources.Word, page: str, line: int, step: int) -> Seen:
    variants = envelope.decompose(word, rings=RINGS).variants
    spelt = [(variant.fewest(), len(variant.letters), variant) for variant in variants if variant.fewest() is not None]
    held = [one for one in (nearest(variant.letters) for variant in variants) if one is not None]
    best = min(held, key=lambda one: len(one[1])) if held else None
    single = any(single_run(variant.letters) for variant in variants)
    if not spelt:
        return Seen(page, word.locus, line, step, word.written, 0, None, False, "", best, single)

    fewest, glyphs, variant = min(spelt, key=lambda one: one[:2])
    cheapest = variant.decompositions()[0]
    return Seen(page, word.locus, line, step, word.written, glyphs, fewest, fewest == 1 and cheapest.pieces[0].whole, cheapest.text, best, single)


def nearest(word: Letters) -> tuple[Letters, Letters] | None:
    """The whole item the word holds with the fewest signs more, and those signs; None when it holds none within MORE."""
    best = None
    for item in whole_items():
        if not 0 <= len(word) - len(item) <= MORE:
            continue

        more = inside(same(item), same(word))
        if more is not None and (best is None or len(more) < len(best[1])):
            best = (item, more)
    return best


def inside(item: Letters, word: Letters) -> Letters | None:
    """The signs of the word left over when the item is read in it in order; None when the item is not there."""
    at = 0
    more = []
    for letter in word:
        if at < len(item) and letter == item[at]:
            at += 1
        else:
            more.append(letter)
    return tuple(more) if at == len(item) else None


def same(letters: Letters) -> Letters:
    return tuple(SAME.get(letter, letter) for letter in letters)


def single_run(letters: Letters) -> bool:
    """The word holds a run of LEAST+ signs that stands at one place of the wheel only."""
    for start in range(len(letters)):
        for end in range(start + LEAST, len(letters) + 1):
            if len({(place.ring, place.place) for place in wheel_index().locations(letters[start:end])}) == 1:
                return True
    return False


@functools.cache
def wheel_index() -> envelope.Index:
    return envelope.index(rings=RINGS)


@functools.cache
def whole_items() -> tuple[Letters, ...]:
    """The whole items of the output rings of LEAST+ glyphs, the longest first."""
    found = {letters for letters, places in wheel_index().items() if any(place.whole for place in places) and len(envelope.render(letters)) >= LEAST}
    return tuple(sorted(found, key=lambda letters: (-len(letters), letters)))


def describe(seen: list[Seen], bands: tuple[tuple[int, int], ...], place) -> str:
    lines = [
        f"  {'place':>7s} {'words':>6s} {'spelt':>6s} {'per glyph':>10s} {'one piece':>10s} {'whole item':>11s} {'item':>6s} {'item + 1':>9s} {'item + 2':>9s} {'one place':>10s}"
    ]
    for low, high in bands:
        here = [one for one in seen if low <= place(one) <= high]
        if not here:
            continue

        got = Shares.of(here)
        label = str(low) if low == high else f"{low}-{high if high < 1_000 else ''}"
        held = collections.Counter(len(one.held[1]) for one in here if one.held)
        lines.append(
            f"  {label:>7s} {len(here):6d} {got.spelt:6.2f} {got.per_glyph:10.3f} {got.one_piece:10.2f} {got.whole:11.2f} "
            f"{held[0] / len(here):6.2f} {held[1] / len(here):9.2f} {held[2] / len(here):9.2f} {got.single:10.2f}"
        )
    return "\n".join(lines)


def describe_against(seen: list[Seen], rngs: list[random.Random]) -> str:
    """Per measure the first lines less the other lines, in the text and over the draws of first lines."""
    by_page = collections.defaultdict(dict)
    for one in seen:
        by_page[one.page].setdefault(one.locus, []).append(one)
    first = {page: {locus for locus, words in found.items() if words[0].line == 0} for page, found in by_page.items()}
    text = differences(by_page, first)
    drawn = [differences(by_page, {page: set(rng.sample(sorted(found), len(first[page]))) for page, found in by_page.items()}) for rng in rngs]
    more_crumbled = sum(
        1
        for words in paragraphs_of(seen)
        if Shares.of([one for one in words if one.line == 0]).per_glyph > Shares.of([one for one in words if one.line > 0]).per_glyph
    )
    lines = [f"  {'measure':>22s} {'text':>8s} {'drawn':>8s} {'±':>6s} {'z':>6s} {'draws as far':>13s}"]
    for name in Shares.NAMES:
        others = [one[name] for one in drawn]
        spread = statistics.pstdev(others)
        middle = statistics.fmean(others)
        far = sum(abs(other - middle) >= abs(text[name] - middle) for other in others)
        lines.append(
            f"  {name:>22s} {text[name]:+8.3f} {middle:+8.3f} {spread:6.3f} {(text[name] - middle) / spread if spread else 0.0:+6.2f} {far:8d} of {len(others)}"
        )
    lines.append(f"  paragraphs whose first line takes more pieces per glyph than their other lines: {more_crumbled} of {len(paragraphs_of(seen))}")
    return "\n".join(lines)


def differences(by_page: dict[str, dict[str, list[Seen]]], first: dict[str, set[str]]) -> dict[str, float]:
    """Per measure the share over the lines taken as first less the share over the other lines."""
    taken = [one for page, found in by_page.items() for locus, words in found.items() if locus in first[page] for one in words]
    left = [one for page, found in by_page.items() for locus, words in found.items() if locus not in first[page] for one in words]
    one, other = Shares.of(taken), Shares.of(left)
    return {name: getattr(one, name) - getattr(other, name) for name in Shares.NAMES}


def paragraphs_of(seen: list[Seen]) -> list[list[Seen]]:
    """The words by paragraph, the paragraphs of more than one line."""
    found: list[list[Seen]] = []
    for one in seen:
        if one.step == 1:
            found.append([])
        found[-1].append(one)
    return [words for words in found if any(one.line > 0 for one in words)]


def describe_first_lines(seen: list[Seen]) -> str:
    lines = []
    for one in seen:
        if one.line > 0:
            continue
        if one.step == 1:
            lines.append(f"\n  {one.locus}")
        held = f"{envelope.render(one.held[0])} + {' '.join(one.held[1]) or 'nothing'}" if one.held else ""
        lines.append(f"    {one.written:14s} {one.text or '-- not spelt':24s} {held}")
    return "\n".join(lines)


def describe_benches(pages: list[str]) -> str:
    """Every bench gallows of the pages by gallows, with what stands around it, and the counts."""
    found = [one for name in pages for one in benches_on(name)]
    words = sum(len(line) for name in pages for page in sources.page(name) for line in page.lines())
    first = sum(len(paragraph[0]) for name in pages for page in sources.page(name) for paragraph in page.paragraphs)
    lines = [f"{len(found)} benches in {words} words; {first} words ({first / words:.3f}) stand on the first line of a paragraph"]
    for gallows in "ktpf":
        here = [one for one in found if one.gallows == gallows]
        lines.append(f"\nc{gallows}h: {len(here)}, on the first line of a paragraph {sum(one.line == 0 for one in here)}")
        lines += [
            f"  {one.locus:10s} word {one.at:2d}/{one.size:2d} line {one.line:2d}   {one.word_before:>12s} | {one.before:>6s} [c{gallows}h] {one.after:<7s} | {one.word_after}"
            for one in here
        ]
        lines.append(
            "  before it in the word: "
            + ", ".join(f"{text or 'nothing'} {times}" for text, times in collections.Counter(one.before for one in here).most_common())
        )
        lines.append(
            "  after it in the word:  "
            + ", ".join(f"{text or 'nothing'} {times}" for text, times in collections.Counter(one.after for one in here).most_common())
        )
    return "\n".join(lines)


def benches_on(name: str) -> list[Bench]:
    found = []
    for page in sources.page(name):
        for paragraph in page.paragraphs:
            for line, words in enumerate(paragraph):
                for at, word in enumerate(words):
                    for match in BENCH.finditer(word.written):
                        before = words[at - 1].written if at else "|"
                        after = words[at + 1].written if at + 1 < len(words) else "|"
                        found.append(
                            Bench(
                                match.group(1), word.locus, at + 1, len(words), line, word.written[: match.start()], word.written[match.end() :], before, after
                            )
                        )
    return found


@dataclass(frozen=True)
class Shares:
    """Over some words: the share spelt, the pieces per glyph, the words of one piece, the whole items, the words holding an item, the words with a run of one place."""

    NAMES = ("per_glyph", "one_piece", "whole", "held", "single")

    spelt: float
    per_glyph: float
    one_piece: float
    whole: float
    held: float
    single: float

    @classmethod
    def of(cls, words: list[Seen]) -> Shares:
        spelt = [one for one in words if one.pieces is not None]
        if not spelt:
            return cls(0.0, 0.0, 0.0, 0.0, 0.0, 0.0)

        return cls(
            len(spelt) / len(words),
            sum(one.pieces for one in spelt) / sum(one.glyphs for one in spelt),
            sum(one.pieces == 1 for one in spelt) / len(spelt),
            sum(one.whole for one in spelt) / len(spelt),
            sum(one.held is not None for one in words) / len(words),
            sum(one.single for one in words) / len(words),
        )


@dataclass(frozen=True)
class Seen:
    """A word where it stands in its paragraph, and against the wheel: its fewest pieces, the item it holds, a run of one place."""

    page: str
    locus: str
    line: int
    step: int
    written: str
    glyphs: int
    pieces: int | None
    whole: bool
    text: str
    held: tuple[Letters, Letters] | None
    single: bool


@dataclass(frozen=True)
class Bench:
    """A bench gallows in its word and its line."""

    gallows: str
    locus: str
    at: int
    size: int
    line: int
    before: str
    after: str
    word_before: str
    word_after: str


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
