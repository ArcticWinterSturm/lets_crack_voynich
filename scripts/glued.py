"""
H17: a European language written the Hebrew way, short function words glued to the next word.

Short words (up to 2 or 3 letters: articles, prepositions, conjunctions) are written
as a prefix of the following word ("di la casa" -> "dilacasa"), optionally without
vowels and with final letter forms (H14). Measured: distance of the 12-feature
fingerprint to Voynich B, how much the previous word governs the last vs the first
glyph of a word, and adjacent-word ending agreement.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glued.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from forward import abjad
from collections import Counter
from forward import FEATURES
from endings import shuffled
from forward import fingerprint
from ending_government import key
from ending_government import entropy
from endings import same_ending_rate
from ending_government import top_words
from period_battery import voynich_words
from ending_government import excess_information
from period_battery import load_period_samples

LANGUAGES = ("italian", "latin", "castilian", "occitan", "mhg", "oldczech")
PAGE = 280

Word = list[str]


def main() -> None:
    rng = random.Random(31)
    samples = load_period_samples(Path("period"))
    texts: dict[str, list[Word]] = {"Voynich B": voynich_words("B"), "Voynich A": voynich_words("A")}
    for language in LANGUAGES:
        words = samples[language]
        texts[f"{language}"] = [list(w) for w in words]
        texts[f"{language} H14"] = [abjad(w, final_forms=True) for w in words]
        for limit in (2, 3):
            glued = glue(words, limit)
            texts[f"{language} glued<={limit}"] = [list(w) for w in glued]
            texts[f"{language} glued<={limit} H14"] = [abjad(w, final_forms=True) for w in glued]

    prints = {name: fingerprint(words) for name, words in texts.items()}
    spread = {f: (max(p[f] for p in prints.values()) - min(p[f] for p in prints.values())) or 1.0 for f in FEATURES}
    target = prints["Voynich B"]
    distance = lambda p: sum(abs(p[f] - target[f]) / spread[f] for f in FEATURES) / len(FEATURES)

    print(f"  {'':<28}{'to B':>7}{'len':>6}{'len_sd':>7}{'bits':>6}{'rigid':>6}{'hapax':>6}{'bnd_mi':>7}{'->last':>8}{'->first':>8}{'first/last':>11}{'agree':>7}")
    for name, words in texts.items():
        p = prints[name]
        last, first = governance(words, rng)
        agree = ending_agreement(words, rng)
        print(
            f"  {name:<28}{distance(p):7.3f}{p['glyphs_per_word']:6.2f}{p['word_length_sd']:7.2f}{p['bits_per_glyph']:6.2f}"
            f"{p['positional_rigidity']:6.2f}{p['hapax_share']:6.2f}{p['boundary_mi']:7.2f}"
            f"{last:8.1%}{first:8.1%}{first / max(last, 1e-4):11.1f}{agree:7.2f}"
        )


def glue(words: list[str], limit: int) -> list[str]:
    """
    Attach every run of words of at most `limit` letters to the front of the next longer word.
    """
    output, pending = [], ""
    for word in words:
        if len(word) <= limit:
            pending += word
            continue

        output.append(pending + word)
        pending = ""

    return output


def governance(words: list[Word], rng: random.Random) -> tuple[float, float]:
    """
    Share of the entropy of the last / first glyph of a word explained by the identity of the previous word.
    """
    tokens = [tuple(w) for w in words if len(w) > 1]
    top = top_words(tokens)
    bucket = lambda w: key(w) if key(w) in top else "<other>"
    pairs = list(zip(tokens, tokens[1:]))
    to_last = [(bucket(a), b[-1]) for a, b in pairs]
    to_first = [(bucket(a), b[0]) for a, b in pairs]
    last = excess_information(to_last, rng) / 1000 / entropy(Counter(e for _, e in to_last))
    first = excess_information(to_first, rng) / 1000 / entropy(Counter(s for _, s in to_first))
    return last, first


def ending_agreement(words: list[Word], rng: random.Random) -> float:
    tokens = [tuple(w) for w in words if w]
    pages = [tokens[i : i + PAGE] for i in range(0, len(tokens), PAGE)]
    observed, _ = same_ending_rate(pages, 1, 1)
    null = statistics.mean(same_ending_rate(shuffled(pages, rng), 1, 1)[0] for _ in range(10))
    return observed / null


if __name__ == "__main__":
    main()
