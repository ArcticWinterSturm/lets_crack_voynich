"""
Is the start of a word left out where it would double the glyph before it?

RemoteFox (6 Oct 2026): "There are random glyphs at the starts of words, sometimes, and when they are not
there, it is because they would double the start." Point 7 of "Co by teorii kola rozhodlo" in remotefox_analyza_kola.md. A rough count
(first glyph of a word repeating the last glyph of the word before, against independence) went the right way
but could not be told from the seam, which ties the end of a word to the start of the next anyway.

Measure   Neighbouring words inside a line. Every word is its start (word_parts: qo, o, q, d, y, s, or none)
          and its rest. For a start p and a last glyph x of the word before: the odds that a rest stands with
          the start p rather than bare, after x, against the same odds after every other last glyph, pooled
          over the rests that are seen both ways (Mantel-Haenszel). Below 1: after x the start p is left out.
          The claim is about the pairs where the start would repeat the glyph before it (o after -o, y after
          -y, d after -d, s after -s): they should be the lowest of their start, well under 1. The other
          pairs show what the seam does without any doubling.
Spread    The lines resampled RESAMPLES times; the middle 95 % of the odds ratio.
Planted   The starts of every rest dealt anew among its words (no tie to the word before is left): all ratios
          must come out near 1. And the same with the rule put in: a start that would repeat the glyph before
          it is dropped every second time; the four pairs must come out well under 1 and the others near 1 (the
          number is an odds ratio: dropping every second start gives 0.26 to 0.8 here, not one half).
Text      Six forms; hands 2 and 3 together, and hand 1. Free variants merged. Pairs with fewer than FLOOR
          words on either side of the ratio are not shown.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/doubled_start.py > doubled_start_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
import word_parts
from collections import defaultdict

STARTS = ("o", "y", "d", "s", "qo")
ENDS = ("y", "n", "l", "r", "o", "s", "d")
RESAMPLES = 200
FLOOR = 20
HANDS = ("23", "1")

Word = tuple[str, ...]
Pair = tuple[str, str, Word]


def main() -> None:
    rng = random.Random(1)
    for stack in metrics.STACKS:
        for hands in HANDS:
            lines = [line for paragraph in corpus.paragraphs(metrics.LAYERS[stack] + ("merged",), hands=hands) for line in paragraph]
            pairs = [pairs_of(line) for line in lines]
            print(f"\n##### {stack}, hands {hands}: {sum(len(line) for line in pairs)} pairs of neighbouring words")
            report("manuscript", pairs, rng)
            if stack in ("written", "standing"):
                report("planted: starts dealt anew", dealt(pairs, rng, rule=False), rng)
                report("planted: a doubling start dropped every second time", dealt(pairs, rng, rule=True), rng)


def pairs_of(line: list[Word]) -> list[Pair]:
    """
    For every word of a line but the first: the last glyph of the word before, its start and its rest.
    """
    out = []
    for before, word in zip(line, line[1:]):
        start, middle, ending = word_parts.split(word)
        rest = (*middle, *ending)
        if rest and len(before) > 1:
            out.append((before[-1], "".join(start), rest))
    return out


def dealt(lines: list[list[Pair]], rng: random.Random, rule: bool) -> list[list[Pair]]:
    by_rest: dict[Word, list[str]] = defaultdict(list)
    for line in lines:
        for _, start, rest in line:
            by_rest[rest].append(start)
    for starts in by_rest.values():
        rng.shuffle(starts)

    out = []
    for line in lines:
        made = []
        for end, _, rest in line:
            start = by_rest[rest].pop()
            if rule and start == end and rng.random() < 0.5:
                start = ""
            made.append((end, start, rest))
        out.append(made)
    return out


def report(name: str, lines: list[list[Pair]], rng: random.Random) -> None:
    print(f"  {name}")
    seen = ratios(lines)
    drawn = [ratios(rng.choices(lines, k=len(lines))) for _ in range(RESAMPLES)]
    print("    start   " + "".join(f"after -{end:<16}" for end in ENDS))
    for start in STARTS:
        cells = []
        for end in ENDS:
            ratio, words = seen.get((start, end), (None, 0))
            if ratio is None or words < FLOOR:
                cells.append(f"{'.':<22}")
                continue

            spread = sorted(draw[(start, end)][0] for draw in drawn if draw.get((start, end), (None, 0))[0] is not None)
            low, high = (spread[int(0.025 * len(spread))], spread[int(0.975 * len(spread)) - 1]) if len(spread) > 20 else (float("nan"), float("nan"))
            mark = "*" if start == end else " "
            cells.append(f"{mark}{ratio:4.2f} ({low:4.2f}-{high:4.2f}) {'':<5}")
        print(f"    {start:<7} " + "".join(cells))
    doubled = [seen[(glyph, glyph)][0] for glyph in STARTS if (glyph, glyph) in seen and seen[(glyph, glyph)][0] is not None and seen[(glyph, glyph)][1] >= FLOOR]
    others = [ratio for (start, end), (ratio, words) in seen.items() if start != end and ratio is not None and words >= FLOOR]
    if doubled and others:
        print(f"    the pairs that would double: {' '.join(f'{ratio:.2f}' for ratio in doubled)}; the other pairs from {min(others):.2f} to {max(others):.2f}, middle {sorted(others)[len(others) // 2]:.2f}")


def ratios(lines: list[list[Pair]]) -> dict[tuple[str, str], tuple[float | None, int]]:
    """
    For every start and every last glyph before: the pooled odds ratio of the start standing rather than the
    bare rest after that glyph against after any other, and the number of words with that start after it.
    """
    counts: dict[Word, dict[str, dict[str, int]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for line in lines:
        for end, start, rest in line:
            counts[rest][end][start] += 1

    out: dict[tuple[str, str], tuple[float | None, int]] = {}
    for start in STARTS:
        for end in ENDS:
            top = bottom = 0.0
            words = 0
            for by_end in counts.values():
                with_here, bare_here = by_end[end][start], by_end[end][""]
                with_else = sum(found[start] for other, found in by_end.items() if other != end)
                bare_else = sum(found[""] for other, found in by_end.items() if other != end)
                total = with_here + bare_here + with_else + bare_else
                if not total or not (with_here + with_else) or not (bare_here + bare_else):
                    continue

                top += with_here * bare_else / total
                bottom += bare_here * with_else / total
                words += with_here + bare_here
            out[(start, end)] = (top / bottom if bottom else None, words)
    return out


if __name__ == "__main__":
    main()
