"""
The same readings on the words of the wheel of f57v as the transliteration divides them, not as we read them.

Question  Our reading of the wheel joined and divided its words also by whether a form stands elsewhere in the
          book (remotefox_analyza_kola.md), which could by itself make the wheel look like words of the
          book. Do the measures of b_not_words.py and the readers of c_kind.py say the same of the wheel
          when its words are those of the transliteration?
Measure   Text as written. The words of f57v in the table of the corpus, every locus but the row of
          seventeen (locus 3), of two glyphs and more, without the unreadable ones; nothing of our reading
          (sal and y apart, dy and das apart, s and aiin apart, vs, ar, yf and vo as words, otodarag,
          ara?arar left out as unreadable). The three measures of b_not_words.py, and the four readers of
          c_kind.py among the seven classes with the test of every other class (the share of its true
          pieces that lie as far towards the told class as the wheel).
Control   The pieces of the book of the same size, read with their pages left out, as in c_kind.py.
Null      None of its own; the nulls are those of c_kind.py and b_not_words.py.
Merged    Nothing.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/i_transliteration.py > <this folder>/i_transliteration_run.txt
"""

from __future__ import annotations

import corpus
import numpy as np
import wheel_kind as wk
import b_not_words as nw

SEED = 9102033
PIECES = 300
LOW = 0.025
ROW_OF_SEVENTEEN = "3"


def main() -> None:
    rng = np.random.default_rng(SEED)
    words = [wk.glyphs(row.written) for row in corpus.tokens() if row.page == wk.WHEEL and row.locus != ROW_OF_SEVENTEEN and "?" not in row.written]
    words = [word for word in words if len(word) > 1]
    ours = [word for run in wk.wheel_runs()["wheel"] for word in run]
    print(f"words of the wheel as the transliteration divides them: {len(words)} ({len(set(words))} different): " + " ".join("".join(word) for word in words))
    print(f"not in our reading: {' '.join(sorted({''.join(word) for word in words} - {''.join(word) for word in ours}))}; only in our reading: {' '.join(sorted({''.join(word) for word in ours} - {''.join(word) for word in words}))}")

    shelf = wk.Shelf("written")
    size = len(words)
    known = {name: [shelf.rows_read(name, int(start), size, wk.SEVEN) for start in shelf.streams[name].starts(size, PIECES, rng)] for name in wk.TRAINED}
    for label, mine in (("as the transliteration divides them", words), ("as we read them", ours)):
        wheel = shelf.units_read("wheel", mine, wk.SEVEN)
        measured = nw.measured(wheel)
        print(f"\nthe wheel {label}: {wheel.units} units")
        for measure, value in measured.items():
            print(f"  {measure:<9} {value:.3f}; true pieces of {size} words at or under it: " + ", ".join(f"{name} {np.mean([nw.measured(piece)[measure] <= value for piece in pieces]):.1%}" for name, pieces in known.items()))
        for reader in wk.READERS:
            told = wheel.told(reader)
            tests = []
            for other in sorted((name for name in wk.TRAINED if name != told), key=lambda name: wheel.ahead(reader, told, name)):
                ahead = wheel.ahead(reader, told, other)
                tests.append(f"{other} {ahead:.3f} ({np.mean([piece.ahead(reader, told, other) >= ahead for piece in known[other]]):.1%})")
            print(f"  reader {reader:<11}: told {told}; ahead of every other class in bits a unit (true pieces of that class this far or farther): " + ", ".join(tests))


if __name__ == "__main__":
    main()
