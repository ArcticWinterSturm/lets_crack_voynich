"""
A first look at the question of RemoteFox of 9. 10. 2026 (remotefox_analyza_kola.md, the chapter of semantic
theories): if the whole text is enciphered, what is the cipher aid itself written in? Are the words on the
wheel of f57v written like the text of paragraphs, like the labels by drawings, like the texts written in
circles, or like none of them?

Words     The words of the wheel as we read it (f57v_words.words_of_wheel): the items of rings 1, 3 and 4 that
          are not marks, the words of the inscriptions of the centre and the word outside the circle. For
          every word how often the book writes it elsewhere and whether it is one word of the pattern.
Kinds     The rows of the corpus outside f57v, as written, without the words with an unreadable or a rare
          glyph: the text of paragraphs of hand 1 (the hand of the wheel) and of the other hands, the labels
          (all, and those of hand 1), the texts in circles and on rays.
Measures  For a list of words: the share that stands nowhere else in the book, the share that stands
          elsewhere more than FEW times, the share that is one word of the pattern (unglued.fits on the word
          with the free forms merged), the share that starts with o and with q, and the glyphs a word.
Beside    For the wheel and for each of its parts SAMPLES runs of as many words in a row of every kind (a run
          is a place in the book: neighbours in the order of the transliteration). A word of a run is
          counted elsewhere without the run itself. Printed: the value of the wheel, and for every kind the
          run at 5 %, the middle run and the run at 95 %, with the share of the runs that lie under the wheel.

It is a look, not a test: no planted answer, one form of the text (as written), and the measures were chosen
by me. Whether pieces this small tell the kinds apart is seen from how far the ranges of the kinds overlap.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_words_among_kinds.py > f57v_words_among_kinds_run.txt
"""

from __future__ import annotations

import random
import corpus
import unglued
import f57v_words
from collections import Counter

WHEEL = "f57v"
FEW = f57v_words.FEW
SAMPLES = 2000
SEED = 20261009
SMALLEST = 5
WHOLE = "the whole wheel"
KINDS = {
    "text, hand 1": lambda row: row.kind == "P" and row.hand == "1",
    "text, other hands": lambda row: row.kind == "P" and row.hand != "1",
    "labels": lambda row: row.kind == "L",
    "labels, hand 1": lambda row: row.kind == "L" and row.hand == "1",
    "circles and rays": lambda row: row.kind in "CR",
}


def main() -> None:
    rows = [row for row in corpus.tokens() if row.page != WHEEL and row.noise == "-"]
    elsewhere = Counter(row.written for row in rows)
    wheel: dict[str, list[str]] = {}
    for word, places in f57v_words.words_of_wheel().items():
        for place in places:
            wheel.setdefault(place, []).append(word)

    print("== the words of the wheel ==")
    for place, words in wheel.items():
        print(f"  {place}: {len(words)} words")
        for word in words:
            print(f"    {word:<12} elsewhere {elsewhere[word]:>4}   {'one word of the pattern' if fits(word) else 'outside the pattern'}")
    print()

    print(f"== the kinds: {', '.join(f'{kind} {sum(wanted(row) for row in rows)} words' for kind, wanted in KINDS.items())} ==\n")
    rng = random.Random(SEED)
    for place, words in {WHOLE: [word for found in wheel.values() for word in found], **wheel}.items():
        if len(words) < SMALLEST:
            continue

        own = measured(words, elsewhere, Counter())
        print(f"== {place}: {len(words)} words; under every measure the run at 5 %, the middle run, the run at 95 % and the share of runs under the wheel ==")
        print(f"  {'':<20}" + "".join(f"{name:>30}" for name in own))
        print(f"  {'the wheel':<20}" + "".join(f"{value:>30.2f}" for value in own.values()))
        for kind, wanted in KINDS.items():
            pool = [row.written for row in rows if wanted(row)]
            runs = []
            for _ in range(SAMPLES):
                start = rng.randrange(len(pool) - len(words))
                run = pool[start : start + len(words)]
                runs.append(measured(run, elsewhere, Counter(run)))

            shown = []
            for name, value in own.items():
                values = sorted(run[name] for run in runs)
                below = sum(found < value for found in values) / SAMPLES
                shown.append(f"{values[SAMPLES // 20]:.2f} {values[SAMPLES // 2]:.2f} {values[-SAMPLES // 20]:.2f} ({below:>4.0%})")
            print(f"  {kind:<20}" + "".join(f"{text:>30}" for text in shown))
        print()


def measured(words: list[str], elsewhere: Counter[str], own: Counter[str]) -> dict[str, float]:
    count = len(words)
    return {
        "stands nowhere else": sum(elsewhere[word] - own[word] == 0 for word in words) / count,
        f"elsewhere over {FEW} times": sum(elsewhere[word] - own[word] > FEW for word in words) / count,
        "one word of the pattern": sum(fits(word) for word in words) / count,
        "starts with o": sum(word.startswith("o") for word in words) / count,
        "starts with q": sum(word.startswith("q") for word in words) / count,
        "glyphs a word": sum(len(corpus.glyphs_of(word, False)) for word in words) / count,
    }


def fits(word: str) -> bool:
    return unglued.fits(corpus.glyphs_of(word, True))


if __name__ == "__main__":
    main()
