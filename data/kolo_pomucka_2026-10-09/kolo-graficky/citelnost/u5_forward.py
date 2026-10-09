"""
Three unwrappings run backwards on aqua, on a Latin sentence and on a stretch of a Latin herbal, to show what a
text that carries Latin by the rule would look like and that the solver reads it back.

W1  the ending is the letter (one letter a word), the rest of the word a wrapper
W2  the frame is two letters (the first sign and the end), the inside a wrapper
W3  the end is the consonant and the count of e the vowel (one forced syllable a word)

The tables letter -> cell are made up by rank (wrap.by_rank) and the words are words of the book with that cell,
drawn after a word with the same last sign (wrap.Book). Printed for each: aqua, the sentence, three lines of
the wrapped herbal beside three lines of the book, both also as their cells; and the solver over the cells of
21 000 wrapped words (the model of the language is from the other half of the herbal).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u5_forward.py
"""

from __future__ import annotations

import random
import cit
import cit2
import wrap
import breaker
from lm_gain import read_text

TEXT = "latin_herbarium_egerton747"
WORDS = 21000
PAIRED = 44
BESIDE = ("f78r", 7)


def main() -> None:
    rng = random.Random(9)
    lines = cit2.text_lines("stem", cit2.HANDS["B"])
    latin = read_text(TEXT)
    half = len(latin) // 2
    sentence = wrap.SENTENCE.split()
    real = [line.stems for line in cit.read_text_lines() if line.page == BESIDE[0]][BESIDE[1] : BESIDE[1] + 3]

    print("# W1: the ending is the letter")
    book = wrap.Book(lines, cit.ending_alone)
    plain = wrap.spelled_stream(latin)
    cells = [cell for cell, _ in book.cells.most_common()]
    table = wrap.by_rank(plain, cells[: len(set(plain))])
    print(f"  made-up table, letters from the most written: {'  '.join(f'{letter}={cell[0]}' for letter, cell in table.items())}")
    shown(book, table, list, ["aqua"], rng, lambda cell: "ok" + cell[0])
    shown(book, table, list, sentence, rng, lambda cell: "ok" + cell[0])
    held = wrap.spelled_stream(latin[half:])[:WORDS]
    wrapped = book.wrapped([table[letter] for letter in held], rng, lambda cell: "ok" + cell[0])
    beside(wrapped[:3], real, cit.ending_alone)
    model = breaker.model_of(wrap.spelled_stream(latin[:half]))
    read_back(model, wrapped, cit.ending_alone, {cell[0]: letter for letter, cell in table.items()}, rng, strict=True)

    print("\n# W2: the frame is two letters")
    book = wrap.Book(lines, cit2.frame_two)
    firsts = ranked(lines, lambda glyphs: cit2.frame_two(glyphs)[0])
    ends = ranked(lines, lambda glyphs: cit2.frame_two(glyphs)[1])
    count = len(set(plain))
    first_of = wrap.by_rank(plain, firsts[:count])
    end_of = wrap.by_rank(plain, ends[:count])
    print(f"  made-up table, first letter of a pair: {'  '.join(f'{letter}={cell[2:]}' for letter, cell in first_of.items())}")
    print(f"  made-up table, second letter of a pair: {'  '.join(f'{letter}={cell[2:]}' for letter, cell in end_of.items())}")

    def frame_cells(letters: list[str]) -> list[tuple]:
        if len(letters) % 2:
            letters = letters + [letters[-1]]
        return [(first_of[one], end_of[other]) for one, other in zip(letters[::2], letters[1::2])]

    def made_frame(cell: tuple) -> str:
        first = "" if cell[0][2:] == cit2.NOTHING else cell[0][2:]
        return first + cell[1][2:]

    for words in (["aqua"], sentence):
        written = book.wrapped(frame_cells(wrap.spelled_stream(words)), rng, made_frame, 99)[0]
        print(f"  {' '.join(words)}\n    -> {' '.join(written)}")
    wrapped = book.wrapped(frame_cells(held), rng, made_frame)
    made = sum(word.endswith(wrap.MADE_UP) for line in wrapped for word in line)
    print(f"  words the book does not write (made up, starred): {made} of {sum(map(len, wrapped))}")
    beside(wrapped[:3], real, cit2.frame_two)
    truth = {**{cell: letter for letter, cell in first_of.items()}, **{cell: letter for letter, cell in end_of.items()}}
    read_back(model, wrapped, cit2.frame_two, truth, rng, strict=False)
    paired = breaker.model_of(breaker.in_pairs(wrap.spelled_stream(latin[:half])), PAIRED)
    truth = {**{cell: f"{letter}0" for letter, cell in first_of.items()}, **{cell: f"{letter}1" for letter, cell in end_of.items()}}
    print("  the same against the letters of the language marked by their place in a pair:")
    read_back(paired, wrapped, cit2.frame_two, truth, rng, strict=True)

    print("\n# W3: the end is the consonant, the count of e the vowel")
    book = wrap.Book(lines, cit2.end_and_e_two)
    pairs = [pair for word in latin for pair in wrap.syllables(word)]
    ends = ranked(lines, lambda glyphs: cit2.end_and_e_two(glyphs)[0])
    counts = ranked(lines, lambda glyphs: cit2.end_and_e_two(glyphs)[1])
    consonant_of = wrap.by_rank([consonant for consonant, _ in pairs], ends[: len({consonant for consonant, _ in pairs})])
    vowel_of = wrap.by_rank([vowel for _, vowel in pairs], counts)
    print(f"  made-up table, consonants: {'  '.join(f'{letter}={cell[2:]}' for letter, cell in consonant_of.items())}")
    print(f"  made-up table, vowels as the count of e: {'  '.join(f'{letter}={cell[2:]}' for letter, cell in vowel_of.items())}")

    def syllable_cells(words: list[str]) -> list[tuple]:
        return [(consonant_of[consonant], vowel_of[vowel]) for word in words for consonant, vowel in wrap.syllables(word)]

    def made_syllable(cell: tuple) -> str:
        return "ok" + "e" * int(cell[1][2:]) + cell[0][2:]

    for words in (["aqua"], sentence):
        written = book.wrapped(syllable_cells(words), rng, made_syllable, 99)[0]
        print(f"  {' '.join(words)}\n    -> {' '.join(written)}")
    wrapped = book.wrapped(syllable_cells(latin[half:])[:WORDS], rng, made_syllable)
    made = sum(word.endswith(wrap.MADE_UP) for line in wrapped for word in line)
    print(f"  words the book does not write (made up, starred): {made} of {sum(map(len, wrapped))}")
    beside(wrapped[:3], real, cit2.end_and_e_two)
    forced = breaker.model_of(wrap.forced_syllables(latin[:half]))
    truth = {**{cell: letter for letter, cell in consonant_of.items()}, **{cell: letter for letter, cell in vowel_of.items()}}
    read_back(forced, wrapped, cit2.end_and_e_two, truth, rng, strict=True)


def ranked(lines: list[list[str]], unit_of) -> list[str]:
    counts: dict[str, int] = {}
    for line in lines:
        for word in line:
            unit = unit_of(cit.glyphs_of(word))
            counts[unit] = counts.get(unit, 0) + 1
    return sorted(counts, key=counts.get, reverse=True)


def shown(book: wrap.Book, table: dict, cells_of, words: list[str], rng: random.Random, made_up) -> None:
    letters = wrap.spelled_stream(words)
    written = book.wrapped([table[letter] for letter in letters], rng, made_up, 99)[0]
    print(f"  {' '.join(words)}\n    -> {' '.join(written)}")


def beside(wrapped: list[list[str]], real: list[tuple[str, ...]], unwrap) -> None:
    print("  three lines of the wrapped herbal, and their cells:")
    for line in wrapped:
        clean = [word.rstrip(wrap.MADE_UP) for word in line]
        print(f"    {' '.join(line)}\n        {cit.shown(cit.unwrapped(tuple(clean), unwrap))}")
    print(f"  three lines of the book ({BESIDE[0]}), and their cells:")
    for line in real:
        print(f"    {' '.join(line)}\n        {cit.shown(cit.unwrapped(line, unwrap))}")


def read_back(model, wrapped: list[list[str]], unwrap, truth: dict[str, str], rng: random.Random, strict: bool) -> None:
    stream = [unit for line in wrapped for word in line for unit in unwrap(cit.glyphs_of(word.rstrip(wrap.MADE_UP)))]
    solve = breaker.solve_strict if strict else breaker.solve_loose
    score, key = solve(model, stream, rng)
    right = sum(key.get(unit) == truth.get(unit) for unit in stream) / len(stream)
    print(f"  the solver ({'strict' if strict else 'loose'}) over the cells of {sum(map(len, wrapped))} wrapped words: {score:.2f} bits a unit, {right:.0%} of units right")
    print(f"    reads: {''.join(key.get(unit, '?')[0] for unit in stream[:110])}")


if __name__ == "__main__":
    main()
