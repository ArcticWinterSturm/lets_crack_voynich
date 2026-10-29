"""
The bars of the three leaf lines on the book: seven of nine (f66r.51), six of eight (f66r.54), five of nine
(f66r.68), and eight of nine for comparison.

Text of paragraphs as written, the proposal's table, windows inside a page. Null: the words of every page dealt
anew among its places, DEALS deals. For every bar the real windows and places and what the deals give.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
from book import spread
from starts import places
from starts import ids_of
from book import read_text
from starts import PROPOSAL
from starts import starts_of
from book import deal_inside
from starts import alike_in_windows

BARS = ((9, 8), (9, 7), (8, 6), (9, 6), (9, 5))
DEALS = 200
SEED = 68


def main() -> None:
    text = read_text((), "P")
    rng = numpy.random.default_rng(SEED)
    ids = ids_of(starts_of(text.words, PROPOSAL))
    pages = text.page_group
    dealt_ids = [deal_inside(ids, pages, rng) for _ in range(DEALS)]
    for window, needed in BARS:
        inside = pages[: len(ids) - window + 1] == pages[window - 1 :]
        real = (alike_in_windows(ids, window) >= needed) & inside
        dealt_windows, dealt_places = [], []
        for dealt in dealt_ids:
            hits = (alike_in_windows(dealt, window) >= needed) & inside
            dealt_windows.append(int(hits.sum()))
            dealt_places.append(len(places(hits, window)))
        print(
            f"{needed} of {window}: real {int(real.sum())} windows of {int(inside.sum())}, {len(places(real, window))} places | "
            f"dealt anew: windows {spread(dealt_windows)}; places {spread(dealt_places)}"
        )


if __name__ == "__main__":
    main()
