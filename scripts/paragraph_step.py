"""
Is a paragraph an entry with its own content? (test proposed by the "typologist" agent, 2 Oct 2026)

In a collection of entries (plants, recipes) the vocabulary jumps at the boundary of an entry: two
neighbouring blocks of words inside one entry share more words than the last block of an entry and the
first block of the next one, at the same distance. A habit that drifts smoothly has no jump.
For every paragraph of at least 2 * BLOCK words and its successor of at least BLOCK words:
inside = shared word types between words 1..BLOCK and BLOCK+1..2*BLOCK counted from the paragraph END
(the last two blocks of the paragraph), across = shared types between the last block and the first block of
the next paragraph. Reported: mean inside, mean across, and their ratio (1.0 = no jump).

Voynich: paragraphs of A and B; to keep page layout out of it, all gallows are merged into one sign, the
first and the last word of every line are dropped, and both whole words and cores are tried.
The content-free generator gen_d on the same paragraphs. Every period text that keeps blank lines between
paragraphs (blocks of 30 to 400 words).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/paragraph_step.py
"""

from __future__ import annotations

import re
import random
import statistics
import unicodedata
from pathlib import Path
from gen_d import BEST
from gen_d import generate
from lines import voynich_paragraphs
from word_parts import split

BLOCK = 12
GALLOWS = {"k": "K", "t": "K", "p": "K", "f": "K", "ckh": "C", "cth": "C", "cph": "C", "cfh": "C"}


def main() -> None:
    print(f"  shared word types between two blocks of {BLOCK} words: inside a paragraph / across the boundary / ratio")
    for language in ("A", "B"):
        template = voynich_paragraphs(language)
        for label, source in (("as written", template), ("content-free generator", generate(template, random.Random(101), *BEST) if language == "B" else None)):
            if source is None:
                continue
            for name, view in (("whole words", lambda w: "".join(w)), ("cores", lambda w: "".join(split(w)[1]))):
                paragraphs = [[view(tuple(GALLOWS.get(g, g) for g in w)) for line in p for w in line[1:-1]] for p in source]
                show(f"Voynich {language}, {label}, {name}", step(paragraphs))
        mixed = [[view(tuple(GALLOWS.get(g, g) for g in w)) for line in p for w in line[1:-1]] for p in template]
        pool = [w for p in mixed for w in p]
        rng = random.Random(3)
        block = 600
        out = []
        for start in range(0, len(pool), block):
            chunk = pool[start : start + block]
            rng.shuffle(chunk)
            out += chunk
        it = iter(out)
        show(f"Voynich {language}, cores shuffled within 600 words", step([[next(it) for _ in p] for p in mixed]))

    rows = []
    for path in sorted(Path("period").glob("*.txt")):
        text = unicodedata.normalize("NFD", path.read_text(errors="ignore").lower())
        text = "".join(c for c in text if not unicodedata.combining(c))
        paragraphs = [re.findall(r"[^\W\d_]+", block) for block in text.split("\n\n")]
        paragraphs = [p for p in paragraphs if p]
        words = sum(map(len, paragraphs))
        if words < 15_000 or not 30 <= words / len(paragraphs) <= 400:
            continue
        result = step(paragraphs)
        if result[3] >= 40:
            rows.append((result[0] / max(result[1], 1e-9), path.stem, result))
    rows.sort()
    print(f"\n  {len(rows)} texts with paragraphs; ratio: minimum {rows[0][0]:.2f}, 5 % {rows[len(rows) // 20][0]:.2f}, median {statistics.median(r[0] for r in rows):.2f}, 95 % {rows[-len(rows) // 20][0]:.2f}")
    for ratio, name, result in rows[:6] + [r for r in rows if "herbar" in r[1] or "ricettario" in r[1] or "dioscorides" in r[1] or "platearius" in r[1] or "trotula" in r[1]]:
        show(name[:48], result)


def show(label: str, result: tuple[float, float, float, int]) -> None:
    print(f"     {label:<52}{result[0]:>6.2f} /{result[1]:>6.2f} /{result[0] / max(result[1], 1e-9):>6.2f}   ({result[3]} boundaries)")


def step(paragraphs: list[list[str]]) -> tuple[float, float, float, int]:
    inside, across = [], []
    for current, following in zip(paragraphs, paragraphs[1:]):
        if len(current) < 2 * BLOCK or len(following) < BLOCK:
            continue
        last = set(current[-BLOCK:])
        inside.append(len(last & set(current[-2 * BLOCK : -BLOCK])))
        across.append(len(last & set(following[:BLOCK])))
    if not inside:
        return 0.0, 0.0, 0.0, 0
    return statistics.fmean(inside), statistics.fmean(across), 0.0, len(inside)


if __name__ == "__main__":
    main()
