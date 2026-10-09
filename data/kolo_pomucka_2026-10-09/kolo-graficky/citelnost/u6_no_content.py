"""
What does the solver give a text that has the build of the words of the book and no content?

The recipe for a scribe of the project (scripts/gen_e.py, the content-free generator, seed 8) writes words built
as the words of language B with nothing behind them. Its text and the real text of language B (both in the
merged alphabet of the recipe: t as k, f as p, sh as ch, aiin as ain; lines.voynich_paragraphs) go through the
same unwrappings and the same strict solver against three languages. Where the recipe scores as the real text
does, the score of the real text is the build of its words and not a reading.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u6_no_content.py NAME [NAME ...]
"""

from __future__ import annotations

import sys
import random
import cit
import cit2
import breaker
from gen_e import BEST
from gen_e import generate
from lines import voynich_paragraphs

LANGUAGES = ("hebrew_yehuda_halevi_kuzari", "latin_herbarium_egerton747", "occitan_flamenca")
KEPT = 30
TRAINED = 300000


def main() -> None:
    template = voynich_paragraphs("B")
    texts = {"the book, language B": template, "the recipe with no content": generate(template, random.Random(8), *BEST)}
    unwrappings = cit2.unwrappings()
    models = {}
    for name in LANGUAGES:
        stream = breaker.language_stream(name, False)
        half = min(len(stream) // 2, TRAINED)
        model = breaker.model_of(stream[:half])
        models[name] = (model, breaker.plain_score(model, [letter for letter in stream[half : half + 21000] if letter in model.index]))

    print("bits a unit, strict solver: " + ", ".join(f"{name.split('_')[0]} (itself {plain:.2f})" for name, (_, plain) in models.items()))
    for name in sys.argv[1:]:
        print(f"\n## {name}")
        for title, text in texts.items():
            rng = random.Random(name)
            words = ["".join(word) for paragraph in text for line in paragraph for word in line]
            stream = cit2.capped([unit for word in words for unit in unwrappings[name](cit.glyphs_of(word))], KEPT)
            scores = [breaker.solve_strict(model, stream, rng)[0] for model, _ in models.values()]
            print(f"  {title:<28} {len(words)} words, {len(stream)} units, {len(set(stream))} different:  " + "   ".join(f"{score:.2f}" for score in scores))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
