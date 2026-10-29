"""
Which side of the word boundary adapts: the end of the first word, or the start of the second?

Regressive (like Greek movable nu, French liaison): the same stem takes a different ending
depending on how the NEXT word starts. Progressive (like Celtic initial mutation): the same
word takes a different start depending on how the PREVIOUS word ends.

Both measured inside the same word type, so differences between words drop out: for every
occurrence of a stem that is seen with more than one variant, guess the variant from the
neighbour's boundary glyph; learned on even pages, scored on odd pages, against "always
this stem's most common variant". Score: share of the remaining errors that the neighbour removes.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/boundary_direction.py
"""

from __future__ import annotations

import unicodedata
from pathlib import Path
from collections import Counter
from collections import defaultdict
from period_battery import voynich_words
from period_battery import load_period_samples

PAGE = 280
MIN_EVIDENCE = 5
VOYNICH_PREFIXES = (("q", "o"), ("o",), ("y",), ("d",), ("s",))

Word = tuple[str, ...]
Split = tuple[Word, Word]


def main() -> None:
    samples = load_period_samples(Path("period"))
    greek = [tuple(unicodedata.normalize("NFD", c)[0] for c in w) for w in samples["greek"]]
    texts = {"Voynich A": [tuple(w) for w in voynich_words("A")], "Voynich B": [tuple(w) for w in voynich_words("B")], "greek": greek}
    for language in ("italian", "latin", "castilian", "mhg"):
        texts[language] = [tuple(w) for w in samples[language]]

    print("== error reduction from the neighbour, within the same word type (0 = neighbour says nothing)")
    print(f"  {'':<12}{'regressive: ending <- next start':>36}{'progressive: start <- previous end':>38}")
    for name, words in texts.items():
        regressive = within_type_gain(words, split_ending, lambda prev, nxt: nxt[0] if nxt else "#")
        progressive = within_type_gain(words, split_prefix, lambda prev, nxt: prev[-1] if prev else "#")
        print(f"  {name:<12}{regressive[0]:>24.1%}  (n={regressive[1]:6}){progressive[0]:>26.1%}  (n={progressive[1]:6})")


def split_ending(word: Word) -> Split | None:
    return (word[:-1], word[-1:]) if len(word) > 2 else None


def split_prefix(word: Word) -> Split | None:
    """
    Voynich: strip one of the known word-initial prefixes; other languages: the first letter.
    """
    for prefix in VOYNICH_PREFIXES:
        if word[: len(prefix)] == prefix and len(word) > len(prefix) + 1:
            return word[len(prefix) :], prefix

    return (word[1:], word[:1]) if len(word) > 2 else None


def within_type_gain(words: list[Word], split, neighbour) -> tuple[float, int]:
    """
    Guess a word's variant (ending or prefix) from its neighbour's boundary glyph, given its stem.
    """
    samples = []
    for index, word in enumerate(words):
        parts = split(word)
        if parts is None:
            continue

        previous = words[index - 1] if index > 0 else None
        following = words[index + 1] if index + 1 < len(words) else None
        stem, variant = parts
        parity = (index // PAGE) % 2
        samples.append((stem, variant, neighbour(previous, following), parity))

    variants_per_stem: dict[Word, set[Word]] = defaultdict(set)
    for stem, variant, _, _ in samples:
        variants_per_stem[stem].add(variant)
    samples = [s for s in samples if len(variants_per_stem[s[0]]) > 1]

    by_stem: dict[Word, Counter] = defaultdict(Counter)
    by_stem_and_neighbour: dict[tuple, Counter] = defaultdict(Counter)
    for stem, variant, clue, parity in samples:
        if parity == 0:
            by_stem[stem][variant] += 1
            by_stem_and_neighbour[stem, clue][variant] += 1

    test = [s for s in samples if s[3] == 1 and s[0] in by_stem]
    baseline = sum(by_stem[stem].most_common(1)[0][0] == variant for stem, variant, _, _ in test)
    informed = 0
    for stem, variant, clue, _ in test:
        table = by_stem_and_neighbour.get((stem, clue))
        if table is None or sum(table.values()) < MIN_EVIDENCE:
            table = by_stem[stem]
        informed += table.most_common(1)[0][0] == variant

    errors = len(test) - baseline
    return (informed - baseline) / errors if errors else 0.0, len(test)


if __name__ == "__main__":
    main()
