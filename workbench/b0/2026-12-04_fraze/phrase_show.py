"""
The repeated runs of stems shown on the words: the ten most frequent repeated runs of three stems of language B with
EVERY place (page and line, the words as written, the adjustments one under the other), and the five longest runs of
stems of the book that stand in two lines or more with the words at every place. A description, no null and no
verdict; the measure is phrase_runs.py.

Word      (stem N4, prefix / runs of e / ending) by stem_common and edit_common; the first reading of a word.
Merged    what N4 merges (stem_common).

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_show.py
"""

from __future__ import annotations

import collections

import edit_common as edit
import stem_common as stems
import phrase_common as phrases
from box import sources
from analysis.stranka import bifolio_page_memory

LEVEL = "N4"
LENGTH = 3
TOP = 10
LONGEST = 5


def main() -> None:
    quire_of = {page: place.quire for page, place in bifolio_page_memory.bind().items()}
    language_b = sources.pages(language="B")
    book = sources.pages()
    print(sources.banner(language_b, book))
    frequent_runs(phrases.unit_of(edit.manuscript_corpus("B", language_b), LEVEL, quire_of))
    longest_runs(phrases.unit_of(edit.manuscript_corpus("book", book), LEVEL, quire_of))


def frequent_runs(unit: phrases.Unit) -> None:
    runs = phrases.runs_of(unit, LENGTH)
    on_pages = collections.Counter()
    for number, page in {(int(run), int(unit.page[start])) for run, start in zip(runs.run, runs.start)}:
        on_pages[number] += 1
    places = collections.Counter(int(run) for run in runs.run if on_pages[int(run)] > 1)
    print(
        f"\nTHE {TOP} MOST FREQUENT REPEATED RUNS OF {LENGTH} STEMS, language B (all hands, {len(unit.stem)} words),"
        f" stem {LEVEL}; runs on two pages or more, runs all of single-adjustment stems left out. Adjustment ="
        " prefix/runs of e/ending."
    )
    for rank, (number, count) in enumerate(sorted(places.items(), key=lambda pair: (-pair[1], pair[0]))[:TOP], 1):
        starts = [int(start) for start in runs.start[runs.run == number]]
        one = runs.chosen(runs.run == number)
        agree = phrases.agreement(unit, one)[phrases.SCOPES.index(phrases.MAIN_SCOPE), 0]
        pairs = phrases.scope_pairs(one)[phrases.MAIN_SCOPE]
        written = collections.Counter(tuple(unit.tokens[at].written for at in span(start, LENGTH)) for start in starts)
        print(
            f"\n{rank}. stems {stems_text(unit, starts[0], LENGTH)}: {count} places on {on_pages[number]} pages;"
            f" {len(written)} different ways written, the most frequent {' '.join(written.most_common(1)[0][0])}"
            f" {written.most_common(1)[0][1]} times; over {pairs} pairs of places on different pages the same"
            f" adjustment at {agree[0]:.3f} of the positions, the whole run the same at {agree[1]:.3f} of the pairs"
        )
        for start in starts:
            print(place_line(unit, start, LENGTH))


def longest_runs(unit: phrases.Unit) -> None:
    print(
        f"\nTHE {LONGEST} LONGEST RUNS OF STEMS OF THE BOOK THAT STAND IN TWO LINES OR MORE (all pages of paragraph"
        f" text, {len(unit.stem)} words; stem {LEVEL}; any length; a run inside a longer one already shown is left out)"
    )
    for rank, (length, starts) in enumerate(phrases.longest_repeats(unit, LONGEST), 1):
        print(f"\n{rank}. {length} stems: {stems_text(unit, starts[0], length)}; {len(starts)} places")
        for start in starts:
            print(place_line(unit, start, length))


def span(start: int, length: int) -> range:
    return range(start, start + length)


def stems_text(unit: phrases.Unit, start: int, length: int) -> str:
    return " | ".join("`" + " ".join(stems.stem(unit.tokens[at].units, LEVEL)) + "`" for at in span(start, length))


def place_line(unit: phrases.Unit, start: int, length: int) -> str:
    tokens = [unit.tokens[at] for at in span(start, length)]
    words = " ".join(f"{token.written:<12}" for token in tokens)
    parts = " ".join(f"{'/'.join(token.parts):<12}" for token in tokens)
    return f"   {tokens[0].locus:<10} word {tokens[0].place + 1:>2} of {tokens[0].length:<2}  {words} |  {parts}"


if __name__ == "__main__":
    main()
