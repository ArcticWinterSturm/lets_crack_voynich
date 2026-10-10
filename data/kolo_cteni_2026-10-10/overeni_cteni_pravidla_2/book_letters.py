"""
Two additions to book.py, text of paragraphs as written, the proposal's table.

1. The same count with a sign taken as a letter of the transliteration (ch is c and h), with the null "words of
   the page dealt anew": freedom.py counts by letters, book.py by glyphs, so both need their null.
2. What stands in the places of the book: for every place how many words are alike and how many different
   words those are (a row of numerals of the period has seven different of seven, a refrain one to three of
   seven: period_run.txt), and by kind of page.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
from book import DEALS
from book import spread
from starts import NEEDED
from starts import WINDOW
from starts import places
from starts import ids_of
from book import SECTIONS
from book import read_text
from starts import PROPOSAL
from starts import starts_of
from book import deal_inside
from collections import Counter
from starts import alike_in_windows

SEED = 91


def main() -> None:
    text = read_text((), "P")
    rng = numpy.random.default_rng(SEED)
    for unit in ("glyph", "eva"):
        starts = starts_of(text.words, PROPOSAL, unit)
        ids = ids_of(starts)
        hits = (alike_in_windows(ids) >= NEEDED) & text.inside_page
        dealt_windows, dealt_places = [], []
        for _ in range(DEALS):
            dealt = (alike_in_windows(deal_inside(ids, text.page_group, rng)) >= NEEDED) & text.inside_page
            dealt_windows.append(int(dealt.sum()))
            dealt_places.append(len(places(dealt)))
        start, count = Counter(s for s in starts if s is not None).most_common(1)[0]
        print(f"=== sign = {unit}: commonest start {start.replace('.', '')} {100 * count / len(starts):.1f} %; windows that hit {int(hits.sum())}, places {len(places(hits))}")
        print(f"    words of the page dealt anew, {DEALS} deals: windows {spread(dealt_windows)}; places {spread(dealt_places)}")
    print()

    starts = starts_of(text.words, PROPOSAL)
    hits = (alike_in_windows(ids_of(starts)) >= NEEDED) & text.inside_page
    profile: Counter = Counter()
    by_kind: Counter = Counter()
    print("=== the places of the book (sign = glyph): alike / different words among them")
    for place in places(hits):
        window = starts[place : place + WINDOW]
        start, alike = Counter(s for s in window if s is not None).most_common(1)[0]
        under_table = [read_under_table(text.words[place + k]) for k in range(WINDOW) if window[k] == start]
        different = len(set(under_table))
        profile[alike, different] += 1
        by_kind[SECTIONS.get(text.section[place], text.section[place])] += 1
        print(f"  {text.page[place]:<7} {SECTIONS.get(text.section[place], text.section[place]):<9} hand {text.hand[place]} {alike}/{different}: " + " ".join(text.words[place : place + WINDOW]))
    print("  alike/different: " + ", ".join(f"{a}/{d}: {n}" for (a, d), n in sorted(profile.items())))
    print("  by kind of page: " + ", ".join(f"{kind} {n}" for kind, n in by_kind.most_common()))
    whole = sum(n for (a, d), n in profile.items() if a == d)
    print(f"  places where all the alike words are different words: {whole} of {sum(profile.values())}")


def read_under_table(word: str) -> str:
    return (word[1:] if word.startswith("q") else word).replace("t", "k")


if __name__ == "__main__":
    main()
