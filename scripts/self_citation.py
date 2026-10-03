"""
Timm & Schinner's self-citation hypothesis: was the text made by copying a recent word
and changing it a little?

For every word: is there a "near twin" (edit distance exactly 1) among the previous
WINDOW words? And an exact repeat? Both relative to the same page with its words shuffled.
Calibration: all period languages, their vowel-less writing (H14), and a self-citation
generator (every new word = a copy of one of the last 20 words with 0–2 random glyph edits).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/self_citation.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from forward import abjad
from period_battery import voynich_words
from period_battery import load_period_samples

WINDOW = 5
PAGE = 280
SHUFFLES = 5
LANGUAGES_WITH_ABJAD = ("italian", "latin", "mhg", "castilian")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(71)
    samples = load_period_samples(Path("period"))
    texts: dict[str, list[Word]] = {f"Voynich {k}": [tuple(w) for w in voynich_words(k)] for k in ("A", "B")}
    for language, words in samples.items():
        texts[language] = [tuple(w) for w in words]
        if language in LANGUAGES_WITH_ABJAD:
            texts[f"{language} H14"] = [tuple(abjad(w, final_forms=True)) for w in words]

    inventory = Counter(g for w in texts["Voynich B"] for g in w)
    texts["generator: self-citation"] = self_citation_text(texts["Voynich B"][:200], inventory, 25_000, rng)

    print(f"== within the previous {WINDOW} words: near twin (1 edit) and exact repeat, observed / shuffled within page")
    rows = []
    for name, words in texts.items():
        pages = [words[i : i + PAGE] for i in range(0, len(words), PAGE)]
        twin, repeat = rates(pages)
        null = [rates([rng.sample(p, len(p)) for p in pages]) for _ in range(SHUFFLES)]
        twin_null = statistics.mean(n[0] for n in null)
        repeat_null = statistics.mean(n[1] for n in null)
        rows.append((twin / twin_null, name, twin, twin_null, repeat / max(repeat_null, 1e-9), repeat))

    for lift, name, twin, twin_null, repeat_lift, repeat in sorted(rows, reverse=True):
        print(f"  {name:<26} near twin {twin:6.1%} vs {twin_null:6.1%}  ×{lift:5.2f}   exact repeat {repeat:6.1%}  ×{repeat_lift:5.2f}")


def rates(pages: list[list[Word]]) -> tuple[float, float]:
    twins = repeats = total = 0
    for page in pages:
        for i, word in enumerate(page):
            recent = page[max(0, i - WINDOW) : i]
            if not recent:
                continue

            total += 1
            twins += any(one_edit_apart(word, other) for other in recent)
            repeats += word in recent

    return twins / total, repeats / total


def one_edit_apart(a: Word, b: Word) -> bool:
    """
    Levenshtein distance exactly 1 (one substitution, insertion or deletion).
    """
    if a == b or abs(len(a) - len(b)) > 1:
        return False

    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1

    short, long_ = (a, b) if len(a) < len(b) else (b, a)
    for i in range(len(long_)):
        if long_[:i] + long_[i + 1 :] == short:
            return True
    return False


def self_citation_text(seed: list[Word], inventory: Counter, length: int, rng: random.Random) -> list[Word]:
    glyphs, weights = list(inventory), list(inventory.values())
    words = list(seed)
    while len(words) < length:
        word = list(rng.choice(words[-20:]))
        for _ in range(rng.choice((0, 1, 1, 2))):
            action = rng.choice(("substitute", "insert", "delete"))
            position = rng.randrange(len(word) + (action == "insert"))
            if action == "substitute" and word:
                word[min(position, len(word) - 1)] = rng.choices(glyphs, weights)[0]
            elif action == "insert":
                word.insert(position, rng.choices(glyphs, weights)[0])
            elif action == "delete" and len(word) > 1:
                del word[min(position, len(word) - 1)]
        words.append(tuple(word))

    return words


if __name__ == "__main__":
    main()
