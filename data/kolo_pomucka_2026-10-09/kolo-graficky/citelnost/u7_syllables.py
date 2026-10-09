"""
Is a written word one syllable? The cell of a word (one unit a word) against the syllables of a language taken
as wholes.

A language is written as forced syllables consonant + vowel (wrap.syllables) and each syllable is one sign; the
model is the trigram model of the project over the 40 most written syllables. The search of the solver is made
longer than in the project (25 000 steps and 5 starts for 3 500 and 4): with the short search the check below
got 8 % of the units right (u7_syllables_stem_run_first.txt). A stream of one unit a word is a
one-to-one substitution of that if the unit is the syllable, so the strict solver reads it. Checked first on
the Latin herbal wrapped by rule W3 of u5_forward (the end is the consonant, the count of e the vowel; the
other half of the herbal is the model), then run over the book: hands 2 and 3, the form named on the command
line, the 40 most written units of each unwrapping kept apart and the rest made one. Beside every score stands
the score of the same units in a shuffled order.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u7_syllables.py FORM
"""

from __future__ import annotations

import sys
import random
import cit
import cit2
import wrap
import breaker
import substitution_solver as strict
from lm_gain import read_text

LANGUAGES = ("latin_herbarium_egerton747",)
KEPT = 40
WORDS = 21000
SHOWN = 60
STEPS = 25000
RESTARTS = 5


def main() -> None:
    form = sys.argv[1]
    only_check = len(sys.argv) > 2 and sys.argv[2] == "check"
    strict.STEPS, strict.RESTARTS = STEPS, RESTARTS
    rng = random.Random(7)
    lines = cit2.text_lines(form, cit2.HANDS["B"])
    unwrappings = cit2.unwrappings()
    cells = {
        "the end and the count of e": unwrappings["e_konec_a_pocet_e"],
        "the end and the core": unwrappings["e2_konec_a_jadro"],
        "the ending": unwrappings["c2_koncovka"],
        "the inside": unwrappings["g_vnitrek"],
        "the first sign and the end": lambda glyphs: ["·".join(cit.frame(glyphs))],
        "the tall sign and the end": lambda glyphs: ["·".join(cit.tall_and_end(glyphs))],
        "the whole word": lambda glyphs: ["".join(glyphs)],
    }

    models = {}
    for name in LANGUAGES:
        words = read_text(name)
        half = len(words) // 2
        model = breaker.model_of(syllabled(words[:half]), KEPT)
        held = [syllable for syllable in syllabled(words[half:])[:WORDS] if syllable in model.index]
        models[name] = (model, breaker.plain_score(model, held), words, half)

    model, plain, words, half = models[LANGUAGES[0]]
    book = wrap.Book(lines, cit2.end_and_e_two)
    pairs = [pair for word in words for pair in wrap.syllables(word)]
    ends = ranked(lines, lambda glyphs: cit2.end_and_e_two(glyphs)[0])
    counts = ranked(lines, lambda glyphs: cit2.end_and_e_two(glyphs)[1])
    consonant_of = wrap.by_rank([consonant for consonant, _ in pairs], ends[: len({consonant for consonant, _ in pairs})])
    vowel_of = wrap.by_rank([vowel for _, vowel in pairs], counts)
    held = [pair for word in words[half:] for pair in wrap.syllables(word)][:WORDS]
    wrapped = book.wrapped([(consonant_of[consonant], vowel_of[vowel]) for consonant, vowel in held], rng, lambda cell: "ok" + "e" * int(cell[1][2:]) + cell[0][2:])
    stream = cit2.capped([unit for line in wrapped for word in line for unit in cells["the end and the count of e"](cit.glyphs_of(word.rstrip(wrap.MADE_UP)))], KEPT)
    truth = {f"{consonant_of[consonant][2:]}{vowel_of[vowel][2:]}": consonant + vowel for consonant, vowel in held}
    score, key = breaker.solve_strict(model, stream, rng)
    right = sum(key.get(unit) == truth.get(unit) for unit in stream) / len(stream)
    print(f"# check: the Latin herbal wrapped by W3, {len(stream)} words, {len(set(stream))} units; Latin syllables themselves {plain:.2f} bits")
    print(f"  strict solver: {score:.2f} bits a unit, {right:.0%} of units right (o and u share a count of e, so not all can be)")
    print(f"  reads: {' '.join(key.get(unit, '?') for unit in stream[:SHOWN])}")

    sys.stdout.flush()
    if only_check:
        return

    print(f"\n# the book, form {form}, hands 2 and 3: {sum(map(len, lines))} words")
    print("  bits a unit, strict solver, real order / shuffled order: " + ", ".join(f"{name.split('_')[0]} (itself {plain:.2f})" for name, (_, plain, _, _) in models.items()))
    for title, cell_of in cells.items():
        stream = cit2.capped(cit2.stream_of(lines, cell_of), KEPT)
        mixed = list(stream)
        rng.shuffle(mixed)
        shown = []
        for position, (name, (model, _, _, _)) in enumerate(models.items()):
            score, key = breaker.solve_strict(model, stream, rng)
            shuffled, _ = breaker.solve_strict(model, mixed, rng)
            shown.append(f"{score:.2f} / {shuffled:.2f}")
            if position == 0:
                reading = " ".join(key.get(unit, "?") for unit in stream[:SHOWN])
        print(f"\n## {title}: {len(set(stream))} units kept apart")
        print(f"  {'   '.join(shown)}")
        print(f"  the stream starts: {' '.join(stream[:24])}")
        print(f"  reads, Latin syllables: {reading}")
        sys.stdout.flush()


def syllabled(words: list[str]) -> list[str]:
    return [consonant + vowel for word in words for consonant, vowel in wrap.syllables(word)]


def ranked(lines: list[list[str]], unit_of) -> list[str]:
    counts: dict[str, int] = {}
    for line in lines:
        for word in line:
            unit = unit_of(cit.glyphs_of(word))
            counts[unit] = counts.get(unit, 0) + 1
    return sorted(counts, key=counts.get, reverse=True)


if __name__ == "__main__":
    main()
