"""
Which languages and scripts lose adjacent-word ending agreement the way Voynich does?

Same measurement as endings.py (same-ending rate of neighbours with different cores,
observed / shuffled within page), over every corpus we have and over Italian and Latin
written in the simulated scripts of forward.py.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_languages.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from endings import shuffled
from forward import hypotheses
from endings import corpus_pages
from endings import voynich_pages
from endings import same_ending_rate
from markov_match import plain_words
from markov_match import load_corpora
from real_scripts import words_from_leipzig

WORDS = 14_000
PAGE = 280
DISTANCES = (1, 2, 3)
SHUFFLES = 10
SCRIPTS = (
    "H13 no vowels (abjad)",
    "H14 abjad + final letter forms",
    "H15 medieval contraction",
    "H16 abjad + finals + half the letters as 2 glyphs",
)


def main() -> None:
    rng = random.Random(7)
    texts = build_texts()

    for k in (1, 2):
        print(f"\n== ending = last {k} glyph(s); observed / shuffled, d = {DISTANCES}")
        rows = sorted(((profile(pages, k, rng), name) for name, pages in texts.items()), reverse=True)
        for lifts, name in rows:
            print(f"  {name:<16}" + "".join(f"{lift:7.2f}" for lift in lifts))


def build_texts() -> dict[str, list]:
    corpora = load_corpora()
    words = {name: corpora[name][:WORDS] for name in ("Latin", "Italian", "Spanish", "German", "Old Czech", "Czech")}
    for name, path in (
        ("Hungarian", "hungarian.txt"),
        ("Finnish", "finnish.txt"),
        ("Basque", "basque_gero.txt"),
        ("Occitan", "occitan.txt"),
        ("Catalan", "catalan.txt"),
    ):
        words[name] = plain_words(Path(path).read_text())[:WORDS]
    words["Hebrew"] = words_from_leipzig("heb_wikipedia_2021_10K", Path("hebrew.txt"), r"[א-ת]+", r"[֑-ׇ]")
    words["Arabic"] = words_from_leipzig("ara_wikipedia_2021_10K", Path("arabic.txt"), r"[ء-ي]+", r"[ً-ٰٟـ]")

    texts = {"Voynich A": voynich_pages("A"), "Voynich B": voynich_pages("B")}
    texts.update({name: corpus_pages(ws) for name, ws in words.items()})
    for language in ("Italian", "Latin"):
        transforms = hypotheses(language)
        for script in SCRIPTS:
            glyphs = transforms[script](words[language], random.Random(408))
            texts[f"{language} {script.split()[0]}"] = to_pages(glyphs)

    return texts


def to_pages(glyphs: list[list[str]]) -> list[list[tuple[str, ...]]]:
    words = [tuple(w) for w in glyphs if w]
    return [words[i : i + PAGE] for i in range(0, len(words), PAGE)]


def profile(pages: list, k: int, rng: random.Random) -> tuple[float, ...]:
    lifts = []
    for d in DISTANCES:
        observed, _ = same_ending_rate(pages, k, d)
        null = statistics.mean(same_ending_rate(shuffled(pages, rng), k, d)[0] for _ in range(SHUFFLES))
        lifts.append(observed / null)

    return tuple(lifts)


if __name__ == "__main__":
    main()
