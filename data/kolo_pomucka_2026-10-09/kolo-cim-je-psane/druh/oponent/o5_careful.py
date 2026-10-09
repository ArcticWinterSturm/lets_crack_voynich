"""
Does the careful cut of the corpus depend on f57v only through the piece d, as the finder says?

Question   Her side finding: the piece d of the careful cut (a d cut off the end of a word) exists only thanks
           to the single d written as marks on the wheel, and "because of it 119 rows of the 38 540 outside
           f57v are cut otherwise". unglued.Cutter learns from the loci of f57v twice: which pieces it may
           cut off (how often a piece stands apart) and the counts of the words (a cut needs the rest to stand
           REST_FLOOR times, and the best cut is chosen by counts). Her print shows vor stored as 'v o r',
           which is no d.
Measure    The stored column careful_stem of every readable row outside f57v against four cutters:
           A  words and pieces learned without f57v (hers);
           B  words and pieces learned with f57v (as corpus.build): must give the stored column;
           C  words with f57v, pieces without it (only the piece is taken away);
           D  words without f57v, pieces with it (only the counts of words are taken away).
           And where on f57v the piece d and its rest stand apart: the neighbours (rest, d) that the loci of
           f57v add to the count "apart".
Control    B gives 0 rows other than stored.
Null       None; this is a count, not a test.
Merged     Nothing.
Prediction In the notes (oponent/poznamky.txt, O9), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o5_careful.py > <this folder>/o5_careful_run.txt
"""

from __future__ import annotations

import corpus
import unglued
import wheel_kind as wk
from collections import Counter

SHOWN = 40
PIECE = ("tail", ("d",))


def main() -> None:
    source = unglued.read_source()
    on_wheel = [locus for locus in source if isinstance(locus, unglued.Locus) and locus.tag.startswith(f"<{wk.WHEEL}.")]
    with_wheel = unglued.Cutter(unglued.standing_lines(source))
    without = unglued.Cutter(unglued.standing_lines([locus for locus in source if locus not in on_wheel]))
    cutters = {
        "A words and pieces without f57v": without,
        "B words and pieces with f57v": with_wheel,
        "C words with f57v, pieces without": unglued.Cutter(unglued.standing_lines(source), pieces=without.pieces),
        "D words without f57v, pieces with": unglued.Cutter(unglued.standing_lines([locus for locus in source if locus not in on_wheel]), pieces=with_wheel.pieces),
    }
    print(f"loci of f57v: {len(on_wheel)}; pieces of the careful cut with f57v {len(with_wheel.pieces)}, without {len(without.pieces)}; only with: {sorted(with_wheel.pieces - without.pieces)}, only without: {sorted(without.pieces - with_wheel.pieces)}")
    print(f"the piece {PIECE}: glued / apart with f57v {with_wheel.met.get(PIECE)}, without {without.met.get(PIECE)}; taken from {unglued.APART:.0%} apart")

    rows = [row for row in corpus.tokens() if row.page != wk.WHEEL and row.noise != "unreadable"]
    other = {}
    for label, cutter in cutters.items():
        other[label] = {at: mine for at, row in enumerate(rows) if (mine := " ".join("".join(part) for part in cutter.careful(wk.glyphs(row.stem)))) != row.careful_stem}
        print(f"{label}: rows other than stored {len(other[label])} of {len(rows)}")

    hers, piece_only, words_only = (other[label] for label in ("A words and pieces without f57v", "C words with f57v, pieces without", "D words without f57v, pieces with"))
    print(f"\nof the {len(hers)} rows of A: other also in C (the piece alone does it) {len(set(hers) & set(piece_only))}; other also in D (the counts of words alone do it) {len(set(hers) & set(words_only))}; in both {len(set(hers) & set(piece_only) & set(words_only))}; in neither {len(set(hers) - set(piece_only) - set(words_only))}")
    with_d = [at for at in hers if "d" in rows[at].careful_stem.split()]
    print(f"rows of A whose stored cut holds a piece d standing alone: {len(with_d)}; without one: {len(hers) - len(with_d)}")
    print("rows of A whose stored cut holds no piece d: " + ", ".join(f"{rows[at].page}.{rows[at].locus} {rows[at].stem}: stored {rows[at].careful_stem!r}, without f57v {hers[at]!r}" for at in list(hers)[: 10 * SHOWN] if at not in with_d))
    print("rows of D (only the counts of words differ): " + ", ".join(f"{rows[at].page}.{rows[at].locus} {rows[at].stem}: stored {rows[at].careful_stem!r}, here {mine!r}" for at, mine in list(words_only.items())[:SHOWN]))

    told_meetings(with_wheel, source, on_wheel)


def told_meetings(cutter: unglued.Cutter, source: list, on_wheel: list) -> None:
    """
    Where the rest of a word and the piece d stand apart as neighbours, on f57v and elsewhere.
    """
    wheel = Counter(pair for locus in on_wheel for line in [[unglued.glyphs(word) for word in locus.words if "?" not in word]] for pair in zip(line, line[1:]))
    rest_of_book = Counter(pair for locus in source if isinstance(locus, unglued.Locus) and locus not in on_wheel for line in [[unglued.glyphs(word) for word in locus.words if "?" not in word]] for pair in zip(line, line[1:]))
    print(f"\nthe piece d at the end: words outside the pattern that end in d with a rest that stands {cutter.rest_floor} times and more, and the neighbours (rest, d) that stand apart")
    apart_wheel, apart_book, glued = 0, 0, 0
    for word, count in sorted(cutter.counts.items(), key=lambda item: -item[1]):
        if unglued.fits(word) or word[-1] != "d" or len(word) < 2:
            continue

        rest = word[:-1]
        if cutter.counts[("d",)] < cutter.piece_floor or cutter.counts[rest] < cutter.rest_floor:
            continue

        glued += count
        apart_wheel += wheel[rest, ("d",)]
        apart_book += rest_of_book[rest, ("d",)]
        if wheel[rest, ("d",)] or rest_of_book[rest, ("d",)]:
            print(f"  {''.join(word)} ({count} times as one word): {''.join(rest)} and d apart on f57v {wheel[rest, ('d',)]} times, elsewhere {rest_of_book[rest, ('d',)]} times")
    print(f"  glued {glued}; apart on f57v {apart_wheel}, elsewhere {apart_book}; share apart with f57v {(apart_wheel + apart_book) / (glued + apart_wheel + apart_book):.1%}, without it (the counts of words still with f57v) {apart_book / (glued + apart_book):.1%}")
    for locus in on_wheel:
        line = [word for word in locus.words if "?" not in word]
        found = [f"{a} d" for a, b in zip(line, line[1:]) if b == "d"]
        if found:
            print(f"  {locus.tag.strip()}: d after {', '.join(found)}")


if __name__ == "__main__":
    main()
