"""
H18: everything we measured, put together as one writing procedure, applied to Italian.

1. Text cut into clauses (punctuation); a line holds whole clauses only (line = unit of speech).
2. Words written without vowels and with final letter forms (H14); a word-final vowel
   becomes one shared end glyph "Y".
3. Progressive boundary rule inside a line: after a word ending in a vowel, the next word
   gets the prefix "QO" with probability `glue`, otherwise with probability `glue / 4`.
4. Line-start mark (Y/S/D) on the first word of non-initial lines, abbreviation mark "M"
   replacing the last glyph of the last word of a line.
5. One consonant written with two free variants, with the hand's inertia.

Judged on features the construction did not use (bits per glyph, word-length spread,
hapaxes, type/token, positional rigidity, neighbour coupling, ending agreement, government
of the last glyph); features it did use are only checked.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/composite.py
"""

from __future__ import annotations

import re
import random
import statistics
from pathlib import Path
from forward import abjad
from collections import Counter
from glued import governance
from lines import across_pairs
from lines import inside_pairs
from forward import fingerprint
from glued import ending_agreement
from lines import voynich_paragraphs
from lines import excess_information
from markov_match import plain_words

VOWELS = set("aeiouàèéìòóù")
WIDTH = 9
PARAGRAPH_LINES = 10
HELD_OUT = ("bits_per_glyph", "word_length_sd", "hapax_share", "type_token", "positional_rigidity", "neighbour_mi")
DESIGN = ("glyphs_per_word", "boundary_mi")

Glyphs = tuple[str, ...]
Line = list[Glyphs]
Paragraph = list[Line]


def main() -> None:
    rng = random.Random(53)
    clauses = [plain_words(chunk) for chunk in re.split(r"[.;:?!,]", Path("italian_boccaccio.txt").read_text())]
    clauses = [c for c in clauses if c][:9000]

    texts = {
        "Voynich B": voynich_paragraphs("B"),
        "Voynich A": voynich_paragraphs("A"),
        "Italian plain": layout([[tuple(w) for w in c] for c in clauses]),
        "Italian H14 only": layout([[tuple(abjad(w, final_forms=True)) for w in c] for c in clauses]),
    }
    for glue in (0.3, 0.6):
        for marks in (False, True):
            texts[f"H18 glue {glue} marks {'on' if marks else 'off'}"] = write(clauses, glue, marks, random.Random(rng.random()))

    rows = {name: measure(paragraphs, rng) for name, paragraphs in texts.items()}
    target = rows["Voynich B"]
    columns = [*HELD_OUT, "agreement", "gov_last", "|", *DESIGN, "across_glyph", "inside_glyph"]
    print(f"  {'':<26}" + "".join(f"{c[:11]:>12}" for c in columns) + f"{'held-out dist':>15}")
    spread = {c: (max(r[c] for r in rows.values()) - min(r[c] for r in rows.values())) or 1.0 for c in columns if c != "|"}
    for name, row in rows.items():
        held_out = [*HELD_OUT, "agreement", "gov_last"]
        distance = sum(abs(row[c] - target[c]) / spread[c] for c in held_out) / len(held_out)
        cells = "".join(f"{'|':>12}" if c == "|" else f"{row[c]:12.2f}" for c in columns)
        print(f"  {name:<26}{cells}{distance:15.3f}")


def layout(clauses: list[list[Glyphs]]) -> list[Paragraph]:
    """
    Pack whole clauses into lines of about WIDTH words; a clause never continues on the next line
    unless it is longer than a line by itself.
    """
    lines, line = [], []
    for clause in clauses:
        if line and len(line) + len(clause) > WIDTH:
            lines.append(line)
            line = []
        while len(clause) > WIDTH:
            lines.append(clause[:WIDTH])
            clause = clause[WIDTH:]
        line.extend(clause)
    if line:
        lines.append(line)

    return [lines[i : i + PARAGRAPH_LINES] for i in range(0, len(lines), PARAGRAPH_LINES)]


def write(clauses: list[list[str]], glue: float, marks: bool, rng: random.Random) -> list[Paragraph]:
    paragraphs = layout([[tuple(w) for w in c] for c in clauses])
    output = []
    habit = "K"
    for paragraph in paragraphs:
        new_paragraph = []
        for line_index, line in enumerate(paragraph):
            new_line = []
            previous_vowel_final = False
            for word in line:
                glyphs = encode("".join(word))
                if new_line and rng.random() < (glue if previous_vowel_final else glue / 4):
                    glyphs = ("Q", "O", *glyphs)

                if rng.random() < 0.3:
                    habit = "T" if habit == "K" else "K"
                glyphs = tuple(habit if g == "t" else g for g in glyphs)
                new_line.append(glyphs)
                previous_vowel_final = word[-1] in VOWELS

            if marks and line_index > 0 and rng.random() < 0.5:
                new_line[0] = (rng.choice("YSD"), *new_line[0])
            if marks and len(new_line[-1]) > 1 and rng.random() < 0.3:
                new_line[-1] = (*new_line[-1][:-1], "M")
            new_paragraph.append(new_line)
        output.append(new_paragraph)

    return output


def encode(word: str) -> Glyphs:
    glyphs = abjad(word[:-1], final_forms=False) if word[-1] in VOWELS and len(word) > 1 else abjad(word, final_forms=True)
    return (*glyphs, "Y") if word[-1] in VOWELS and len(word) > 1 else tuple(glyphs)


def measure(paragraphs: list[Paragraph], rng: random.Random) -> dict[str, float]:
    words = [list(w) for p in paragraphs for line in p for w in line]
    values = dict(fingerprint(words))
    values["agreement"] = ending_agreement(words, rng)
    values["gov_last"], _ = governance(words, rng)
    values["gov_last"] *= 100
    values["across_glyph"] = excess_information([(a[-1], b[0]) for a, b in across_pairs(paragraphs)], rng)
    values["inside_glyph"] = excess_information([(a[-1], b[0]) for a, b in inside_pairs(paragraphs)], rng)
    values["neighbour_mi"] /= 100
    return values


if __name__ == "__main__":
    main()
