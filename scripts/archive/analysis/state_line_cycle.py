"""
Is there a schedule of settings by the line: does the number of the line, in a cycle, change what follows?

Point 9 of "Co by teorii kola rozhodlo" in remotefox_analyza_kola.md. The column of f49v goes in a cycle of six marks, one a line, across
the borders of paragraphs. If that is a schedule of the settings of the device, the cycle should show where
it is not written down. And the first glyph of a line avoids that of the line above and comes back two lines
below more often than it should (FAKTA I46), which is what a cycle of two would do.

Measure   That of state_kinds.py, with the place of the line in a cycle in the role of the sheet: the number
          of the line on its page modulo CYCLES. Three views: the cycle itself as the state (does it tell of
          the next word once the word is known), and the seam and the start of the line inside the strata of
          the cycle. Against the same lines with their inner words in random order.
Null      The lines of every page given numbers in a random order (RANDOM times, cycle of six): what a cycle
          with no meaning gives.
Planted   A Latin text one letter per word, the table another for every place of a cycle of six, alone and
          together with the last glyph of the word before; 0 and 25 % of null words. Measured with the true
          cycle and with the other lengths, which must show less.
Text      Five forms; hands 2 and 3 together, and hand 1. Lines counted on the page from its first line of
          paragraph text, opening lines of paragraphs counted but not measured.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_line_cycle.py > state_line_cycle_run.txt
"""

from __future__ import annotations

import corpus
import numpy as np
import state_kinds
from dataclasses import dataclass
from table_cipher_bench import letters_of

KINDS = ("sheet", "seam in sheet", "line start in sheet")
CYCLES = (2, 3, 4, 5, 6, 7)
TRUE = 6
RANDOM = 8
HANDS = ("23", "1")

Word = tuple[str, ...]


@dataclass
class Numbered:
    page: str
    number: int
    start: str
    words: list[Word]


def main() -> None:
    rng = np.random.default_rng(19)
    latin = letters_of(state_kinds.PLAIN)
    state_kinds.KINDS = KINDS
    print("what the place of the line in a cycle tells of the next word once the word is known (kind sheet), and the seam and the line start inside the cycle: thousandths of a bit per pair above the null (z) | the same lines scrambled | z of the difference")
    for hands in HANDS:
        lines = text(state_kinds.FORMS[0][1], hands)
        print(f"\n##### planted in the lines of hands {hands}: {len(lines)} lines")
        for hidden in ("sheet", "sheet and seam"):
            for nulls in state_kinds.NULL_SHARES:
                planted = state_kinds.planted(labelled(lines, cycle(lines, TRUE)), latin, nulls, hidden, rng)
                print(f"\n  hidden: the table by the cycle of {TRUE}{' and the seam' if hidden != 'sheet' else ''}, nulls {nulls}")
                for length in CYCLES:
                    state_kinds.report(f"    cycle of {length}", relabelled(planted, cycle(lines, length)), rng)

    for form, layers in state_kinds.FORMS:
        for hands in HANDS:
            lines = text(layers, hands)
            print(f"\n##### {form}, hands {hands}: {len(lines)} lines")
            for length in CYCLES:
                state_kinds.report(f"  cycle of {length}", labelled(lines, cycle(lines, length)), rng)
            for number in range(RANDOM):
                state_kinds.report(f"  random numbers, cycle of {TRUE}, {number + 1}", labelled(lines, random_cycle(lines, TRUE, rng)), rng)


def text(layers: tuple[str, ...], hands: str) -> list[Numbered]:
    lines: list[Numbered] = []
    locus = None
    keep = False
    page = None
    number = 0
    for token in corpus.tokens():
        if token.kind != "P" or token.hand not in hands:
            continue

        if (token.page, token.locus) != locus:
            locus = (token.page, token.locus)
            number = number + 1 if token.page == page else 0
            page = token.page
            keep = not token.opens
            if keep:
                lines.append(Numbered(token.page, number, corpus.glyphs_of(token.written, True)[0], []))
        if keep:
            lines[-1].words.extend(tuple(word) for word in corpus.words_of(token, layers))

    return [line for line in lines if line.words]


def cycle(lines: list[Numbered], length: int) -> list[str]:
    return [str(line.number % length) for line in lines]


def random_cycle(lines: list[Numbered], length: int, rng: np.random.Generator) -> list[str]:
    numbers: dict[tuple[str, int], int] = {}
    pages: dict[str, list[int]] = {}
    for line in lines:
        pages.setdefault(line.page, []).append(line.number)
    for page, found in pages.items():
        for old, new in zip(found, rng.permutation(len(found))):
            numbers[(page, old)] = int(new)
    return [str(numbers[(line.page, line.number)] % length) for line in lines]


def labelled(lines: list[Numbered], labels: list[str]) -> list[state_kinds.Line]:
    return [state_kinds.Line(label, line.start, line.words) for line, label in zip(lines, labels)]


def relabelled(lines: list[state_kinds.Line], labels: list[str]) -> list[state_kinds.Line]:
    return [state_kinds.Line(label, line.start, line.words) for line, label in zip(lines, labels)]


if __name__ == "__main__":
    main()
