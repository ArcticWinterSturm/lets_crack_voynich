"""
The freedom of the table, tried on prose: what can a table of the proposal's shape do to a text?

The proposal's table has two entries: one letter dropped at the start of a word (q) and one letter read as
another (t as k). Question: among all tables of that shape, where does the proposal's stand on the book, and
what is the most such a table makes of a prose text of the four languages of the proposal?

Measure: for every table (no letter or one letter dropped at the start; no letter or one letter read as
another, only letters that stand first or second in at least FLOOR of the words) the number of places where
seven of nine words in a row begin with the same two letters. The book: text of paragraphs as written, letters
of the transliteration, windows inside a page. Prose: the first as many words as the book has.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
import corpus
from starts import NEEDED
from starts import WINDOW
from starts import places
from lm_gain import read_text
from collections import Counter

PROSE = (
    "latin_michael_scot_liber_introductorius",
    "latin_kempis_imitatio_christi",
    "italian_sacchetti_trecentonovelle",
    "italian_matteo_villani_cronica_vol1",
    "enhg_rationale_divinorum_officiorum",
    "enhg_buch_von_troja",
    "oldczech_kazani_dzikovska",
    "oldczech_kronika_trojanska",
)
FLOOR = 0.005
SHOWN = 6


def main() -> None:
    words, pages = book()
    inside = pages[: len(words) - WINDOW + 1] == pages[WINDOW - 1 :]
    print(f"=== the book: {len(words)} words of paragraph text as written, windows inside a page")
    found = try_tables(words, inside)
    show(found, ("q", "t", "k"))
    print()

    for name in PROSE:
        text = read_text(name)[: len(words)]
        print(f"=== {name}: the first {len(text)} words")
        show(try_tables(text, numpy.ones(len(text) - WINDOW + 1, dtype=bool)), None)
        print()


def book() -> tuple[list[str], numpy.ndarray]:
    words, pages = [], []
    known: dict[str, int] = {}
    for token in corpus.tokens():
        if token.kind == "P":
            words.append(token.written)
            pages.append(known.setdefault(token.page, len(known)))

    return words, numpy.array(pages)


def try_tables(words: list[str], inside: numpy.ndarray) -> dict[tuple[str, str, str], int]:
    """
    Places for every table (dropped, read, as); "" stands for no entry.
    """
    letters = sorted({letter for word in words for letter in word[:3]})
    code = {letter: number + 1 for number, letter in enumerate(letters)}
    first, second, third = (numpy.array([code[word[k]] if len(word) > k else 0 for word in words]) for k in range(3))

    common = common_letters(words)
    found: dict[tuple[str, str, str], int] = {}
    for dropped in [""] + letters:
        cut = first == code.get(dropped, -1)
        one = numpy.where(cut, second, first)
        two = numpy.where(cut, third, second)
        for read in [""] + common:
            for read_as in common if read else [""]:
                if read and read == read_as:
                    continue
                found[dropped, read, read_as] = count_places(one, two, code.get(read, -1), code.get(read_as, -1), inside)

    return found


def common_letters(words: list[str]) -> list[str]:
    counted = Counter(letter for word in words for letter in word[:2])
    return sorted(letter for letter, count in counted.items() if count >= FLOOR * len(words))


def count_places(one: numpy.ndarray, two: numpy.ndarray, read: int, read_as: int, inside: numpy.ndarray) -> int:
    one = numpy.where(one == read, read_as, one)
    two = numpy.where(two == read, read_as, two)
    ids = one * 1000 + two
    without_start = numpy.flatnonzero(two == 0)
    ids[without_start] = -1 - without_start

    count = len(ids) - WINDOW + 1
    hit = numpy.zeros(count, dtype=bool)
    for anchor in range(WINDOW - NEEDED + 1):
        same = numpy.zeros(count, dtype=numpy.int8)
        for other in range(WINDOW):
            same += ids[other : other + count] == ids[anchor : anchor + count]
        hit |= same >= NEEDED

    return len(places(hit & inside))


def show(found: dict[tuple[str, str, str], int], proposal: tuple[str, str, str] | None) -> None:
    values = sorted(found.values())
    print(f"  {len(found)} tables; as written: {found['', '', '']} places; median table {values[len(values) // 2]}, nine tables in ten at most {values[int(0.9 * len(values))]}, the best {values[-1]}")
    best = sorted(found.items(), key=lambda pair: -pair[1])[:SHOWN]
    print("  the best: " + "; ".join(f"{named(table)}: {count}" for table, count in best))
    if proposal is not None:
        mine = found[proposal]
        better = sum(1 for value in found.values() if value > mine)
        print(f"  the proposal's table ({named(proposal)}): {mine} places; tables with more: {better}")


def named(table: tuple[str, str, str]) -> str:
    dropped, read, read_as = table
    parts = [f"{dropped} dropped" if dropped else "nothing dropped", f"{read} as {read_as}" if read else "nothing read as another"]
    return ", ".join(parts)


if __name__ == "__main__":
    main()
