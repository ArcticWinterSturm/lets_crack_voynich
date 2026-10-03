"""
Crib attack through the plants: one key glyph -> letter under which, on as many herbal pages as possible,
some word of the page reads as a name of the plant drawn there.

Plants and their medieval names: plants/identifications.tsv (docs/reserse/plant_identifications.md); only
identifications of confidence high or medium. Words of a page: paragraph text and labels, raw EVA glyphs;
for the first word of a line also the word without its first glyph (the line-initial extra letter). A page
word is compared with names of the same length only, letter by letter. Names are taken per language, as
written and as consonant skeletons (a script without vowels).

The key is any function glyph -> letter (several glyphs may share a letter), found by hill climbing.
Score = sum over pages of (best share of matching letters) cubed; also the number of pages with a full match.
Control: the same search with the plants dealt out to the pages at random (PERMUTATIONS times). A key that
means something must beat the keys found for wrong plants.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/crib_plants.py
"""

from __future__ import annotations

import csv
import random
import statistics
import unicodedata
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_HEADER
from multiprocessing import Pool

import numpy

PERMUTATIONS = 30
RESTARTS = 5
STEPS = 3000
LANGUAGES = ("names_latin", "names_italian", "names_german", "names_french_occitan_catalan", "names_greek", "names_arabic", "names_hebrew")
LETTERS = "abcdefghijklmnopqrstuvwxyz"
MIN_LENGTH = 4


def main() -> None:
    pages = page_words()
    plants = identifications()
    jobs = [(language, skeleton, pages, plants) for language in LANGUAGES + ("all",) for skeleton in (False, True)]
    with Pool(4) as pool:
        results = pool.map(run, jobs)
    print(f"  {'names':<34}{'pages':>6}{'score':>8}{'full':>6}   wrong plants: score mean / max, full mean / max   share of wrong-plant runs at least as good")
    for (language, skeleton, _, _), (folios, score, full, nulls, examples) in zip(jobs, results):
        label = language.replace("names_", "") + (", consonants only" if skeleton else "")
        null_scores = [n[0] for n in nulls]
        null_full = [n[1] for n in nulls]
        print(f"  {label:<34}{folios:>6}{score:>8.2f}{full:>6}   {statistics.fmean(null_scores):.2f} / {max(null_scores):.2f}, {statistics.fmean(null_full):.1f} / {max(null_full)}   {sum(n >= score for n in null_scores) / len(nulls):.2f}")
        if examples:
            print("       " + "; ".join(examples[:8]))


def run(job: tuple) -> tuple:
    language, skeleton, pages, plants = job
    rng = random.Random(f"{language}{skeleton}")
    names = {}
    for folio, rows in plants.items():
        found = set()
        for row in rows:
            for column in (LANGUAGES if language == "all" else (language,)):
                for name in row[column].split("|"):
                    for word in normalize(name).split():
                        if skeleton:
                            word = "".join(c for c in word if c not in "aeiouy")
                        if len(word) >= (3 if skeleton else MIN_LENGTH):
                            found.add(word)
        if found and folio in pages:
            names[folio] = sorted(found)
    folios = sorted(names)
    glyphs = sorted({g for f in folios for w in pages[f] for g in w})
    true = solve(folios, [names[f] for f in folios], pages, glyphs, rng, examples=True)
    nulls = []
    for _ in range(PERMUTATIONS):
        dealt = [names[f] for f in folios]
        rng.shuffle(dealt)
        nulls.append(solve(folios, dealt, pages, glyphs, rng)[:2])
    return len(folios), true[0], true[1], nulls, true[2]


def solve(folios: list[str], names: list[list[str]], pages: dict, glyphs: list[str], rng: random.Random, examples: bool = False) -> tuple:
    index = {g: i for i, g in enumerate(glyphs)}
    rows_g, rows_n, lengths, owner, labels = [], [], [], [], []
    for number, (folio, candidates) in enumerate(zip(folios, names)):
        by_length = {}
        for name in candidates:
            by_length.setdefault(len(name), []).append(name)
        for word in pages[folio]:
            for name in by_length.get(len(word), ()):
                rows_g.append([index[g] for g in word] + [0] * (16 - len(word)))
                rows_n.append([LETTERS.index(c) for c in name] + [-1] * (16 - len(name)))
                lengths.append(len(word))
                owner.append(number)
                labels.append((folio, "".join(word), name))
    if not rows_g:
        return 0.0, 0, []
    g = numpy.array(rows_g)
    n = numpy.array(rows_n)
    lengths = numpy.array(lengths)
    owner = numpy.array(owner)
    starts = numpy.flatnonzero(numpy.r_[True, owner[1:] != owner[:-1]])

    def evaluate(key: numpy.ndarray) -> tuple[float, numpy.ndarray]:
        share = (key[g] == n).sum(axis=1) / lengths
        return float((numpy.maximum.reduceat(share, starts) ** 3).sum()), share

    best_score, best_key = -1.0, None
    for _ in range(RESTARTS):
        key = numpy.array([rng.randrange(26) for _ in glyphs])
        current = evaluate(key)[0]
        for _ in range(STEPS):
            i, old = rng.randrange(len(glyphs)), None
            old = key[i]
            key[i] = rng.randrange(26)
            candidate = evaluate(key)[0]
            if candidate >= current:
                current = candidate
            else:
                key[i] = old
        if current > best_score:
            best_score, best_key = current, key.copy()
    score, share = evaluate(best_key)
    full = int((numpy.maximum.reduceat(share, starts) >= 0.999).sum())
    shown = []
    if examples:
        for start, stop in zip(starts, list(starts[1:]) + [len(share)]):
            best = start + int(share[start:stop].argmax())
            if share[best] >= 0.75:
                folio, word, name = labels[best]
                shown.append(f"{folio} {word}={name} ({share[best]:.2f})")
        shown.append("key: " + " ".join(f"{glyph}>{LETTERS[letter]}" for glyph, letter in zip(glyphs, best_key)))
    return score, full, shown


def normalize(name: str) -> str:
    plain = unicodedata.normalize("NFKD", name.lower())
    return "".join(c for c in plain if c in LETTERS or c == " ").strip()


def identifications() -> dict[str, list[dict]]:
    plants = {}
    with open("plants/identifications.tsv", encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["confidence"] in ("high", "medium"):
                plants.setdefault(row["folio"], []).append({column: row.get(column) or "" for column in LANGUAGES})
    return plants


def page_words() -> dict[str, list[tuple[str, ...]]]:
    pages = {}
    page = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page = header.group(1)
            continue
        locus = LOCUS.match(raw)
        if not locus:
            continue
        words = [tuple(GLYPHS.findall(w)) for w in tokenize(locus.group(6)) if "?" not in w]
        words = [w for w in words if w]
        if not words:
            continue
        found = pages.setdefault(page, set())
        found.update(w for w in words if 3 <= len(w) <= 16)
        if 3 <= len(words[0]) - 1 <= 16:
            found.add(words[0][1:])
    return {page: sorted(words) for page, words in pages.items()}


if __name__ == "__main__":
    main()
