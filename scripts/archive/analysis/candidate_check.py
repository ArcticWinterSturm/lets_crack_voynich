"""
Run every language-level test that discriminates candidates, for any corpus groups.

Groups are file-name prefixes in data/period (e.g. italian venetian lombardapoc sardinian);
each gets the same balanced sample as period_battery. Columns: share of vowel-final words,
share of -s and -t finals, share of n/l/r among consonant finals, adjacent ending agreement,
context-dependent prothesis (i-/e- before s + consonant: share after a consonant vs after a
vowel), word entropy, top-10 coverage and the Zipf top-20 length ratio. Voynich A and B are
printed as reference (for Voynich the prothesis column is o- before k-stems).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/candidate_check.py italian venetian ...
"""

from __future__ import annotations

import re
import sys
import math
import random
import statistics
from pathlib import Path
from collections import Counter
from collections import defaultdict
from endings import shuffled
from endings import same_ending_rate
from period_battery import voynich_words
from period_battery import load_period_samples

VOWELS = set("aeiouyàèéìíòóùáâêîôûäëïöüæœ")
S_CONSONANT = re.compile(r"^s[bcdfgklmnpqrtvz]")


def main() -> None:
    groups = sys.argv[1:] or ["italian", "venetian", "lombard", "northitalian", "occitan", "castilian"]
    samples = load_period_samples(Path("period"))
    rows = {}
    for language in ("A", "B"):
        words = ["".join(w) for w in voynich_words(language)]
        rows[f"Voynich {language}"] = measure(words, voynich_finals=True)
    for group in groups:
        if group not in samples:
            print(f"  (no files for {group})")
            continue
        rows[group] = measure(samples[group], voynich_finals=False)

    columns = ("vowel-final", "-s", "-t", "n/l/r of cons.", "agreement", "prothesis after C", "after V", "word entropy", "top-10", "Zipf ratio")
    print(f"  {'':<14}" + "".join(f"{c:>18}" for c in columns))
    for name, row in rows.items():
        print(f"  {name:<14}" + "".join(f"{row[c]:18.2f}" for c in columns))


def measure(words: list[str], voynich_finals: bool) -> dict[str, float]:
    vowels = {"y", "o", "a", "e"} if voynich_finals else VOWELS
    finals = Counter(w[-1] for w in words if w)
    total = sum(finals.values())
    consonant = {f: c for f, c in finals.items() if f not in vowels}
    consonant_total = sum(consonant.values()) or 1
    after_c, after_v = k_stem_prothesis(words) if voynich_finals else s_prothesis(words)
    return {
        "vowel-final": 1 - sum(consonant.values()) / total,
        "-s": finals["s"] / total,
        "-t": finals["t"] / total,
        "n/l/r of cons.": sum(consonant.get(f, 0) for f in "nlr") / consonant_total,
        "agreement": ending_agreement(words),
        "prothesis after C": after_c,
        "after V": after_v,
        "word entropy": word_entropy(words),
        "top-10": sum(c for _, c in Counter(words[:12_000]).most_common(10)) / min(len(words), 12_000),
        "Zipf ratio": zipf_ratio(words),
    }


def s_prothesis(words: list[str]) -> tuple[float, float]:
    """
    For stems s + consonant seen both with and without a prothetic i-/e-, the share of the prothetic form after a consonant-final and after a vowel-final word.
    """
    forms = defaultdict(set)
    for w in words:
        if len(w) > 3 and w[0] in "ie" and S_CONSONANT.match(w[1:]):
            forms[w[1:]].add("p")
        elif S_CONSONANT.match(w):
            forms[w].add("-")
    alternating = {s for s, f in forms.items() if len(f) == 2}
    counts = defaultdict(Counter)
    for previous, w in zip(words, words[1:]):
        prothetic = len(w) > 3 and w[0] in "ie" and w[1:] in alternating
        if prothetic or w in alternating:
            counts["C" if previous[-1] not in VOWELS else "V"]["p" if prothetic else "-"] += 1
    share = lambda c: c["p"] / sum(c.values()) if sum(c.values()) >= 20 else math.nan
    return share(counts["C"]), share(counts["V"])


def k_stem_prothesis(words: list[str]) -> tuple[float, float]:
    counts = defaultdict(Counter)
    for previous, w in zip(words, words[1:]):
        if w.startswith(("ok", "qok")) or w.startswith("k"):
            key = "C" if previous[-1] in "nrs" else "V" if previous[-1] == "o" else None
            if key:
                counts[key]["p" if w.startswith("ok") else "-"] += 1
    share = lambda c: c["p"] / sum(c.values()) if sum(c.values()) else math.nan
    return share(counts["C"]), share(counts["V"])


def ending_agreement(words: list[str]) -> float:
    rng = random.Random(1)
    tokens = [tuple(w) for w in words if w]
    pages = [tokens[i : i + 280] for i in range(0, len(tokens), 280)]
    observed, _ = same_ending_rate(pages, 1, 1)
    return observed / statistics.mean(same_ending_rate(shuffled(pages, rng), 1, 1)[0] for _ in range(5))


def word_entropy(words: list[str]) -> float:
    sample = words[:20_000]
    counts = Counter(sample)
    return -sum(c / len(sample) * math.log2(c / len(sample)) for c in counts.values())


def zipf_ratio(words: list[str]) -> float:
    counts = Counter(words)
    top = [w for w, _ in counts.most_common(20)]
    return (sum(len(w) for w in top) / 20) / (sum(len(w) for w in words) / len(words))


if __name__ == "__main__":
    main()
