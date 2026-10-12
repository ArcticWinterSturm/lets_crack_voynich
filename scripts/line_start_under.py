"""
Does the start of a line avoid the start of the line above, and which part of it does?

The first step of the wheel theory (remotefox_analyza_kola.md): at the start of a line the scribe makes up a glyph, another
one than the line above has. The support is FAKTA E20: the same first glyph stands under itself 267 times
where 492 are awaited. That was counted on the raw transliteration, where the first glyph of a line is now an
extra glyph put before the word (a quarter of the lines, FAKTA A21) and now the plain start of the word. The
theory needs to know which of the two avoids the line above.

Measure   Pairs of lines one under the other inside a paragraph (the opening line of a paragraph left out).
          The number of pairs with the same value, against the values dealt anew among the lines of the page
          (SHUFFLES times): awaited number, its spread, z. The same two lines apart.
Values    whole       the first glyph of the line as written
          word        the first glyph of the first word with the extra glyph taken off (the corpus column stem)
          plain       the first glyph, only pairs of lines that both have no extra glyph
          extra       the extra glyph, only pairs of lines that both have one
          has extra   whether the line has an extra glyph at all
Planted   The whole first glyphs of every page dealt anew and then every line that repeats the line above
          swapped away with a line further down when one fits: a scribe who avoids the glyph above. And the
          plain deal, where the test must show nothing.
Text      Hands 1, 2, 3 and together. Free variants not merged (as E20) and merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/line_start_under.py > line_start_under_run.txt
"""

from __future__ import annotations

import random
import corpus
import statistics
from dataclasses import dataclass

SHUFFLES = 1000
HANDS = ("123", "1", "2", "3")
VALUES = ("whole", "word", "plain", "extra", "has extra")


@dataclass
class Start:
    page: str
    hand: str
    opens: bool
    whole: str
    word: str
    extra: str


def main() -> None:
    rng = random.Random(1)
    for merged in (False, True):
        lines = starts(merged)
        print(f"\n##### free variants {'merged' if merged else 'as written'}: {len(lines)} lines, {sum(1 for line in lines if line.extra)} with an extra glyph")
        for hands in HANDS:
            chosen = [line for line in lines if line.hand in hands]
            print(f"\n=== hands {hands}")
            for value in VALUES:
                for apart in (1, 2):
                    report(f"{value}, {apart} apart", chosen, value, apart, rng)

    lines = starts(False)
    print("\n##### planted, hands 123, free variants as written")
    report("dealt anew (nothing to find)", dealt(lines, rng, avoiding=False), "whole", 1, rng)
    report("a scribe avoiding the glyph above", dealt(lines, rng, avoiding=True), "whole", 1, rng)


def starts(merged: bool) -> list[Start]:
    lines = []
    for token in corpus.tokens():
        if token.kind != "P" or token.place != 1 or token.noise not in ("-", ""):
            continue

        extra = token.letter.split(":")[1] if ":" in token.letter else ""
        whole = corpus.glyphs_of(token.written, merged)
        word = corpus.glyphs_of(token.stem, merged) if extra else whole
        if whole and word:
            lines.append(Start(token.page, token.hand, bool(token.opens), whole[0], word[0], extra))
    return lines


def value_of(line: Start, value: str) -> str | None:
    if value == "whole":
        return line.whole
    if value == "word":
        return line.word
    if value == "plain":
        return None if line.extra else line.whole
    if value == "extra":
        return line.extra or None
    return "yes" if line.extra else "no"


def report(name: str, lines: list[Start], value: str, apart: int, rng: random.Random) -> None:
    pages: dict[str, list[Start]] = {}
    for line in lines:
        pages.setdefault(line.page, []).append(line)

    places = []
    for page_lines in pages.values():
        values = [value_of(line, value) for line in page_lines]
        pairs = [(i, i + apart) for i in range(len(page_lines) - apart) if not any(line.opens for line in page_lines[i + 1 : i + apart + 1])]
        places.append((values, pairs))

    seen, pairs_counted = same(places)
    if not pairs_counted:
        print(f"  {name:36} no pairs")
        return

    drawn = []
    for _ in range(SHUFFLES):
        mixed = []
        for values, pairs in places:
            filled = [v for v in values if v is not None]
            rng.shuffle(filled)
            fill = iter(filled)
            mixed.append(([next(fill) if v is not None else None for v in values], pairs))
        drawn.append(same(mixed)[0])
    mean, spread = statistics.mean(drawn), statistics.pstdev(drawn)
    below = sum(1 for count in drawn if count <= seen) / SHUFFLES
    print(f"  {name:36} pairs {pairs_counted:5}  the same {seen:5} ({seen / pairs_counted:5.1%})  awaited {mean:7.1f} ± {spread:4.1f}  z {(seen - mean) / spread if spread else 0:+6.1f}  dealt anew as few or fewer {below:.1%}")


def same(places: list[tuple[list, list[tuple[int, int]]]]) -> tuple[int, int]:
    seen = counted = 0
    for values, pairs in places:
        for i, j in pairs:
            if values[i] is not None and values[j] is not None:
                counted += 1
                seen += values[i] == values[j]
    return seen, counted


def dealt(lines: list[Start], rng: random.Random, avoiding: bool) -> list[Start]:
    pages: dict[str, list[Start]] = {}
    for line in lines:
        pages.setdefault(line.page, []).append(line)

    out = []
    for page_lines in pages.values():
        values = [line.whole for line in page_lines]
        rng.shuffle(values)
        if avoiding:
            for i in range(1, len(values)):
                later = next((j for j in range(i + 1, len(values)) if values[j] != values[i - 1]), None)
                if values[i] == values[i - 1] and later is not None:
                    values[i], values[later] = values[later], values[i]
        out += [Start(line.page, line.hand, line.opens, value, value, "") for line, value in zip(page_lines, values)]
    return out


if __name__ == "__main__":
    main()
