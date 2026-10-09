"""
Two checks of the readings of the words of the wheel of f57v (b_not_words.py, e_rates.py, f_position.py).

Question  (1) The share of units that stand elsewhere leaves out the page a unit stands on. A piece of labels
          runs over several pages, the wheel is one page: is the wheel still where it was when a unit of a
          piece of the book must stand outside every page of its piece? (2) A third of the words of the
          wheel begin with d, s or y, the glyphs that stand in front of the first word of a line. Are they
          common words with such a glyph in front, as the first words of lines are? (3) In the loose form
          (a word cut in two at most) half of the units of the centre stay outside the pattern
          (b_not_words.py). Are the inscriptions of the centre chains of three and more words, and how
          often does the book write such chains as one word?
Measure   (1) Text as written. For pieces of consecutive rows of a class, of the size of every part of the
          wheel: the share of units that stand in the book outside the pages of the piece (strict), beside
          the share outside their own page (as measured); the median and the range LOW to 1 - LOW.
          (2) The rule of the layer letters of the corpus (corpus.enriched, corpus.letter_of), learned as
          corpus.build learns it, on the text of paragraphs: a glyph is taken off a word when it is one of
          the glyphs of the start of a line and the rest of the word stands inside lines REST_FLOOR times
          and more and RATIO times as often as the whole word. The share of words the rule fires on.
          (3) The cut into standing words (corpus, column standing_stem; for the wheel the same rule
          learned without f57v): the share of written words that are cut into CHAIN words and more.
Known     (2) The first words of lines (the rule is made for them), against the second words, the words
answer    inside lines, the last words, the labels, the words of circles and of rays.
Null      (2) The same shares in pieces of the size of the wheel (65 words): the range LOW to 1 - LOW.
          (3) The shares of the classes of the book, and their range in pieces of the size of every part.
Merged    Nothing.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/h_check.py > <this folder>/h_check_run.txt
"""

from __future__ import annotations

import corpus
import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102032
PIECES = 300
LOW = 0.025
SHOWN = ("P1", "L1", "L4", "C4", "R4")
CHAINED = ("P1", "P2", "P3", "L1", "L2", "L4", "C4", "R4")
CHAIN = 3


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()
    strict_elsewhere(runs, rng)
    letters_in_front(runs, rng)
    chains(runs, rng)


def strict_elsewhere(runs: dict[str, list[list[wk.Word]]], rng: np.random.Generator) -> None:
    shelf = wk.Shelf("written")
    found = shelf.book
    print(f"(1) units that stand elsewhere, text as written: outside their own page (as measured) / outside every page of their piece (strict); median ({LOW:.1%} - {1 - LOW:.1%})")
    for part in wk.PARTS:
        words = [word for run in runs[part] for word in run]
        size = len(words)
        wheel = np.mean([found.elsewhere(word, None) > 0 for word in words])
        print(f"  size {size} (the {part}): the {part} {wheel:.3f}")
        for name in SHOWN:
            stream = shelf.streams[name]
            measured, strict, spans = [], [], []
            for start in stream.starts(size, PIECES, rng):
                rows = stream.rows[start : start + size]
                pages = {int(found.page_of[at]) for at in rows}
                units = [(unit, int(found.page_of[at])) for at in rows for unit in found.units[at]]
                measured.append(np.mean([found.elsewhere(unit, page) > 0 for unit, page in units]))
                strict.append(np.mean([found.total[unit] - sum(found.on_page[page][unit] for page in pages) > 0 for unit, _ in units]))
                spans.append(len(pages))
            print(f"    {name}: as measured {ranged(measured)}; strict {ranged(strict)}; pieces at or under the {part}: {np.mean(np.array(measured) <= wheel):.1%} / {np.mean(np.array(strict) <= wheel):.1%}; pages of a piece, median {np.median(spans):.0f}")


def letters_in_front(runs: dict[str, list[list[wk.Word]]], rng: np.random.Generator) -> None:
    rows = [row for row in corpus.tokens() if row.page != wk.WHEEL]
    text = [row for row in rows if row.kind == "P" and row.noise == "-" and row.length > 1]
    inside = Counter(row.written for row in text if row.place > 1)
    firsts = Counter(corpus.first_glyph(row.written) for row in text if row.place > 1)
    glyphs = corpus.enriched([row.written for row in text if row.place == 1 and not row.opens], firsts)
    print(f"\n(2) the rule of the letters of the corpus: glyphs of the start of a line {' '.join(sorted(glyphs))}; taken off when the rest stands inside lines {corpus.REST_FLOOR} times and more and {corpus.RATIO} times as often as the whole word")
    groups = {
        "first words of lines (not of paragraphs)": [row.written for row in text if row.place == 1 and not row.opens],
        "second words of lines": [row.written for row in text if row.place == 2],
        "words inside lines": [row.written for row in text if 1 < row.place < row.length],
        "last words of lines": [row.written for row in text if row.place == row.length],
        "labels": [row.written for row in rows if row.kind == "L" and row.noise == "-"],
        "words of circles": [row.written for row in rows if row.kind == "C" and row.noise == "-"],
        "words of rays": [row.written for row in rows if row.kind == "R" and row.noise == "-"],
    }
    size = sum(map(len, runs["wheel"]))
    for label, words in groups.items():
        fired = np.array([corpus.letter_of(word, glyphs, inside) is not None for word in words])
        begins = np.array([corpus.first_glyph(word) in glyphs for word in words])
        starts = rng.integers(0, len(words) - size, PIECES)
        pieces = [fired[start : start + size].mean() for start in starts]
        print(f"  {label:<42}{len(words):>6} words; begin with such a glyph {begins.mean():.1%}; the rule fires on {fired.mean():.1%}; in pieces of {size} words {ranged(pieces)}")

    print("  the wheel:")
    for part in wk.PARTS:
        words = ["".join(word) for run in runs[part] for word in run]
        taken = [(word, glyph) for word in words if (glyph := corpus.letter_of(word, glyphs, inside))]
        begins = sum(corpus.first_glyph(word) in glyphs for word in words)
        print(f"    {part:<8}{len(words):>3} words; begin with such a glyph {begins} ({begins / len(words):.1%}); the rule fires on {len(taken)} ({len(taken) / len(words):.1%}): " + ", ".join(f"{word} -> {word[len(glyph) :]} ({inside[word[len(glyph) :]]} inside lines, the whole word {inside[word]})" for word, glyph in taken))
    words = ["".join(word) for run in runs["wheel"] for word in run]
    print("    the words of the wheel that begin with such a glyph, with the count of the rest and of the whole word inside lines: " + ", ".join(f"{word} {inside[word[len(corpus.first_glyph(word)) :]]}/{inside[word]}" for word in dict.fromkeys(words) if corpus.first_glyph(word) in glyphs))


def chains(runs: dict[str, list[list[wk.Word]]], rng: np.random.Generator) -> None:
    found = wk.rules()
    rows = [row for row in corpus.tokens() if row.page != wk.WHEEL and row.noise == "-"]
    print(f"\n(3) written words cut into {CHAIN} standing words and more")
    long = {name: np.array([len(row.standing_stem.split()) >= CHAIN for row in rows if wk.class_of(row) == name]) for name in CHAINED}
    print("  the book: " + ", ".join(f"{name} {mine.mean():.1%} of {len(mine)}" for name, mine in long.items()))
    for part in wk.PARTS:
        words = [word for run in runs[part] for word in run]
        cut = [wk.standing(word, found) for word in words]
        mine = [parts for parts in cut if len(parts) >= CHAIN]
        size = len(words)
        print(f"  the {part}: {len(mine)} of {size} ({len(mine) / size:.1%}): " + ", ".join(" ".join("".join(piece) for piece in parts) for parts in mine))
        print(f"    pieces of {size} written words, median (range) and the share of pieces with as many chains or more: " + "; ".join(f"{name} {ranged(pieces)} {np.mean(np.array(pieces) >= len(mine) / size):.1%}" for name, pieces in ((name, [flags[start : start + size].mean() for start in rng.integers(0, len(flags) - size, PIECES)]) for name, flags in long.items())))


def ranged(values: list[float]) -> str:
    return f"{np.median(values):.3f} ({np.percentile(values, 100 * LOW):.3f} - {np.percentile(values, 100 * (1 - LOW)):.3f})"


if __name__ == "__main__":
    main()
