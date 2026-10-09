"""
For the unwrappings that give two units a word: does the order of the WORDS carry anything the solver can read?

A stream of two alphabets that take turns (first sign and end; tall sign and end; end and count of e) scores
near a language under the solver whatever it says, because consonants and vowels take turns in a language too.
What a text has and a build of words has not is the tie between a word and the next. So every stream is solved
as written, and then its words are put in a shuffled order (the two units of a word kept together) and read
with the key found on the written stream, with no new search (breaker.scored); the third number is that
shuffled stream solved anew. The search for two alphabets either finds a key or sticks near 5.3 to 5.6 bits, so
only the first two numbers are held against each other. First the
check on Latin: the herbal wrapped by rules W2 and W3 of u5_forward, as wrapped and with the wrapped words
shuffled. Then the book, hands 2 and 3, the form named on the command line.

Models: the letters of Latin and of Old Czech with no spaces, Latin as forced syllables, and the letters of Latin
marked by their place in a pair. The strict solver of the project throughout. All but the 30 most written units
of a stream are made one unit; against the letters in pairs 44 are kept apart, as many as the model has letters
(with 30 the check W2 fails: 5.58 bits, u10_word_shuffle_stem_run.txt). With the word "pairs" after the form
only the model of letters in pairs is run, with 44 units kept.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u10_word_shuffle.py FORM [pairs]
"""

from __future__ import annotations

import sys
import random
import cit
import cit2
import wrap
import breaker
from lm_gain import read_text

LATIN = "latin_herbarium_egerton747"
NAMES = ("a2_ram_dve_abecedy", "b2_vysoky_a_konec_dve_abecedy", "e4_konec_a_e_dve_abecedy")
KEPT = 30
PAIRED = 44
WORDS = 21000
TRAINED = 300000


def main() -> None:
    form = sys.argv[1]
    pairs_only = len(sys.argv) > 2 and sys.argv[2] == "pairs"
    rng = random.Random(10)
    lines = cit2.text_lines(form, cit2.HANDS["B"])
    latin = read_text(LATIN)
    half = len(latin) // 2
    models = {
        "Latin letters": breaker.model_of(wrap.spelled_stream(latin[:half])),
        "Latin forced syllables": breaker.model_of(wrap.forced_syllables(latin[:half])),
        "Latin letters in pairs": breaker.model_of(breaker.in_pairs(wrap.spelled_stream(latin[:half])), PAIRED),
    }
    unwrappings = cit2.unwrappings()

    print("# check: the Latin herbal wrapped, bits a unit as wrapped / words shuffled, same key / words shuffled, solved anew")
    held = wrap.spelled_stream(latin[half:])[:WORDS]
    plain = sorted(set(wrap.spelled_stream(latin)))
    book = wrap.Book(lines, cit2.frame_two)
    first_of = wrap.by_rank(wrap.spelled_stream(latin), ranked(lines, lambda glyphs: cit2.frame_two(glyphs)[0])[: len(plain)])
    end_of = wrap.by_rank(wrap.spelled_stream(latin), ranked(lines, lambda glyphs: cit2.frame_two(glyphs)[1])[: len(plain)])
    cells = [(first_of[one], end_of[other]) for one, other in zip(held[::2], held[1::2])]
    wrapped = [word.rstrip(wrap.MADE_UP) for line in book.wrapped(cells, rng, lambda cell: cell[0][2:].replace(cit2.NOTHING, "") + cell[1][2:]) for word in line]
    both(models, ("Latin letters in pairs",), "W2, the frame is two letters", wrapped, cit2.frame_two, rng)
    if pairs_only:
        print(f"\n# the book, form {form}, hands 2 and 3: bits a unit as written / words shuffled, same key / words shuffled, solved anew")
        words = [word for line in lines for word in line]
        for name in NAMES[:2]:
            both(models, ("Latin letters in pairs",), name, words, unwrappings[name], rng)
        return

    book = wrap.Book(lines, cit2.end_and_e_two)
    pairs = [pair for word in latin for pair in wrap.syllables(word)]
    consonant_of = wrap.by_rank([consonant for consonant, _ in pairs], ranked(lines, lambda glyphs: cit2.end_and_e_two(glyphs)[0])[: len({consonant for consonant, _ in pairs})])
    vowel_of = wrap.by_rank([vowel for _, vowel in pairs], ranked(lines, lambda glyphs: cit2.end_and_e_two(glyphs)[1]))
    cells = [(consonant_of[consonant], vowel_of[vowel]) for word in latin[half:] for consonant, vowel in wrap.syllables(word)][:WORDS]
    wrapped = [word.rstrip(wrap.MADE_UP) for line in book.wrapped(cells, rng, lambda cell: "ok" + "e" * int(cell[1][2:]) + cell[0][2:]) for word in line]
    both(models, ("Latin forced syllables", "Latin letters"), "W3, the end is the consonant and the count of e the vowel", wrapped, cit2.end_and_e_two, rng)

    print(f"\n# the book, form {form}, hands 2 and 3: bits a unit as written / words shuffled, same key / words shuffled, solved anew")
    words = [word for line in lines for word in line]
    for name in NAMES:
        both(models, tuple(models), name, words, unwrappings[name], rng)


def both(models: dict, against: tuple[str, ...], title: str, words: list[str], unwrap, rng: random.Random) -> None:
    whole = [unwrap(cit.glyphs_of(word)) for word in words]
    print(f"\n## {title}: {len(words)} words")
    for name in against:
        kept = set(cit2.capped([unit for word in whole for unit in word], PAIRED if "pairs" in name else KEPT))
        units = [[unit if unit in kept else "…" for unit in word] for word in whole]
        mixed = list(units)
        rng.shuffle(mixed)
        written, key = breaker.solve_strict(models[name], [unit for word in units for unit in word], rng)
        same_key = breaker.scored(models[name], key, [unit for word in mixed for unit in word])
        anew, _ = breaker.solve_strict(models[name], [unit for word in mixed for unit in word], rng)
        print(f"  {name:<24} {written:.2f} / {same_key:.2f} / {anew:.2f}")
        sys.stdout.flush()


def ranked(lines: list[list[str]], unit_of) -> list[str]:
    counts: dict[str, int] = {}
    for line in lines:
        for word in line:
            unit = unit_of(cit.glyphs_of(word))
            counts[unit] = counts.get(unit, 0) + 1
    return sorted(counts, key=counts.get, reverse=True)


if __name__ == "__main__":
    main()
