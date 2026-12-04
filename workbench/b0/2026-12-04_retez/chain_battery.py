"""
What box.battery says of the chain of adjustments (a description, no registration, no verdict): the chain S1 = (runs
of e, ending) of a unit as a reading of the battery, and the same of two planted texts where the answer is known.

Reading   a section = a page, a word = a line, a place = an S1 symbol. The symbols are laid on the 17 places of the
          row by frequency: the most frequent symbol on the place of the most frequent class of Latin in the 17
          classes of the battery, and so on; the symbols from the seventeenth on share the last place.
Tests     box.battery.decrypt as it is, measure(shifts=False): A the trigram log-ratio of a period language against
          the pooled model (the best language, and Latin), C the Latin bits per letter after the free substitution
          place -> letter of the solver, E the share of letters inside Latin word forms after the text is run
          together and split. d1 to d3 compare WORDS with Latin word forms and a word here is a line, so they are
          printed and mean nothing.
Nulls     of the battery: `inside` (the symbols of every line in a new order) by measure(); and null a of
          chain_common (adjustments dealt among the words of the same stem within the page), which keeps the
          stems: A on DRAWS_A dealings, C on DRAWS_C.
Plants    chain_common.planted on B hand 2: `message` (Latin as ternary digits, a letter over three words) and
          `reduced` (a class of the letter per word).

Run from data/ (--text one of TEXTS):
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_retez OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "B hand 2" > results/2026-12-04_edit_sequence/battery_B_hand_2_run.txt
"""

from __future__ import annotations

import time
import argparse
import itertools

import numpy as np

import edit_common as edit
import chain_common as chains
from box import sources
from box.battery import models
from box.battery import decrypt

SEED = 120405
DRAWS_A = 40
DRAWS_C = 4
TEXTS = ("B hand 2", "B hand 3", "planted message", "planted reduced")
PLACES = decrypt.NP


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", choices=TEXTS, required=True)
    parser.add_argument("--inside-draws", type=int, default=decrypt.NULL_DRAWS)
    args = parser.parse_args()

    hand = "3" if args.text == "B hand 3" else "2"
    pages = sources.pages(language="B", hands=hand)
    latin = sources.corpora.texts("latin")[0]
    print(sources.banner(pages, latin.source))
    words = chains.words_of(edit.manuscript_corpus(f"B hand {hand}", pages))
    rng = np.random.default_rng(SEED)
    if args.text.startswith("planted"):
        letters = chains.latin_letters(next(sources.corpora.words("latin", only=latin.name)))
        digits = chains.message_digits(letters) if args.text == "planted message" else chains.reduced_digits(letters)
        words = chains.planted(words, digits, rng)
    chain = chains.chain_of(words, chains.MAIN_CHAIN)
    place = places_by_frequency(chain)
    reading = reading_of(words, place[chain.sym])
    print(
        f"\nTEXT {args.text} ({words.name}): {reading.letters()} symbols in {len(reading.words())} lines of"
        f" {len(reading.sections)} pages; {chain.size} S1 symbols on {PLACES} places"
    )

    started = time.perf_counter()
    battery = decrypt.measure(reading, null_draws=args.inside_draws, seed=SEED, shifts=False, null="inside")
    print(
        f"BATTERY against its null `inside` ({args.inside_draws} draws; A {decrypt.LANGUAGE_NULLS}): {time.perf_counter() - started:.0f} s"
    )
    for key, found in battery.measured.items():
        print(
            f"  {key:10s} {found.name:40s} value {found.value:+10.4f}  null mean {np.mean(found.nulls):+10.4f}  z {found.z:+.2f}"
        )
    print(f"  best language by z: {battery.best_language}; the substitution: {battery.solution.table()}")
    print(f"  the first forms of the split of the first page: {' '.join(battery.split.words[0][:40])}")

    started = time.perf_counter()
    lang = models.languages17()
    value = decrypt.languages(reading, "trigram", lang)[0].sum(0)
    dealt = [reading_of(words, place[chain.sym[chains.dealt_source(words, "page", rng)]]) for _ in range(DRAWS_A)]
    nulls = np.array([decrypt.languages(null, "trigram", lang)[0].sum(0) for null in dealt])
    z = np.array([decrypt.z_against(value[k], nulls[:, k]) for k in range(len(lang.names))])
    best = int(np.nanargmax(z))
    latin_at = lang.index("latin")
    print(f"AGAINST NULL a (stems kept; {DRAWS_A} dealings for A, {DRAWS_C} for C)")
    for title, k in (("A best language", best), ("A latin", latin_at)):
        print(
            f"  {title:16s} {lang.names[k]:14s} value {value[k]:+10.2f}  null mean {nulls[:, k].mean():+10.2f}  z {z[k]:+.2f}"
        )
    solved = [decrypt.solve(null, seed=SEED + 1 + k, shifts=False).per_letter for k, null in enumerate(dealt[:DRAWS_C])]
    own = battery.solution.per_letter
    print(
        f"  C Latin bits per letter: value {own:+.4f}  null a {np.mean(solved):+.4f} (each {', '.join(f'{x:+.4f}' for x in solved)})"
        f"  z {decrypt.z_against(own, np.array(solved)):+.2f}"
    )
    print(f"  {time.perf_counter() - started:.0f} s")


def places_by_frequency(chain: chains.Chain) -> np.ndarray:
    """Per symbol (numbered by frequency) its place: the place of the Latin class of the same rank, the rest the last."""
    lang = models.languages17()
    k = lang.index("latin")
    ranked = np.argsort(-(lang.d_uni[k] + lang.pooled_uni), kind="stable")
    return np.array([int(ranked[min(number, PLACES - 1)]) for number in range(chain.size)])


def reading_of(words: chains.Words, places: np.ndarray) -> decrypt.Reading:
    """A page is a section, a line a word of the reading."""
    sections = []
    at = np.arange(len(words.line))
    for _, page in itertools.groupby(at, key=lambda k: words.page[k]):
        lines = itertools.groupby(page, key=lambda k: words.line[k])
        sections.append([tuple(int(places[k]) for k in line) for _, line in lines])
    return decrypt.Reading(sections)


if __name__ == "__main__":
    main()
