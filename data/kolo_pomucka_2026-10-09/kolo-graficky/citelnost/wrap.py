"""
The unwrappings run backwards: Latin wrapped into words of the book (direction "citelnost", night to 9 Oct 2026).

An unwrapping says which part of a written word is the letter (its cell) and that the rest is a wrapper. To wrap
a Latin text the same rule is run backwards: every letter (or pair of letters, or syllable) gets a cell from a
table, and for the cell a word of the book is written that has it. The word is drawn from the words the book
itself writes after a word with the same last sign as the word just written (so the wrapped text keeps the seam
of the book and its build of a word by inheritance); a cell no word of the book has is written as a made-up
word and marked with a star.

The tables letter -> cell are MADE UP: the most written letter of the Latin text gets the most written cell of
the book and so on down. They are not read from the wheel; two directions of the first round (crack/latina,
crack/ram) read the table from the wheel as drawn and got no text. What is shown here is only the shape of a
text that would carry Latin by the rule, and that the solver reads it back.

letters() and syllables() are the spelling of direction crack/latina (latlib.py), copied.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import random
import cit
from collections import Counter

CONSONANTS = "bcdfghklmnpqrstxz"
VOWELS = "aeiou"
LINE_START = "^"
SENTENCE = "aloen calide et sicce complexionis est in secundo gradu aloen ex suco herbe fit"
MADE_UP = "*"


def letters(word: str) -> str:
    """
    A Latin word as a scribe would spell it for a cipher: lower case, j as i, v and w as u, y as i, u after q
    left out (Alberti: do not write u after q), h after a consonant left out (ph, th, ch).
    """
    out = ""
    for letter in word.lower():
        letter = {"j": "i", "v": "u", "w": "u", "y": "i"}.get(letter, letter)
        if letter not in CONSONANTS + VOWELS:
            continue
        if letter == "u" and out.endswith("q"):
            continue
        if letter == "h" and out and out[-1] in CONSONANTS:
            continue
        out += letter
    return out


def syllables(word: str) -> list[tuple[str, str]]:
    """
    A word as cells of a syllabary (consonant, vowel). A consonant takes the vowel right after it; a bare vowel
    takes h, the letter that is not sounded; a consonant with no vowel of its own borrows the next vowel of
    the word, and at the end of the word the one before it.
    """
    spelled = letters(word)
    out = []
    at = 0
    while at < len(spelled):
        letter = spelled[at]
        if letter in VOWELS:
            out.append(("h", letter))
            at += 1
            continue

        if at + 1 < len(spelled) and spelled[at + 1] in VOWELS:
            out.append((letter, spelled[at + 1]))
            at += 2
            continue

        after = next((other for other in spelled[at + 1 :] if other in VOWELS), None)
        before = next((other for other in reversed(spelled[:at]) if other in VOWELS), None)
        out.append((letter, after or before or "a"))
        at += 1
    return out


def forced_syllables(words: list[str]) -> list[str]:
    """
    A text as a stream of letters in which a consonant and a vowel alternate: every word as its syllables.
    """
    return [letter for word in words for pair in syllables(word) for letter in pair]


def spelled_stream(words: list[str]) -> list[str]:
    return [letter for word in words for letter in letters(word)]


class Book:
    """
    The words of the book by the cell an unwrapping gives them, and by the last sign of the word before.
    """

    def __init__(self, lines: list[list[str]], cell_of) -> None:
        self.cell_of = cell_of
        self.cells: Counter = Counter()
        self.by_cell: dict[tuple, list[str]] = {}
        self.after: dict[tuple[str, tuple], list[str]] = {}
        for line in lines:
            last = LINE_START
            for word in line:
                glyphs = cit.glyphs_of(word)
                cell = tuple(cell_of(glyphs))
                self.cells[cell] += 1
                self.by_cell.setdefault(cell, []).append(word)
                self.after.setdefault((last, cell), []).append(word)
                last = glyphs[-1]

    def word_for(self, cell: tuple, last: str, rng: random.Random, made_up) -> str:
        """
        A word of the book with the cell, written after a word with that last sign if the book has one.
        """
        found = self.after.get((last, cell)) or self.by_cell.get(cell)
        return rng.choice(found) if found else made_up(cell) + MADE_UP

    def wrapped(self, cells: list[tuple], rng: random.Random, made_up, line_length: int = 9) -> list[list[str]]:
        """
        The cells written as lines of words of the book.
        """
        lines: list[list[str]] = []
        for place, cell in enumerate(cells):
            if place % line_length == 0:
                lines.append([])
                last = LINE_START
            word = self.word_for(cell, last, rng, made_up)
            lines[-1].append(word)
            last = cit.glyphs_of(word.rstrip(MADE_UP))[-1]
        return lines


def by_rank(plain: list, cells: list) -> dict:
    """
    A made-up table: the most written thing of the plain text gets the most written cell and so on down; when
    the cells run out, the rest of the plain things share the last cell.
    """
    ranked = [thing for thing, _ in Counter(plain).most_common()]
    return {thing: cells[min(place, len(cells) - 1)] for place, thing in enumerate(ranked)}
