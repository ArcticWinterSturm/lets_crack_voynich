"""
Unit test for every fixed cipher: repeated phrases must survive.

Any scheme that writes the same piece of plain text the same way each time (substitution of letters,
syllables or words, with or without a table, abbreviation by rule) keeps repeated phrases repeated. Counted
in the first SIZE words: runs of 3, 4, 5 and 6 words that occur at least twice (number of positions covered
by a repeated run, per 1000 words), and the same without regard to spaces: glyph strings of 12, 16 and 20
symbols that occur twice.

Voynich by hand (raw EVA and with free variants merged); every period text; a text under a homophonic
letter cipher with 2 and 4 spellings per letter chosen at random (how much randomness removes repeats).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/repeats.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from pages import voynich_pages
from extra_letter import read
from lm_gain import read_text
from multiprocessing import Pool

SIZE = 10_000
WORD_RUNS = (3, 4, 5, 6)
GLYPH_RUNS = (12, 16, 20)


def main() -> None:
    print(f"  positions per 1000 inside a run that occurs twice; first {SIZE} words")
    print(f"  {'':<44}" + "".join(f"{str(n) + ' words':>10}" for n in WORD_RUNS) + "".join(f"{str(n) + ' glyphs':>11}" for n in GLYPH_RUNS))
    raw = {}
    for language, paragraph in read():
        raw.setdefault(language, []).extend(tuple(w) for line in paragraph for w in line)
    for language in ("A", "B"):
        show(f"Voynich {language}, raw EVA", measure(raw[language][:SIZE]))
    pages = voynich_pages()
    for hand in ("1", "2", "3"):
        show(f"Voynich hand {hand}, variants merged", measure([w for p in pages if p.hand == hand for w in p.words][:SIZE]))

    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    for index, label in ((0, "texts"), (1, "texts, 2 random spellings per letter"), (2, "texts, 4 random spellings per letter")):
        for name, pick in (("minimum", min), ("5 %", lambda c: sorted(c)[len(c) // 20]), ("median", statistics.median)):
            show(f"{len(rows)} {label}, {name}", [pick([r[index][k] for r in rows]) for k in range(len(WORD_RUNS) + len(GLYPH_RUNS))])


def show(label: str, values: list[float]) -> None:
    print(f"  {label:<44}" + "".join(f"{v:>10.1f}" for v in values[: len(WORD_RUNS)]) + "".join(f"{v:>11.1f}" for v in values[len(WORD_RUNS) :]))


def measure(words: list[tuple]) -> list[float]:
    out = [covered(words, n) for n in WORD_RUNS]
    glyphs = [g for w in words for g in w]
    return out + [covered(glyphs, n) for n in GLYPH_RUNS]


def covered(items: list, n: int) -> float:
    counts = Counter(tuple(items[i : i + n]) for i in range(len(items) - n + 1))
    inside = [False] * len(items)
    for i in range(len(items) - n + 1):
        if counts[tuple(items[i : i + n])] > 1:
            for k in range(i, i + n):
                inside[k] = True
    return 1000 * sum(inside) / len(items)


def scan(path: Path) -> tuple[list[float], list[float], list[float]] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    words = [tuple(w) for w in words[:SIZE]]
    rng = random.Random(path.stem)
    return measure(words), measure(homophones(words, 2, rng)), measure(homophones(words, 4, rng))


def homophones(words: list[tuple], spellings: int, rng: random.Random) -> list[tuple]:
    return [tuple(f"{c}{rng.randrange(spellings)}" for c in w) for w in words]


if __name__ == "__main__":
    main()
