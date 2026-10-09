"""
How much do the finder's controls made of rows of the book gain from leaving out only the first page of a piece?

Question   wheel_kind.Shelf.units_read leaves one page out of the counts of the book ("a control made of the rows
           of a page"). The controls of b_not_words.py (the pieces with planted words that are no words, and
           the same pieces with nothing replaced) and the shuffled pieces of c_kind.py, d_contrasts.py and
           f_position.py are made of 65 consecutive rows, which run over several pages, and are read with
           the first page of the piece left out. A word that was not replaced and stands on a later page of
           the piece then counts itself: it "stands elsewhere" although it may stand nowhere else, and its
           pairs of glyphs are in the model that reads it.
Measure    Text as written, pieces of 65 consecutive rows of L4, C4, L1 and P1 (PIECES a class). The three
           measures of b_not_words.py of the same piece read as a true piece (rows_read: every word without
           its own page, the model without all pages of the piece) and read as her control with nothing
           replaced (read_words: the first page of the piece left out). The median of each, the median of
           the difference, and the share of control pieces that reach the measure of the wheel, both ways.
Known      None; this measures a difference between two ways of counting the same piece.
answer
Null       A piece that lies on one page has no difference.
Merged     Nothing.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o13_first_page.py > <this folder>/o13_first_page_run.txt
"""

from __future__ import annotations

import numpy as np
import wheel_kind as wk
import b_not_words as nw

SEED = 9102113
PIECES = 200
BASES = ("L4", "C4", "L1", "P1")


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()["wheel"]
    size = sum(map(len, runs))
    shape = [len(run) for run in runs]
    shelf = wk.Shelf("written")
    wheel = nw.measured(shelf.units_read("wheel", wk.in_form(runs, "written"), wk.SEVEN))
    print(f"pieces of {size} consecutive rows, text as written; the wheel: " + ", ".join(f"{measure} {value:.3f}" for measure, value in wheel.items()))
    for base in BASES:
        stream = shelf.streams[base]
        true, control, pages = [], [], []
        for start in stream.starts(size, PIECES, rng):
            rows = [shelf.book.rows[at] for at in stream.rows[start : start + size]]
            words = [wk.glyphs(row.written) for row in rows if "?" not in row.written]
            true.append(nw.measured(shelf.rows_read(base, int(start), size, wk.SEVEN)))
            control.append(nw.measured(nw.read_words(words, shelf, shape, int(shelf.book.page_of[stream.rows[start]]))))
            pages.append(len({row.page for row in rows}))
        print(f"\n{base}: {len(true)} pieces, pages of a piece median {np.median(pages):.0f}")
        for measure in nw.MEASURES:
            mine = np.array([piece[measure] for piece in true])
            hers = np.array([piece[measure] for piece in control])
            print(f"  {measure:<9} read as a true piece {np.median(mine):.3f}, as her control with nothing replaced {np.median(hers):.3f}; difference median {np.median(hers - mine):+.3f}, largest {np.max(hers - mine):+.3f}; pieces that reach the wheel: true {np.mean(mine >= wheel[measure]):.1%}, control {np.mean(hers >= wheel[measure]):.1%}")


if __name__ == "__main__":
    main()
