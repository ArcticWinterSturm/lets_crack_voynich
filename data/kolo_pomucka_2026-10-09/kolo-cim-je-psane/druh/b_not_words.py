"""
Are the words of the wheel of f57v words of the manuscript at all, or something written without its rules?

Question   RemoteFox, 9 Oct 2026: "maybe the words on the tool are not enciphered?" If the text of the book is
           the output of a cipher, words written beside it without the cipher would not be built as the
           words of the book are. Where do the words of the wheel lie between the words of the book and
           what is no word of the book?
Measures   Of a piece (as many written words as a part of the wheel has, in every form of the corpus):
           pattern   the share of its units that are one word of the pattern (unglued.fits);
           pairs     the mean log2 chance of a glyph after the glyph before it inside a unit, under the
                     pairs of the whole book without the pages of the piece (the start and the end of a
                     unit counted as glyphs);
           elsewhere the share of its units that stand elsewhere in the book (without their page, f57v).
No words   shuffled  the written words of a piece of the book with the glyphs shuffled inside every word;
           foreign   words of another language (LANGUAGES, the longest text of each in data/period), every
                     letter written by the glyph of the manuscript of the same rank of frequency;
           chain 1,  words drawn glyph by glyph from the chances of the book after one and after two
           chain 2   glyphs: built as the words of the book are, but not chosen from its vocabulary.
           All are laid into the runs of the part of the wheel and cut by the rules of the manuscript.
Known      Pieces of L4, C4 and P1 in which a share of the written words (SHARES) is replaced by shuffled
answer     or by foreign words: how often a measure falls under the lowest LOW of the same pieces with
           nothing replaced. This says how many words that are no words a piece of that size may hold
           before the measure sees it.
Null       The true pieces of every learned class against the alarm: a piece is called no words of the
           book when a measure lies under the lowest LOW of the true pieces of every learned class. No
           class may be called so in more than LOW.
Wheel      The three measures of every part; the share of the true pieces of every class that lie at or
           under the wheel; and, for the pieces with replaced words, the share that still reach the
           measure of the wheel (under LOW: the wheel cannot hold that many such words, if the rest of
           it is as that class).
Merged     Nothing in the units (wheel_kind.py). The glyphs of a foreign word are tuples and are not read
           again, so two letters never run into one glyph.
Prediction In the notes (poznamky.txt, P1), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/b_not_words.py > <this folder>/b_not_words_run.txt
"""

from __future__ import annotations

import bisect
import corpus
import numpy as np
import wheel_kind as wk
from pathlib import Path
from lm_gain import read_text
from collections import Counter
from collections import defaultdict

SEED = 9102028
PIECES = 300
CONTROLS = 30
PLANTED = 100
LOW = 0.025
SHARES = (0.1, 0.25, 0.5, 1.0)
BASES = ("L4", "C4", "P1")
LANGUAGES = ("latin", "italian", "enhg", "oldczech", "castilian", "me", "occitan", "hebrew", "arabic", "greekvern")
FOREIGN_WORDS = 20000
LONGEST = 12
MEASURES = ("pattern", "pairs", "elsewhere")


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()
    sizes = {part: sum(map(len, runs[part])) for part in wk.PARTS}
    written = wk.book("written")
    foreign = foreign_words(written)
    chains = {order: Chain([unit for row, units in zip(written.rows, written.units) if row.noise == "-" for unit in units], order) for order in (1, 2)}
    print(f"pieces of a learned class and size: {PIECES}; control pieces: shuffled {CONTROLS} of each learned class, foreign {CONTROLS} of each of {len(LANGUAGES)} languages, chain {CONTROLS * len(wk.TRAINED)} of each order; planted {PLANTED} of each base, kind and share")
    print("foreign words in the glyphs of the manuscript, the first ten of every text: " + "; ".join(f"{name}: {' '.join(''.join(word) for word in words[:10])}" for name, words in foreign.items()))
    print("chain 1: " + " ".join("".join(chains[1].word(rng)) for _ in range(20)))
    print("chain 2: " + " ".join("".join(chains[2].word(rng)) for _ in range(20)))
    summary = []
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        print(f"\n\n=== form {form} ===")
        for part, size in sizes.items():
            shape = [len(run) for run in runs[part]]
            print(f"\n--- size {size} written words (the {part}), form {form} ---")
            true = {name: [measured(shelf.rows_read(name, int(start), size, wk.SEVEN)) for start in shelf.streams[name].starts(size, PIECES, rng)] for name in wk.TRAINED}
            controls = {
                "shuffled": [measured(read_words([wk.shuffled(word, rng) for word in words], shelf, shape, page)) for name in wk.TRAINED for words, page in written_pieces(shelf, name, size, CONTROLS, rng)],
                "foreign": [measured(read_words(words[at : at + size], shelf, shape, None)) for words in foreign.values() for at in rng.integers(0, len(words) - size, CONTROLS)],
                "chain 1": [measured(read_words([chains[1].word(rng) for _ in range(size)], shelf, shape, None)) for _ in range(CONTROLS * len(wk.TRAINED))],
                "chain 2": [measured(read_words([chains[2].word(rng) for _ in range(size)], shelf, shape, None)) for _ in range(CONTROLS * len(wk.TRAINED))],
            }
            alarm = told_ranges(true, controls)
            planted = told_planted(shelf, size, shape, foreign, rng)
            summary.append(f"{form:<9}" + told_wheel(part, measured(shelf.units_read(part, wk.in_form(runs[part], form), wk.SEVEN)), true, alarm, planted))

    print(f"\n\n=== summary: the measures of the wheel; in brackets the lowest and the highest share of the true pieces of a learned class at or under it; 'no words' when under the lowest {LOW:.1%} of every class ===")
    print("\n".join(summary))


def measured(piece: wk.Reading) -> dict[str, float]:
    return {"pattern": piece.share("fits", "yes"), "pairs": piece.pair_bits, "elsewhere": 1 - piece.share("elsewhere", "0")}


def read_words(words: list[wk.Word], shelf: wk.Shelf, shape: list[int], page: int | None) -> wk.Reading:
    """
    Written words that are not rows of the table, laid into the runs of a part of the wheel and cut by the
    rules of the manuscript.
    """
    return shelf.units_read("control", wk.in_form(wk.as_runs(words, shape), shelf.form), wk.SEVEN, page)


def written_pieces(shelf: wk.Shelf, name: str, size: int, wanted: int, rng: np.random.Generator) -> list[tuple[list[wk.Word], int]]:
    """
    Pieces of consecutive rows of a class as their written words, with the first page of the piece.
    """
    stream = shelf.streams[name]
    out = []
    for start in stream.starts(size, wanted, rng):
        rows = [shelf.book.rows[at] for at in stream.rows[start : start + size]]
        out.append(([wk.glyphs(row.written) for row in rows if "?" not in row.written], int(shelf.book.page_of[stream.rows[start]])))
    return out


def told_ranges(true: dict[str, list[dict[str, float]]], controls: dict[str, list[dict[str, float]]]) -> dict[str, float]:
    """
    Prints the ranges of the measures and gives the alarm of every measure: the lowest of the classes'
    lowest LOW.
    """
    print(f"  the measures, {LOW:.1%} / median / {1 - LOW:.1%} of the pieces")
    print(f"    {'':<10}" + "".join(f"{measure:^26}" for measure in MEASURES))
    for name, pieces in {**true, **controls}.items():
        print(f"    {name:<10}" + "".join(f"{np.percentile([piece[measure] for piece in pieces], 100 * LOW):>8.3f}{np.median([piece[measure] for piece in pieces]):>8.3f}{np.percentile([piece[measure] for piece in pieces], 100 * (1 - LOW)):>8.3f}  " for measure in MEASURES) + f" {len(pieces)} pieces")
    alarm = {measure: min(np.percentile([piece[measure] for piece in pieces], 100 * LOW) for pieces in true.values()) for measure in MEASURES}
    print("  alarm (under the lowest {:.1%} of every learned class): ".format(LOW) + ", ".join(f"{measure} under {alarm[measure]:.3f}" for measure in MEASURES))
    print("  null, true pieces called no words of the book: " + "; ".join(f"{name} " + " / ".join(f"{np.mean([piece[measure] < alarm[measure] for piece in pieces]):.1%}" for measure in MEASURES) for name, pieces in true.items()))
    print("  no words, pieces called so (pattern / pairs / elsewhere / any): " + "; ".join(f"{name} " + " / ".join(f"{np.mean([piece[measure] < alarm[measure] for piece in pieces]):.0%}" for measure in MEASURES) + f" / {np.mean([any(piece[measure] < alarm[measure] for measure in MEASURES) for piece in pieces]):.0%}" for name, pieces in controls.items()))
    return alarm


def told_planted(shelf: wk.Shelf, size: int, shape: list[int], foreign: dict[str, list[wk.Word]], rng: np.random.Generator) -> dict[tuple[str, str, float], list[dict[str, float]]]:
    """
    Known answer: pieces of the base classes with a share of the written words replaced by what is no word;
    prints how often every measure falls under the lowest LOW of the same pieces with nothing replaced.
    """
    print(f"  known answer, a share of the written words replaced: pieces under the lowest {LOW:.1%} of the pieces with nothing replaced (pattern / pairs / elsewhere)")
    languages = list(foreign)
    out = {}
    for base in BASES:
        pieces = written_pieces(shelf, base, size, PLANTED, rng)
        plain = [measured(read_words(words, shelf, shape, page)) for words, page in pieces]
        floor = {measure: np.percentile([piece[measure] for piece in plain], 100 * LOW) for measure in MEASURES}
        out[base, "none", 0.0] = plain
        for kind in ("shuffled", "foreign"):
            told = []
            for share in SHARES:
                found = []
                for words, page in pieces:
                    taken = set(rng.choice(len(words), round(share * len(words)), replace=False).tolist())
                    other = foreign[languages[int(rng.integers(len(languages)))]]
                    at = int(rng.integers(0, len(other) - len(words)))
                    replaced = [(wk.shuffled(word, rng) if kind == "shuffled" else other[at + k]) if k in taken else word for k, word in enumerate(words)]
                    found.append(measured(read_words(replaced, shelf, shape, page)))
                out[base, kind, share] = found
                told.append(f"{share:.0%}: " + " / ".join(f"{np.mean([piece[measure] < floor[measure] for piece in found]):.0%}" for measure in MEASURES))
            print(f"    {base} with {kind:<8} words  " + ";  ".join(told))
    return out


def told_wheel(part: str, wheel: dict[str, float], true: dict[str, list[dict[str, float]]], alarm: dict[str, float], planted: dict[tuple[str, str, float], list[dict[str, float]]]) -> str:
    print(f"  THE {part.upper()}: " + ", ".join(f"{measure} {wheel[measure]:.3f}" for measure in MEASURES) + "; called no words of the book: " + ", ".join(f"{measure} {'YES' if wheel[measure] < alarm[measure] else 'no'}" for measure in MEASURES))
    line = []
    for measure in MEASURES:
        under = {name: float(np.mean([piece[measure] <= wheel[measure] for piece in pieces])) for name, pieces in true.items()}
        print(f"    {measure:<9} true pieces at or under the wheel: " + ", ".join(f"{name} {share:.1%}" for name, share in under.items()))
        line.append(f"{measure} {wheel[measure]:.3f} [{min(under.values()):.1%} to {max(under.values()):.0%}]{' NO WORDS' if wheel[measure] < alarm[measure] else ''}")
    for (base, kind, share), pieces in planted.items():
        if kind != "none":
            print(f"    {base} with {share:.0%} {kind:<8} words reach the wheel: " + ", ".join(f"{measure} {np.mean([piece[measure] >= wheel[measure] for piece in pieces]):.0%}" for measure in MEASURES))
    return f"{part:<7} " + ";  ".join(line)


def foreign_words(found: wk.Book) -> dict[str, list[wk.Word]]:
    """
    The first FOREIGN_WORDS words of the longest text of every language, every letter written by the glyph of
    the manuscript of the same rank of frequency; the letters beyond the glyphs of the manuscript by its
    rarest glyph. The glyphs are those of the rows without noise, so that no word is dropped as noise.
    """
    seen = Counter(glyph for row, units in zip(found.rows, found.units) if row.noise == "-" for unit in units for glyph in unit)
    ranked = [glyph for glyph, _ in seen.most_common() if glyph not in corpus.RARE]
    out = {}
    for language in LANGUAGES:
        longest = max(Path("period").glob(f"{language}_*.txt"), key=lambda path: path.stat().st_size)
        words = read_text(longest.stem)[:FOREIGN_WORDS]
        letters = [letter for letter, _ in Counter("".join(words)).most_common()]
        glyph_of = {letter: ranked[min(at, len(ranked) - 1)] for at, letter in enumerate(letters)}
        out[language] = [tuple(glyph_of[letter] for letter in word) for word in words]
    return out


class Chain:
    """
    Words drawn glyph by glyph from the chances of the words of the book after the last one or two glyphs.
    """

    START, END = "^", "$"

    def __init__(self, words: list[wk.Word], order: int) -> None:
        self.order = order
        after: dict[tuple[str, ...], Counter] = defaultdict(Counter)
        for word in words:
            spelled = (self.START,) * order + word + (self.END,)
            for at in range(order, len(spelled)):
                after[spelled[at - order : at]][spelled[at]] += 1
        self.after = {before: (list(seen), np.cumsum(list(seen.values())).tolist()) for before, seen in after.items()}

    def word(self, rng: np.random.Generator) -> wk.Word:
        while True:
            out = (self.START,) * self.order
            while out[-1] != self.END and len(out) <= LONGEST + self.order:
                glyphs, sums = self.after[out[-self.order :]]
                out += (glyphs[bisect.bisect_right(sums, rng.random() * sums[-1])],)
            if out[-1] == self.END and len(out) > self.order + 1:
                return out[self.order : -1]


if __name__ == "__main__":
    main()
