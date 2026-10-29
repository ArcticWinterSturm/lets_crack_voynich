"""
Are the lines of f66r variants of one sentence, and do they hold the same count of words for a reason?
(RemoteFox, 8. 10. 2026: "on the left there is a word, to the right of it two or three variants. then there
are sentences with the same count of words?"; the quick counts of FAKTA I71 done over as a script)

Place     How alike are the words standing at the same place of two lines of the page (one minus the edit
          distance in glyphs over the longer length; the mean over all pairs of lines and all places both
          lines have), for all pairs of lines and for lines one under the other. Null: the words of every
          line in a new order. A page is as far from its null as its score lies above the mean of the
          dealt scores in their spreads.
Count     The spread (variance) of the count of words in the full lines of the page (a line that does not
          close a paragraph and is at least FULL of the median width of the page in glyphs), against the
          same lines filled anew: the words of the full lines in a new order, every line taking words up to
          the width it has on the page.
Block     f66r alone. A line belongs to the word of the first column whose signs it stands at (a sign
          and a line as f66r_figure.paired_off pairs them). Two lines one under the other of the same word against two lines one under the other of
          different words: the difference of their scores of Place. Null: which pairs are of one word
          dealt anew among the pairs.

The other pages are every page with LINES lines of paragraphs or more; all six forms of the text
(metrics.STACKS), nothing merged. There is no control with a known answer here: the page is measured
against its own shuffles and laid among the other pages.

Predicted before the first run: the words at the same place are more alike on f66r than in its shuffled
lines, as on most pages (a line has places), and f66r is not in the highest tenth of the pages; lines one
under the other are no further from their null than all pairs; the spread of the count of words on f66r is
between 0,8 and 1,2 of the spread of the lines filled anew and f66r is in the middle half of the pages;
the lines of one word of the column are not more alike than neighbours of different words (inside the
middle nine tenths).

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_lines_alike.py > f66r_lines_alike_run.txt
"""

from __future__ import annotations

import corpus
import random
import metrics
import functools
import statistics
import numpy as np
import f66r_figure as leaf
from f66r_wheel_match import czech

LEAF = "f66r"
LINES = 15
FULL = 0.8
DEALS = 200
DEALS_LEAF = 5000

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    table = [token for token in corpus.tokens() if token.kind == "P"]
    blocks = blocks_of_lines()
    dealer = random.Random(0)
    generator = np.random.default_rng(0)

    place_rows, count_rows, block_rows = [], [], []
    for form, layers in metrics.STACKS.items():
        pages: dict[str, dict[str, Line]] = {}
        closing: dict[str, set[str]] = {}
        for token in table:
            words = corpus.words_of(token, layers)
            pages.setdefault(token.page, {}).setdefault(token.locus, []).extend(words)
            if token.closes:
                closing.setdefault(token.page, set()).add(token.locus)

        scores, spreads = {}, {}
        for page, loci in pages.items():
            lines = [line for line in loci.values() if line]
            if len(lines) < LINES:
                continue

            scores[page] = placed(lines, DEALS_LEAF if page == LEAF else DEALS, generator)
            full = full_lines([(line, locus in closing.get(page, set())) for locus, line in loci.items() if line])
            if len(full) >= LINES // 2:
                spreads[page] = filled(full, DEALS_LEAF if page == LEAF else DEALS, dealer)

        seen = scores[LEAF]
        place_rows.append(
            f"| {form} | {czech(seen['all'][0], 3)} | {czech(seen['all'][1], 3)} | {czech(seen['all'][3] * 100, 1)} % | {czech(seen['all'][2], 1)} | {rank(scores, 'all')} | "
            f"{czech(seen['under'][0], 3)} | {czech(seen['under'][1], 3)} | {czech(seen['under'][3] * 100, 1)} % | {czech(seen['under'][2], 1)} | {rank(scores, 'under')} |"
        )
        spread = spreads[LEAF]
        ratios = sorted((other[0] / other[1] for other in spreads.values() if other[1]), reverse=True)
        count_rows.append(f"| {form} | {spread[3]} | {spread[4]} | {czech(spread[0], 2)} | {czech(spread[1], 2)} | {czech(spread[0] / spread[1], 2)} | {czech(spread[2] * 100, 1)} % | {ratios.index(spread[0] / spread[1]) + 1}. z {len(ratios)} |")
        block_rows.append(f"| {form} | " + of_one_word(list(pages[LEAF].values()), blocks, dealer) + " |")

    print("### Slova na stejném místě řádku\n")
    print("| podoba | všechny dvojice řádků | přeházené řádky | tolik nebo víc | o kolik rozptylů nad | pořadí mezi stránkami | řádky pod sebou | přeházené | tolik nebo víc | o kolik rozptylů nad | pořadí |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    print("\n".join(place_rows) + "\n")
    print("### Počet slov v plných řádcích\n")
    print("| podoba | plných řádků | slov v řádku nejméně až nejvíc | rozptyl počtu slov | po novém naplnění | poměr | při naplnění tolik nebo míň | pořadí poměru mezi stránkami (od největšího) |")
    print("|---|---|---|---|---|---|---|---|")
    print("\n".join(count_rows) + "\n")
    print("### Řádky téhož slova sloupce proti sousedům z různých slov\n")
    print("| podoba | dvojic téhož slova | dvojic různých slov | podoba na stejném místě: téhož slova | různých slov | rozdíl | při rozdání tolik nebo víc |")
    print("|---|---|---|---|---|---|---|")
    print("\n".join(block_rows) + "\n")
    print("Řádky podle slova sloupce: " + ", ".join(str(blocks.count(block)) for block in sorted(set(blocks))) + ".")


def placed(lines: list[Line], deals: int, generator: np.random.Generator) -> dict[str, tuple[float, float, float, float]]:
    """
    The score of Place of the page for all pairs of lines and for lines one under the other: the score, the
    mean of the dealt scores, how many of their spreads the score lies above it, the share of deals as high.
    """
    words = [word for line in lines for word in line]
    kinds = list(dict.fromkeys(words))
    index = {word: place for place, word in enumerate(kinds)}
    small = np.array([[likeness(first, second) for second in kinds] for first in kinds])
    ids = np.array([index[word] for word in words])
    alike = small[np.ix_(ids, ids)]
    of_line = np.array([number for number, line in enumerate(lines) for _ in line])
    apart = of_line[:, None] != of_line[None, :]
    under = np.abs(of_line[:, None] - of_line[None, :]) == 1

    def score(places: np.ndarray) -> tuple[float, float]:
        same = places[:, None] == places[None, :]
        return float(alike[same & apart].mean()), float(alike[same & under].mean())

    seen = score(np.array([place for line in lines for place in range(len(line))]))
    dealt = [score(np.concatenate([generator.permutation(len(line)) for line in lines])) for _ in range(deals)]
    out = {}
    for which, said in enumerate(("all", "under")):
        others = [deal[which] for deal in dealt]
        middle = statistics.fmean(others)
        out[said] = (seen[which], middle, (seen[which] - middle) / statistics.pstdev(others), sum(1 for other in others if other >= seen[which]) / deals)
    return out


def rank(scores: dict[str, dict], which: str) -> str:
    order = sorted((score[which][2] for score in scores.values()), reverse=True)
    return f"{order.index(scores[LEAF][which][2]) + 1}. z {len(order)}"


def full_lines(lines: list[tuple[Line, bool]]) -> list[Line]:
    middle = statistics.median(width(line) for line, _ in lines)
    return [line for line, closes in lines if not closes and width(line) >= FULL * middle]


def filled(lines: list[Line], deals: int, dealer: random.Random) -> tuple[float, float, float, int, str]:
    """
    The spread of the count of words in the lines, the mean spread of the lines filled anew, the share of
    fillings with a spread as small, the count of lines and the least and the greatest count of words.
    """
    counts = [len(line) for line in lines]
    seen = statistics.pvariance(counts)
    widths = [width(line) for line in lines]
    words = [word for line in lines for word in line]
    dealt = []
    for _ in range(deals):
        dealer.shuffle(words)
        taken, place = [], 0
        for number, wide in enumerate(widths):
            count, has = 0, 0
            while place < len(words) and (number == len(widths) - 1 or has + len(words[place]) / 2 < wide):
                has += len(words[place])
                place += 1
                count += 1
            taken.append(count)
        dealt.append(statistics.pvariance(taken))
    return seen, statistics.fmean(dealt), sum(1 for other in dealt if other <= seen) / deals, len(lines), f"{min(counts)} až {max(counts)}"


def of_one_word(lines: list[Line], blocks: list[int], dealer: random.Random) -> str:
    if len(lines) != len(blocks):
        raise ValueError(f"{len(lines)} lines of the leaf, {len(blocks)} lines on the scan")

    pairs = [(alike_at_places(first, second), one == other) for first, second, one, other in zip(lines, lines[1:], blocks, blocks[1:])]
    values = [value for value, _ in pairs]
    marks = [mark for _, mark in pairs]
    seen = apart(values, marks)
    dealt = []
    for _ in range(DEALS_LEAF):
        dealer.shuffle(marks)
        dealt.append(apart(values, marks))
    marks = [mark for _, mark in pairs]
    inside = [value for value, mark in pairs if mark]
    across = [value for value, mark in pairs if not mark]
    return f"{len(inside)} | {len(across)} | {czech(statistics.fmean(inside), 3)} | {czech(statistics.fmean(across), 3)} | {czech(seen, 3)} | {czech(sum(1 for other in dealt if other >= seen) / len(dealt) * 100, 1)} %"


def apart(values: list[float], marks: list[bool]) -> float:
    return statistics.fmean(value for value, mark in zip(values, marks) if mark) - statistics.fmean(value for value, mark in zip(values, marks) if not mark)


def alike_at_places(first: Line, second: Line) -> float:
    return statistics.fmean(likeness(one, other) for one, other in zip(first, second))


def blocks_of_lines() -> list[int]:
    """
    For every line of the leaf the word of the first column it belongs to: a word has the signs from the
    one nearest to it down to the next word, and a line goes with the sign it pairs off with in height
    (f66r_figure.paired_off); a line with no sign goes with the line above it.
    """
    rows = leaf.read_rows()
    signs = rows["znak"]
    firsts = [min(range(len(signs)), key=lambda place: abs(signs[place].middle - word.middle)) for word in rows["slovo"]]
    blocks: list[int] = []
    for sign, line in leaf.paired_off(rows):
        if line is None:
            continue

        blocks.append(max((word for word, first in enumerate(firsts) if first <= sign), default=0) if sign is not None else blocks[-1])
    return blocks


def width(line: Line) -> int:
    return sum(len(word) for word in line)


@functools.lru_cache(maxsize=None)
def likeness(first: Word, second: Word) -> float:
    if first == second:
        return 1.0

    previous = list(range(len(second) + 1))
    for row, glyph in enumerate(first, 1):
        current = [row]
        for column, other in enumerate(second, 1):
            current.append(min(previous[column] + 1, current[-1] + 1, previous[column - 1] + (glyph != other)))
        previous = current
    return 1 - previous[-1] / max(len(first), len(second))


if __name__ == "__main__":
    main()
