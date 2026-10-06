"""
Is the tie of neighbouring words carried by the shape of the word, or by the word itself?

type_neighbours.py found that common word types have neighbours of their own above the seam, as much as a table
cipher with a quarter to a half of null words would leave. Its nested nulls could not say what carries the tie:
a null that keeps more of the shape moves fewer words, so the tie shrinks under it whatever carries it. Here the
null stays the same and the words are replaced by their shape before pairs are counted. A tie carried by the
shape stays when words of one shape are merged (they are homophones then, and merging them can only sharpen
it); a tie carried by the word itself falls with every coarser shape.

Measure   The tie of the TOP commonest shapes to the shape of the next word inside the line: excess of G over
          the null, thousandths of a bit per occurrence (type_neighbours.py). Null: whole words permuted among
          places with the same first and last glyph inside the page; shapes are taken after that.
Shapes    word      the word itself
          frame+e   beginning, first glyph of the core, ending, last glyph, number of e (0, 1, 2 and more)
          frame     the same without the number of e
          ending    first glyph, ending, last glyph
Planted   A Latin text one letter per word with the words and frequencies of the manuscript, written two ways.
          Blind to shape: the table is dealt over word types (table_cipher_bench.planted). Over a shape: the
          table is dealt over frames, or over endings, and the word is drawn among the words of that shape
          (wheel_skeleton.planted_on). Both with no nulls, a quarter and a half of the tokens nulls, DEALS
          deals each.
Text      Hands 2 and 3 and hand 1 as written, hands 2 and 3 cut carefully and as standing words; free
          variants merged.
Pieces    The second table asks the same of every piece of the word (beginning, core, ending of word_parts,
          their pairs, the number of e, the tall sign, the length): the tie of the piece in the manuscript
          as a share of the tie of whole words, and the same share in texts where that piece carries the
          letter: written into the lines of hands 2 and 3 and into the lines of hand 1, with a quarter and
          a half of the tokens nulls (one deal each). A carrier shows as a share above one.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/shape_or_word.py > shape_or_word_run.txt
"""

from __future__ import annotations

import numpy as np
from lines import GLYPHS
from word_parts import parts
from type_neighbours import Key
from type_neighbours import Coded
from type_neighbours import edges
from type_neighbours import frame
from type_neighbours import ending
from table_cipher_bench import Line
from table_cipher_bench import text
from wheel_skeleton import planted_on
from table_cipher_bench import planted
from type_neighbours import frame_and_e
from table_cipher_bench import letters_of

SHUFFLES = 200
DEALS = 2
NULL_SHARES = (0.0, 0.25, 0.5)
PLAIN = "latin_platearius_practica"
TEXTS = (
    ("as written, hands 2 and 3", ("unreadable", "merged"), "23"),
    ("as written, hand 1", ("unreadable", "merged"), "1"),
    ("cut carefully, hands 2 and 3", ("noise", "letters", "careful", "merged"), "23"),
    ("standing words, hands 2 and 3", ("noise", "letters", "standing", "merged"), "23"),
)
SHAPES: dict[str, Key | None] = {"word": None, "frame+e": frame_and_e, "frame": frame, "ending": ending}
CARRIERS: dict[str, Key] = {"frame": frame, "ending": ending}
PIECE_NULLS = (0.25, 0.5)
CARRIED_IN = (0, 1)
TALL = ("k", "p", "ckh", "cph")


def main() -> None:
    rng = np.random.default_rng(29)
    latin = letters_of(PLAIN)
    print("tie of the commonest shapes to the shape of the next word, thousandths of a bit per occurrence (z); null: whole words permuted keeping the seam inside the page")
    print(f"{'text':<44} " + " | ".join(f"{name:<14}" for name in SHAPES))
    for name, layers, hands in TEXTS:
        lines = [line for line in text(layers, hands) if len(line.words) >= 2]
        print(row(name, lines, rng), flush=True)
        if name != TEXTS[0][0]:
            continue

        for nulls in NULL_SHARES:
            for deal in range(DEALS):
                made, _ = planted(lines, latin, nulls, 0.0, rng)
                print(row(f"   table blind to shape, nulls {nulls}, deal {deal + 1}", made, rng), flush=True)

        for carrier, shape in CARRIERS.items():
            for nulls in NULL_SHARES:
                for deal in range(DEALS):
                    made = planted_on(lines, shape, latin, rng, nulls)
                    print(row(f"   table over {carrier}, nulls {nulls}, deal {deal + 1}", made, rng), flush=True)

    carriers = [f"{TEXTS[i][0].split(', ')[1]} nulls {nulls}" for i in CARRIED_IN for nulls in PIECE_NULLS]
    print("\ntie of a piece of the word as a share of the tie of whole words (the tie of the piece in thousandths of a bit, z); then the same share where the piece carries the letter (tie of the piece / of whole words)")
    print(f"{'piece':<20} {'classes':>7} | " + " | ".join(f"{name:<28}" for name, _, _ in TEXTS[:3]) + " | " + " | ".join(f"{name:<22}" for name in carriers))
    texts = [[line for line in text(layers, hands) if len(line.words) >= 2] for _, layers, hands in TEXTS[:3]]
    whole = [tie_of(lines, None, rng)[0] for lines in texts]
    for name, piece in PIECES.items():
        cells = []
        for lines, base in zip(texts, whole):
            tie, z = tie_of(lines, piece, rng)
            cells.append(f"{tie / base:5.2f}  {tie:5.1f} ({z:+5.1f})".ljust(28))

        carried = []
        for i in CARRIED_IN:
            for nulls in PIECE_NULLS:
                made = planted_on(texts[i], piece, latin, rng, nulls)
                of_piece, of_word = tie_of(made, piece, rng)[0], tie_of(made, None, rng)[0]
                carried.append(f"{of_piece / of_word:5.2f}  {of_piece:5.1f}/{of_word:5.1f}".ljust(22))

        print(f"{name:<20} {len({piece(word) for line in texts[0] for word in line.words}):>7} | " + " | ".join(cells) + " | " + " | ".join(carried), flush=True)


def row(name: str, lines: list[Line], rng: np.random.Generator) -> str:
    cells = []
    for shape in SHAPES.values():
        tie, z = tie_of(lines, shape, rng)
        cells.append(f"{tie:5.1f} ({z:+5.1f})".ljust(14))

    return f"{name:<44} " + " | ".join(cells)


def tie_of(lines: list[Line], shape: Key | None, rng: np.random.Generator) -> tuple[float, float]:
    coded = Coded.of(lines, edges, "page", shape)
    tie, z, _ = coded.tie([coded.mixed(rng) for _ in range(SHUFFLES)], 1)
    return tie, z


def pieces_of(word: str) -> tuple[str, str, str]:
    return parts(tuple(GLYPHS.findall(word)))


def tall_sign(word: str) -> str:
    return next((glyph[-2] if len(glyph) == 3 else glyph for glyph in GLYPHS.findall(word) if glyph in TALL), "-")


PIECES: dict[str, Key] = {
    "beginning": lambda word: pieces_of(word)[0],
    "core": lambda word: pieces_of(word)[1],
    "ending": lambda word: pieces_of(word)[2],
    "beginning + core": lambda word: pieces_of(word)[:2],
    "core + ending": lambda word: pieces_of(word)[1:],
    "beginning + ending": lambda word: pieces_of(word)[::2],
    "core without e": lambda word: pieces_of(word)[1].replace("e", "") or "-",
    "number of e": lambda word: min(word.count("e"), 3),
    "tall sign": tall_sign,
    "tall sign + e": lambda word: (tall_sign(word), min(word.count("e"), 3)),
    "length": lambda word: min(len(GLYPHS.findall(word)), 8),
    "second glyph": lambda word: (GLYPHS.findall(word) + ["-"])[1],
}


if __name__ == "__main__":
    main()
