from __future__ import annotations

import re
import math
import random
from pathlib import Path
from markov_match import BLOCK
from markov_match import Block
from markov_match import match
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import tokenize
from collections import Counter
from substitute import translate
from q_marker import PAGE_HEADER
from merge_test import interleave
from substitute import BigramModel
from markov_match import plain_words
from markov_match import load_corpora
from kt_rule import held_out_accuracy
from kt_rule import adjusted_information
from merge_test import interleaved_voynich_b

RUNS = re.compile(r"c[ktpf]h|[cs]h|i+|.")
FREE_VARIANTS = {"t": "k", "f": "p", "cth": "ckh", "cfh": "cph", "ii": "i", "iii": "i", "iiii": "i"}


def main() -> None:
    sh_passes = report_coin_test(Path("ZL3b-n.txt"), ("ch", "sh"))
    variants = dict(FREE_VARIANTS)
    if sh_passes:
        variants["sh"] = "ch"
    print(f"merging: {variants}")

    even, odd = interleaved_voynich_b()
    merged_even = [merge(w, variants) for w in even]
    merged_odd = [merge(w, variants) for w in odd]

    print("\n== information per glyph (conditional entropy of the next glyph, word gaps included)")
    corpora = load_corpora()
    for name in ("Latin", "Czech"):
        print(f"  {name:<22} {next_glyph_entropy([list(w) for w in corpora[name][:23_000]]):.2f} bit")
    print(f"  {'Voynich B raw':<22} {next_glyph_entropy([RUNS.findall(w) for w in even + odd]):.2f} bit")
    print(f"  {'Voynich B merged':<22} {next_glyph_entropy([RUNS.findall(w) for w in merged_even + merged_odd]):.2f} bit")

    print("\n== Voynich B halves (even vs odd pages): top 50 / all shared paired correctly")
    for label, (a, b) in (("raw", (even, odd)), ("merged", (merged_even, merged_odd))):
        top50, shared = self_match(a, b)
        print(f"  {label:<8} {top50:4.0%} {shared:4.0%}")

    print("\n== 'translation' into each language: how language-like the word order is (bits per word pair)")
    targets = {name: corpora[name] for name in ("Latin", "Italian", "Spanish", "Czech")}
    targets["Hungarian"] = plain_words(Path("hungarian.txt").read_text())
    targets["Finnish"] = plain_words(Path("finnish.txt").read_text())
    targets["Basque"] = plain_words(Path("basque_gero.txt").read_text())
    rng = random.Random(408)
    shuffled_even = rng.sample(merged_even, len(merged_even))
    shuffled_odd = rng.sample(merged_odd, len(merged_odd))
    print(f"  {'target':<10} {'real text':>10} {'Voynich raw':>12} {'merged':>8} {'shuffled':>9}")
    for name, words in targets.items():
        target_even, target_odd = interleave(words)
        target = Block.from_words(name, target_even[:BLOCK])
        model = BigramModel(target, target_even[:BLOCK])
        scores = [model.gain(target_odd[:BLOCK])]
        for source_even, source_odd in ((even, odd), (merged_even, merged_odd), (shuffled_even, shuffled_odd)):
            source = Block.from_words("voynich", source_even[:BLOCK])
            mapping, _ = match(source, target)
            scores.append(model.gain(translate(source_odd[:BLOCK], source, target, mapping)))
        print(f"  {name:<10} {scores[0]:+10.2f} {scores[1]:+12.2f} {scores[2]:+8.2f} {scores[3]:+9.2f}")


def merge(word: str, variants: dict[str, str]) -> str:
    return "".join(variants.get(unit, unit) for unit in RUNS.findall(word))


def report_coin_test(transcription: Path, targets: tuple[str, str]) -> bool:
    """
    Same test as for k/t: can anything around the glyph predict which of the two is written?

    Returns:
        True when no factor beats "always the majority" on held-out pages by more
        than one percentage point, i.e. the choice looks free.
    """
    occurrences = collect(transcription, targets)
    train = [o for o in occurrences if o["page_index"] % 2 == 0]
    test = [o for o in occurrences if o["page_index"] % 2 == 1]
    base = Counter(o["choice"] for o in train).most_common(1)[0][0]
    base_accuracy = sum(1 for o in test if o["choice"] == base) / len(test)
    total = entropy(Counter(o["choice"] for o in occurrences))
    print(f"== coin test {'/'.join(targets)}: {dict(Counter(o['choice'] for o in occurrences))}, always '{base}' {base_accuracy:.1%}")

    rng = random.Random(408)
    best = base_accuracy
    for label in ("left", "right", "frame", "previous_word", "next_word", "scribe", "language"):
        factor = lambda o, label=label: o[label]
        accuracy = held_out_accuracy(train, test, factor, base)
        information = adjusted_information(occurrences, factor, rng) / total
        best = max(best, accuracy)
        print(f"  {label:<14} held-out {accuracy:6.1%}   information {information:4.0%}")

    return best - base_accuracy <= 0.01


def collect(transcription: Path, targets: tuple[str, str]) -> list[dict]:
    occurrences = []
    page_vars: dict[str, str] = {}
    page_order: dict[str, int] = {}
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page_vars = dict(PAGE_VAR.findall(header.group(2)))
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue

        page = locus.group(1)
        page_order.setdefault(page, len(page_order))
        words = tokenize(locus.group(6))
        for i, word in enumerate(words):
            units = RUNS.findall(word)
            for j, unit in enumerate(units):
                if unit not in targets:
                    continue

                occurrences.append(
                    {
                        "choice": unit,
                        "left": units[j - 1] if j > 0 else "#",
                        "right": units[j + 1] if j + 1 < len(units) else "#",
                        "frame": "".join(units[:j]) + "_" + "".join(units[j + 1 :]),
                        "previous_word": words[i - 1] if i > 0 else "#",
                        "next_word": words[i + 1] if i + 1 < len(words) else "#",
                        "scribe": page_vars.get("H", "?"),
                        "language": page_vars.get("L", "?"),
                        "page_index": page_order[page],
                    }
                )
    return occurrences


def next_glyph_entropy(words: list[list[str]]) -> float:
    stream = ["#"]
    for word in words:
        stream.extend(word)
        stream.append("#")

    pairs = Counter(zip(stream, stream[1:]))
    previous = Counter(stream[:-1])
    n = len(stream) - 1
    return -sum(c / n * math.log2(c / previous[a]) for (a, _), c in pairs.items())


def self_match(even: list[str], odd: list[str]) -> tuple[float, float]:
    a = Block.from_words("even", even[:BLOCK])
    b = Block.from_words("odd", odd[:BLOCK])
    mapping, _ = match(a, b)
    shared = [i for i, word in enumerate(a.vocabulary) if word in b.index]
    correct = {i for i in shared if b.vocabulary[mapping[i]] == a.vocabulary[i]}
    top50 = [i for i in shared if i < 50]
    return sum(1 for i in top50 if i in correct) / len(top50), len(correct) / len(shared)


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


if __name__ == "__main__":
    main()
