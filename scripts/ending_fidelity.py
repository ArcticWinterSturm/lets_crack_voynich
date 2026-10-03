"""
Does a rare stem keep its ending when it comes back on another sheet? (test proposed by the "coder" agent)

A word of a language owns its ending class (a root has its gender, its declension); under filler the ending
follows the page. For stems with 2 to 6 occurrences and at least MIN_STEM glyphs, all pairs of occurrences
standing in different blocks of BLOCK words (a sheet is about 1100 words): the share of pairs with the same
ending, divided by the share expected if endings were dealt independently of the stem (pairs of different
rare stems from different blocks). 1.0 = the stem does not own its ending.
The same with the beginning (prefix) in place of the ending, and for frequent stems (20+ occurrences).

Voynich by hand (prefix, core, ending of word_parts.py); the content-free generator; every period text with
the crude cut (stem = the word without its last two letters, ending = the last two letters; beginning =
first letter, stem = the rest).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_fidelity.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from gen_d import BEST
from gen_d import generate
from lines import voynich_paragraphs
from pages import voynich_pages
from word_parts import split
from lm_gain import read_text
from collections import defaultdict
from multiprocessing import Pool

BLOCK = 1100
MIN_STEM = 3
SIZE = 30_000


def main() -> None:
    pages = voynich_pages()
    print(f"  same ending in two occurrences of one stem on different sheets, times the chance rate (rare stems 2–6 | frequent stems 20+); the same for the beginning")
    print(f"  {'':<40}{'ending rare':>13}{'frequent':>10}{'beginning rare':>16}{'frequent':>10}{'pairs':>8}")
    for hand in ("1", "2", "3"):
        words = [w for p in pages if p.hand == hand for w in p.words]
        show(f"Voynich hand {hand}", fidelity([parts(w) for w in words]))
    template = voynich_paragraphs("B")
    show("Voynich B", fidelity([parts(w) for p in template for line in p for w in line]))
    for seed in (101, 7):
        fake = generate(template, random.Random(seed), *BEST)
        show(f"content-free generator, seed {seed}", fidelity([parts(w) for p in fake for line in p for w in line]))
    rng = random.Random(5)
    mixed = [parts(w) for p in template for line in p for w in line]
    endings = [m[2] for m in mixed]
    out = []
    for start in range(0, len(mixed), 300):
        chunk = endings[start : start + 300]
        rng.shuffle(chunk)
        out += chunk
    show("Voynich B, endings dealt anew inside 300 words", fidelity([(m[0], m[1], e) for m, e in zip(mixed, out)]))

    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    for name, pick in (("minimum", min), ("5 %", lambda c: sorted(c)[len(c) // 20]), ("median", statistics.median), ("95 %", lambda c: sorted(c)[-len(c) // 20])):
        show(f"{len(rows)} texts, {name}", [pick([r[0][k] for r in rows]) for k in range(5)])

    print("\n  the same with one cut for everything (first glyph / middle / last two glyphs), as the share of the possible agreement above chance")
    for hand in ("1", "2", "3"):
        words = [w for p in pages if p.hand == hand for w in p.words]
        show(f"Voynich hand {hand}, crude cut", fidelity([crude(w) for w in words], share=True))
    for name, pick in (("5 %", lambda c: sorted(c)[len(c) // 20]), ("median", statistics.median), ("95 %", lambda c: sorted(c)[-len(c) // 20])):
        show(f"{len(rows)} texts, {name}", [pick([r[1][k] for r in rows]) for k in range(5)])
    for wanted in ("hebrew_rashi_torah", "latin_platearius_practica", "italian_anonimo_romano_cronica", "arabic_damiri_hayat_hayawan", "mhg_admonter_benediktinerregel"):
        for r in rows:
            if r[2] == wanted:
                show(wanted[:38], r[1])


def parts(word: tuple[str, ...]) -> tuple[str, str, str]:
    prefix, core, ending = split(word)
    return "".join(prefix), "".join(core), "".join(ending)


def show(label: str, values: list[float]) -> None:
    print(f"  {label:<40}{values[0]:>13.2f}{values[1]:>10.2f}{values[2]:>16.2f}{values[3]:>10.2f}{int(values[4]):>8}")


def fidelity(words: list[tuple[str, str, str]], share: bool = False) -> list[float]:
    """
    With `share`: (agreement - chance) / (1 - chance), the part of the possible agreement above chance that is reached.
    """
    words = words[:SIZE]
    out = []
    pairs = 0
    for slot in (2, 0):
        places = defaultdict(list)
        for index, word in enumerate(words):
            stem = word[1] if slot == 2 else word[1] + "|" + word[2]
            if len(word[1]) >= MIN_STEM:
                places[stem].append((index // BLOCK, word[slot]))
        for low, high in ((2, 6), (20, 10**9)):
            same = total = 0
            pool = Counter()
            for occurrences in places.values():
                if not low <= len(occurrences) <= high:
                    continue
                for block, value in occurrences:
                    pool[value] += 1
                for i in range(len(occurrences)):
                    for j in range(i + 1, len(occurrences)):
                        if occurrences[i][0] != occurrences[j][0]:
                            total += 1
                            same += occurrences[i][1] == occurrences[j][1]
            size = sum(pool.values())
            chance = sum((c / size) ** 2 for c in pool.values()) if size else 1.0
            rate = same / total if total else 0.0
            out.append((rate - chance) / max(1 - chance, 1e-9) if share and total else (rate / chance if total else 0.0))
            if slot == 2 and low == 2:
                pairs = total
    return out + [pairs]


def crude(word) -> tuple[str, str, str]:
    return "".join(word[:1]), "".join(word[1:-2]), "".join(word[1:][-2:])


def scan(path: Path) -> tuple[list[float], list[float], str] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    cut = [crude(w) for w in words[:SIZE]]
    return fidelity(cut), fidelity(cut, share=True), path.stem


if __name__ == "__main__":
    main()
