"""
Is the cycle of three lines in hand 1 a cycle, or the place on the page, or chance? (follows FAKTA I51)

In state_line_cycle.py the number of the line on its page modulo 3 told of the next word in hand 1 by +2.5 to
+3.8 spreads in all five forms, above all eight random numberings; the planted control had no power in the
lines of hand 1, so the test could neither hold nor drop it. Four questions that can be put to the trace
itself:

1. Does it stand out of many random numberings (RANDOM, not eight)?
2. Is it the place on the page? Pages of hand 1 are short, so the line number modulo 3 is not free of where
   on the page a line stands. Labels with the same number of classes but no cycle: the third of the page the
   line stands in, and blocks of three lines (lines 0 to 2, 3 to 5, 6 to 8, then again).
3. Does it hold when the lines are counted from the start of the paragraph, not of the page?
4. Does it hold in each half of the pages apart (every other page)?

Measure   That of state_line_cycle.py, the label of the line as the state: what it tells of the next word once
          the word is known, as the difference from the same lines with their inner words scrambled, in
          spreads of the scrambled.
Text      Hand 1, five forms; opening lines of paragraphs counted but not measured. Free variants merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_line_cycle_hand1.py > state_line_cycle_hand1_run.txt
"""

from __future__ import annotations

import corpus
import numpy as np
import state_kinds
from dataclasses import dataclass

RANDOM = 60
CYCLES = (2, 3, 4, 5, 6, 7)
TRACE = 3
HAND = "1"

Word = tuple[str, ...]


@dataclass
class Numbered:
    page: int
    number: int
    inside: int
    start: str
    words: list[Word]


def main() -> None:
    rng = np.random.default_rng(31)
    print("the label of the line as the state, hand 1: z of the difference from the same lines scrambled")
    for form, layers in state_kinds.FORMS:
        lines = text(layers)
        sizes = page_sizes(lines)
        print(f"\n##### {form}: {len(lines)} lines on {len(sizes)} pages")
        for length in CYCLES:
            print(f"  cycle of {length}: from the top of the page {seen(lines, [line.number % length for line in lines], rng):+5.1f}, from the start of the paragraph {seen(lines, [line.inside % length for line in lines], rng):+5.1f}", flush=True)
        print(f"  no cycle, three classes: the third of the page {seen(lines, [min(3 * line.number // sizes[line.page], 2) for line in lines], rng):+5.1f}, blocks of three lines {seen(lines, [line.number // 3 % 3 for line in lines], rng):+5.1f}", flush=True)
        for half in (0, 1):
            part = [line for line in lines if line.page % 2 == half]
            print(f"  cycle of {TRACE}, pages of half {half + 1} ({len(part)} lines): {seen(part, [line.number % TRACE for line in part], rng):+5.1f}", flush=True)
        dealt = sorted(seen(lines, random_cycle(lines, TRACE, rng), rng) for _ in range(RANDOM))
        true = seen(lines, [line.number % TRACE for line in lines], rng)
        print(f"  cycle of {TRACE} measured again {true:+5.1f} | {RANDOM} random numberings from {dealt[0]:+5.1f} to {dealt[-1]:+5.1f}, middle {dealt[RANDOM // 2]:+5.1f}, the fifth highest {dealt[-5]:+5.1f} | as high or higher: {sum(1 for value in dealt if value >= true)}", flush=True)


def text(layers: tuple[str, ...]) -> list[Numbered]:
    lines: list[Numbered] = []
    pages: dict[str, int] = {}
    locus = None
    keep = False
    number = inside = 0
    for token in corpus.tokens():
        if token.kind != "P" or token.hand != HAND:
            continue

        if (token.page, token.locus) != locus:
            number = number + 1 if token.page in pages else 0
            inside = 0 if token.opens else inside + 1
            pages.setdefault(token.page, len(pages))
            locus = (token.page, token.locus)
            keep = not token.opens
            if keep:
                lines.append(Numbered(pages[token.page], number, inside, corpus.glyphs_of(token.written, True)[0], []))
        if keep:
            lines[-1].words.extend(tuple(word) for word in corpus.words_of(token, layers))

    return [line for line in lines if line.words]


def page_sizes(lines: list[Numbered]) -> dict[int, int]:
    sizes: dict[int, int] = {}
    for line in lines:
        sizes[line.page] = max(sizes.get(line.page, 0), line.number + 1)
    return sizes


def random_cycle(lines: list[Numbered], length: int, rng: np.random.Generator) -> list[int]:
    pages: dict[int, list[int]] = {}
    for line in lines:
        pages.setdefault(line.page, []).append(line.number)

    numbers = {}
    for page, found in pages.items():
        for old, new in zip(found, rng.permutation(len(found))):
            numbers[(page, old)] = int(new)
    return [numbers[(line.page, line.number)] % length for line in lines]


def seen(lines: list[Numbered], labels: list[int], rng: np.random.Generator) -> float:
    pairs = state_kinds.Pairs.of([state_kinds.Line(str(label), line.start, line.words) for line, label in zip(lines, labels)])
    true = pairs.told("sheet", state_kinds.SHUFFLES, rng)[0]
    mixed = np.array([pairs.scrambled(rng).told("sheet", state_kinds.REFERENCE_SHUFFLES, rng)[0] for _ in range(state_kinds.SCRAMBLES)])
    return float((true - mixed.mean()) / mixed.std(ddof=1))


if __name__ == "__main__":
    main()
