"""
Does the stream of an unwrapping read in some language?

For every unwrapping named on the command line: the units of every word of the paragraph text of the chosen
hands, in the chosen form of the corpus, poured into one stream across spaces and line ends. The stream is given
to the substitution solver of the project (breaker.solve_strict, one unit one letter) and to the solver that lets
several units mean one letter (breaker.solve_loose), against a letter model with no spaces of each of nine
languages. Printed: bits a unit of the solved stream beside the bits a letter of the language itself (a stream
that reads lands at the language; the check u0 shows it), the solved text under the best language to be read by
eye, and the same stream in a shuffled order under that language (what a stream with no order gets).

A stream of two alphabets (units named S:, T:, E:, Q:) is also held against Latin and Italian written as forced
syllables consonant + vowel (wrap.forced_syllables), where the first alphabet would be the consonants and the
second the vowels, and against the letters of Latin, Italian and German marked by their place in a pair
(breaker.in_pairs), where each alphabet would be a substitution of its own. The loose solver does not read two
alphabets that take turns (u5_forward: 4 % right), so for such a stream only the strict numbers count.

All but the 30 most written units of a stream are made one unit. Nothing is merged otherwise.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u4_breaker.py FORM HANDS NAME [NAME ...]
FORM is stem, standing or bucket; HANDS is B (hands 2 and 3) or A (hand 1).
"""

from __future__ import annotations

import sys
import time
import random
import cit2
import wrap
import breaker
from lm_gain import read_text

LANGUAGES = (
    "latin_herbarium_egerton747",
    "italianmed_aldobrandino_libro_cura_malattie",
    "oldczech_bible_kladrubska_pentateuch",
    "enhg_rationale_divinorum_officiorum",
    "castilian_barrientos_suenos_adivinanza",
    "occitan_flamenca",
    "hebrew_yehuda_halevi_kuzari",
    "arabic_ibn_nafis_shamil",
    "greekvern_chronicle_of_morea",
)
SYLLABLED = ("latin_herbarium_egerton747", "italianmed_aldobrandino_libro_cura_malattie")
PAIRED = ("latin_herbarium_egerton747", "italianmed_aldobrandino_libro_cura_malattie", "enhg_rationale_divinorum_officiorum")
PAIRED_LETTERS = 44
KEPT = 30
TRAINED = 300000
SHOWN = 150


def main() -> None:
    form, hands, names = sys.argv[1], sys.argv[2], sys.argv[3:]
    lines = cit2.text_lines(form, cit2.HANDS[hands])
    unwrappings = cit2.unwrappings()
    models = {name: language_model(breaker.language_stream(name, False)) for name in LANGUAGES}
    syllabled = {name: language_model(wrap.forced_syllables(read_text(name))) for name in SYLLABLED}
    paired = {name: language_model(breaker.in_pairs(breaker.language_stream(name, False)), PAIRED_LETTERS) for name in PAIRED}
    print(f"# form {form}, hands {hands}: {len(lines)} lines, {sum(map(len, lines))} words")
    for name in names:
        started = time.time()
        rng = random.Random(name)
        stream = cit2.capped(cit2.stream_of(lines, unwrappings[name]), KEPT)
        most = sorted(set(stream), key=stream.count, reverse=True)
        print(f"\n## {name}: {len(stream)} units, {len(most)} different")
        print(f"  most written, in order: {' '.join(most[:14])}")
        print(f"  the stream starts: {' '.join(stream[:40])}")
        solved_against(models, stream, rng, "letters of the language")
        if all(len(unit) > 1 and unit[1] == ":" for unit in most if unit != "…"):
            solved_against(syllabled, stream, rng, "the language as forced syllables, consonant + vowel", loose=False)
            solved_against(paired, stream, rng, "the letters of the language marked by their place in a pair", loose=False)
        print(f"  ({time.time() - started:.0f} s)")
        sys.stdout.flush()


def language_model(stream: list[str], letters: int = breaker.LETTERS) -> tuple:
    half = min(len(stream) // 2, TRAINED)
    half -= half % 2
    model = breaker.model_of(stream[:half], letters)
    held = [letter for letter in stream[half : half + 21000] if letter in model.index]
    return model, breaker.plain_score(model, held)


def solved_against(models: dict[str, tuple], stream: list[str], rng: random.Random, title: str, loose: bool = True) -> None:
    print(f"  against {title}: bits a unit, strict{' / loose' if loose else ''} (the language itself)")
    best = {}
    first = None
    for name, (model, plain) in models.items():
        solved = {"strict": breaker.solve_strict(model, stream, rng)}
        if loose:
            solved["loose"] = breaker.solve_loose(model, stream, rng)
        print(f"    {name[:44]:<46} {' / '.join(f'{score:.2f}' for score, _ in solved.values())}   ({plain:.2f})")
        first = first or (name, solved["strict"][1])
        for kind, (score, key) in solved.items():
            if kind not in best or score - plain < best[kind][0]:
                best[kind] = (score - plain, name, key)

    print(f"    reads, strict, {first[0][:30]}: {''.join(first[1].get(unit, '?')[0] for unit in stream[:SHOWN])}")
    for kind, (_, name, key) in best.items():
        print(f"    reads, {kind}, {name[:30]}: {''.join(key.get(unit, '?')[0] for unit in stream[:SHOWN])}")
    _, name, _ = best["strict"]
    mixed = list(stream)
    rng.shuffle(mixed)
    score, _ = breaker.solve_strict(models[name][0], mixed, rng)
    print(f"    the same units in a shuffled order, strict, {name[:30]}: {score:.2f}")


if __name__ == "__main__":
    main()
