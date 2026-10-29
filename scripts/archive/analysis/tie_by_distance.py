"""
Are the words of a line written in another order than they were composed? The tie of words by distance, seam out.

RemoteFox, 6 Oct 2026: the middle of the wheel on f57v looks like an instruction to transpose ("a bunch of
figures pointing at one another with strings around them: swap the strings"). The project said no to words
reordered inside the line (FAKTA E7): neighbours are tied three times as much as words two apart, as in
languages, and a text with the words of every line in random order has a flat curve. But the tie of neighbours
in the manuscript is mostly the seam (last glyph -> first glyph), and a seam may be made when the word is
written, after any reordering. With the seam taken out the question is open: a line whose words were reordered
keeps what belongs together inside the line, so the tie is the same at every distance; a text in the order of
speech has a tie that falls with distance; a fixed swap (in twos, in fours, a route over a grid) leaves a peak
at the distance where it puts the neighbours of the plain text.

Measure   The tie of the TOP commonest types to the word at distance d inside the line, per pair: excess of G
          over the null divided by the number of pairs, thousandths of a bit (type_neighbours.py). Only the
          inner words of a line are taken (the first and the last word left out): the two ends of a line
          have words of their own, and pairs of them look like a tie that grows with distance.
          The order is what the true line has above the same line with its inner words in random order
          (SCRAMBLES times): what a line is made of is in both, the order only in the first.
Nulls     seam    whole words permuted among places with the same first and last glyph inside the paragraph
          shape   the same inside the page with the frame of the word and its number of e kept: what the word
                  itself adds to its shape
Controls  Language: a Latin and an Italian text, word for word, laid into the lines of the manuscript.
          Table: a Latin text one letter per word with the types of the manuscript (table_cipher_bench), in
          order with 0, 30, 50 and 70 % of null words, swapped in twos (2 1 4 3) and in fours (3 4 1 2);
          and the same table laid into the lines of hand 1 and of hand 3 apart, to show what the measure
          sees in each of them.
Stream    The last table measures the tie along the whole paragraph (all words, line ends ignored) to
          distance STREAM, for swaps that do not respect the line: the table written by a route over a grid
          of ROWS x COLUMNS (filled by rows, read by columns) across the page, and the other way round.
Text      The five forms of the text, hands 2 and 3 and hand 1; hands 2 and 3 apart as written. Free variants
          merged.
Many      The spread of SCRAMBLES scrambles is a rough yardstick, so the rows the conclusions stand on are
          measured once more at the end with MANY scrambles.
First run tie_by_distance_run_first.txt measured all the words of a line against the null only: hand 1 had a
          tie growing with distance (13 -> 70), the pairs of the first and the last word of the line.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/tie_by_distance.py > tie_by_distance_run.txt
"""

from __future__ import annotations

import re
import numpy as np
import unicodedata
from pathlib import Path
from type_neighbours import Key
from type_neighbours import Coded
from type_neighbours import edges
from table_cipher_bench import Line
from table_cipher_bench import text
from collections.abc import Callable
from table_cipher_bench import planted
from type_neighbours import frame_and_e
from table_cipher_bench import letters_of

SHUFFLES = 200
REFERENCE_SHUFFLES = 100
SCRAMBLES = 10
MANY = 50
MANY_TABLES = (("1", 0.0), ("3", 0.0), ("3", 0.3))
INNER = 3
LAGS = tuple(range(1, 7))
SHAPE_LAGS = tuple(range(1, 5))
STREAM = 24
ROWS = 4
COLUMNS = 17
NULL_SHARES = (0.0, 0.3)
ORDERED_NULL_SHARES = (0.5, 0.7)
HAND_NULL_SHARES = (0.0, 0.3, 0.5)
PLAIN = "latin_platearius_practica"
LANGUAGES = ("latin_platearius_practica", "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento")
FORMS = (
    ("as written", ("unreadable", "merged")),
    ("cleaned", ("noise", "letters", "merged")),
    ("cut carefully", ("noise", "letters", "careful", "merged")),
    ("cut loosely", ("noise", "letters", "loose", "merged")),
    ("standing words", ("noise", "letters", "standing", "merged")),
)

Order = Callable[[list[str], np.random.Generator], list[str]]


def main() -> None:
    rng = np.random.default_rng(41)
    latin = letters_of(PLAIN)
    written = text(FORMS[0][1], "23")
    tables = {nulls: planted(written, latin, nulls, 0.0, rng)[0] for nulls in NULL_SHARES}
    head = " ".join(f"{lag:>6}" for lag in LAGS)

    print(f"tie per pair of inner words at distance 1..{LAGS[-1]}, thousandths of a bit; null keeps the seam inside the paragraph")
    print(f"{'text':<40} {'true order':<{len(head)}} | {'inner words in random order':<{len(head)}} | z of the difference")
    print(f"{'':<40} {head} | {head} | {head}")
    for form, layers in FORMS:
        for hands in ("23", "1") + (("2", "3") if form == FORMS[0][0] else ()):
            print(order(f"{form}, hands {hands}", text(layers, hands), edges, "paragraph", LAGS, rng), flush=True)

    for name in LANGUAGES:
        print(order(f"{name.split('_')[0]} words", laid_into(written, words_of(name)), edges, "paragraph", LAGS, rng), flush=True)

    for nulls, made in tables.items():
        for label in ("in order", "swapped in twos", "swapped in fours"):
            print(order(f"table, nulls {nulls}, {label}", ordered(made, ORDERS[label], rng), edges, "paragraph", LAGS, rng), flush=True)

    for nulls in ORDERED_NULL_SHARES:
        print(order(f"table, nulls {nulls}, in order", planted(written, latin, nulls, 0.0, rng)[0], edges, "paragraph", LAGS, rng), flush=True)

    for hands in ("1", "3"):
        own = text(FORMS[0][1], hands)
        for nulls in HAND_NULL_SHARES:
            print(order(f"table in the lines of hand {hands}, nulls {nulls}", planted(own, latin, nulls, 0.0, rng)[0], edges, "paragraph", LAGS, rng), flush=True)

    head = " ".join(f"{lag:>6}" for lag in SHAPE_LAGS)
    print(f"\nwhat the word adds to its shape: the same at distance 1..{SHAPE_LAGS[-1]}; null keeps the frame and the number of e inside the page")
    print(f"{'':<40} {head} | {head} | {head}")
    for form, layers in (FORMS[0], FORMS[2]):
        for hands in ("23", "1"):
            print(order(f"{form}, hands {hands}", text(layers, hands), frame_and_e, "page", SHAPE_LAGS, rng), flush=True)

    for nulls, made in tables.items():
        print(order(f"table, nulls {nulls}, in order", made, frame_and_e, "page", SHAPE_LAGS, rng), flush=True)

    print(order(f"table, nulls {ORDERED_NULL_SHARES[0]}, in order", planted(written, latin, ORDERED_NULL_SHARES[0], 0.0, rng)[0], frame_and_e, "page", SHAPE_LAGS, rng), flush=True)

    stream = tuple(range(1, STREAM + 1))
    print(f"\ntie per pair along the paragraph, all words, line ends ignored, distance 1..{STREAM}; null keeps the seam inside the paragraph")
    print(f"{'text':<40} " + " ".join(f"{lag:>5}" for lag in stream))
    for form, layers in (FORMS[0], FORMS[2], FORMS[4]):
        for hands in ("23", "1"):
            print(f"{form + ', hands ' + hands:<40} " + " ".join(f"{tie:5.1f}" for tie in ties_of(joined(text(layers, hands)), edges, "paragraph", stream, SHUFFLES, rng)), flush=True)

    for nulls, made in tables.items():
        for rows, columns in ((ROWS, COLUMNS), (COLUMNS, ROWS)):
            print(f"{f'table, nulls {nulls}, route {rows} x {columns}':<40} " + " ".join(f"{tie:5.1f}" for tie in ties_of(joined(routed(made, rows, columns)), edges, "paragraph", stream, SHUFFLES, rng)), flush=True)

    head = " ".join(f"{lag:>6}" for lag in LAGS)
    print(f"\nthe first table once more with {MANY} scrambles: tie per pair of inner words, true order | inner words in random order | z of the difference")
    print(f"{'':<40} {head} | {head} | {head}")
    for hands in ("23", "1", "2", "3"):
        print(order(f"as written, hands {hands}", text(FORMS[0][1], hands), edges, "paragraph", LAGS, rng, MANY), flush=True)

    for hands, nulls in MANY_TABLES:
        print(order(f"table in the lines of hand {hands}, nulls {nulls}", planted(text(FORMS[0][1], hands), latin, nulls, 0.0, rng)[0], edges, "paragraph", LAGS, rng, MANY), flush=True)


def order(name: str, lines: list[Line], key: Key, inside: str, lags: tuple[int, ...], rng: np.random.Generator, scrambles: int = SCRAMBLES) -> str:
    """
    The tie of the inner words in their true order, the mean over the same lines scrambled, and the z of the
    difference against the spread of the scrambled.
    """
    inner = [Line(line.page, line.paragraph, line.words[1:-1]) for line in lines if len(line.words) >= INNER + 2]
    true = np.array(ties_of(inner, key, inside, lags, SHUFFLES, rng))
    mixed = np.array([ties_of(ordered(inner, scrambled, rng), key, inside, lags, REFERENCE_SHUFFLES, rng) for _ in range(scrambles)])
    mean, spread = mixed.mean(0), mixed.std(0, ddof=1)
    return f"{name:<40} " + " | ".join(" ".join(f"{value:6.1f}" for value in row) for row in (true, mean, (true - mean) / spread))


def ties_of(lines: list[Line], key: Key, inside: str, lags: tuple[int, ...], shuffles: int, rng: np.random.Generator) -> list[float]:
    coded = Coded.of(lines, key, inside)
    runs = [coded.mixed(rng) for _ in range(shuffles)]
    return [coded.tie_per_pair(runs, lag)[0] for lag in lags]


def ordered(lines: list[Line], order: Order, rng: np.random.Generator) -> list[Line]:
    return [Line(line.page, line.paragraph, order(line.words, rng)) for line in lines]


def in_order(words: list[str], rng: np.random.Generator) -> list[str]:
    return list(words)


def scrambled(words: list[str], rng: np.random.Generator) -> list[str]:
    return [words[i] for i in rng.permutation(len(words))]


def in_twos(words: list[str], rng: np.random.Generator) -> list[str]:
    return swapped(words, (1, 0))


def in_fours(words: list[str], rng: np.random.Generator) -> list[str]:
    return swapped(words, (2, 3, 0, 1))


def swapped(words: list[str], pattern: tuple[int, ...]) -> list[str]:
    """
    Every full group of the length of the pattern written in the order of the pattern; the rest stays.
    """
    size = len(pattern)
    out = list(words)
    for start in range(0, len(words) - size + 1, size):
        out[start : start + size] = [words[start + i] for i in pattern]

    return out


def routed(lines: list[Line], rows: int, columns: int) -> list[Line]:
    """
    The words of every page written into grids of rows x columns by rows and read by columns, laid back into
    the lines; the rest of the page that does not fill a grid stays.
    """
    pages: dict[str, list[str]] = {}
    for line in lines:
        pages.setdefault(line.page, []).extend(line.words)

    block = rows * columns
    read = [r * columns + c for c in range(columns) for r in range(rows)]
    feeds = {}
    for page, words in pages.items():
        out = list(words)
        for start in range(0, len(words) - block + 1, block):
            out[start : start + block] = [words[start + i] for i in read]

        feeds[page] = iter(out)

    return [Line(line.page, line.paragraph, [next(feeds[line.page]) for _ in line.words]) for line in lines]


def joined(lines: list[Line]) -> list[Line]:
    """
    Every paragraph as one line, so that distances run over the ends of lines.
    """
    paragraphs: dict[int, Line] = {}
    for line in lines:
        paragraphs.setdefault(line.paragraph, Line(line.page, line.paragraph, [])).words.extend(line.words)

    return list(paragraphs.values())


def laid_into(lines: list[Line], words: list[str]) -> list[Line]:
    feed = iter(words)
    return [Line(line.page, line.paragraph, [next(feed) for _ in line.words]) for line in lines]


def words_of(name: str) -> list[str]:
    raw = Path(f"period/{name}.txt").read_text(errors="ignore").lower()
    return re.findall(r"[a-z]+", "".join(c for c in unicodedata.normalize("NFD", raw) if not unicodedata.combining(c)))


ORDERS: dict[str, Order] = {"in order": in_order, "swapped in twos": in_twos, "swapped in fours": in_fours}


if __name__ == "__main__":
    main()
