from __future__ import annotations

import re
import random
import itertools
from pathlib import Path
from variants import merge
from collections import Counter
from q_marker import read_lines
from kt_rule import entropy
from variants import FREE_VARIANTS
from markov_match import load_corpora
from variants import next_glyph_entropy
from kt_rule import held_out_accuracy
from kt_rule import adjusted_information

VOWELS = set("aeiouyáéíóúůýě")
UNITS = re.compile(r"c[ktpf]h|ch|i+|.")
PAGE = 280


def main() -> None:
    variants = dict(FREE_VARIANTS, sh="ch")
    voynich_lines = [
        [merge(w, variants) for w in line.words]
        for line in read_lines(Path("ZL3b-n.txt"))
        if line.locus_type == "P" and line.language == "B"
    ]
    czech = load_corpora()["Czech"][:40_000]
    czech_lines = [czech[i : i + 10] for i in range(0, len(czech), 10)]
    lama_lines = [[la_ma(w) for w in line] for line in czech_lines]

    candidates = [
        ("Czech: prefix ne-", czech_lines, prefix("ne")),
        ("Czech: ending -a", czech_lines, suffix("a")),
        ("Czech la/ma: prefix la-", lama_lines, prefix("la")),
        ("Voynich B: prefix qo-", voynich_lines, prefix("qo")),
        ("Voynich B: ending -ey", voynich_lines, suffix("ey")),
        ("Voynich B: ending -dy", voynich_lines, suffix("dy")),
        ("Voynich B: ending -ain", voynich_lines, suffix("ain")),
    ]
    predictors = {
        "previous word end": lambda o: o["previous_end"],
        "next word start": lambda o: o["next_start"],
        "rest of the word": lambda o: o["core"],
        "rest + both neighbours": lambda o: (o["core"], o["previous_end"], o["next_start"]),
    }

    print("can the element be predicted? held-out accuracy (always-majority baseline) / information explained")
    rng = random.Random(408)
    for name, lines, element in candidates:
        occurrences = collect(lines, element)
        train = [o for o in occurrences if o["page"] % 2 == 0]
        test = [o for o in occurrences if o["page"] % 2 == 1]
        base = Counter(o["choice"] for o in train).most_common(1)[0][0]
        base_accuracy = sum(1 for o in test if o["choice"] == base) / len(test)
        share = sum(o["choice"] for o in occurrences) / len(occurrences)
        total = entropy(Counter(o["choice"] for o in occurrences))
        print(f"\n  {name}  (in {share:.0%} of words; baseline {base_accuracy:.1%})")
        for label, predictor in predictors.items():
            accuracy = held_out_accuracy(train, test, predictor, base)
            information = adjusted_information(occurrences, predictor, rng) / total
            print(f"    {label:<24} {accuracy:6.1%}   {information:4.0%}")

    print("\n== Voynich B with qo- and -ey stripped (la/ma-style decoding)")
    stripped = [[strip(w) for w in line] for line in voynich_lines]
    before = [UNITS.findall(w) for line in voynich_lines for w in line]
    after = [UNITS.findall(w) for line in stripped for w in line if w]
    glyphs_before = sum(len(w) for w in before)
    glyphs_after = sum(len(w) for w in after)
    print(f"  glyphs removed: {1 - glyphs_after / glyphs_before:.0%}")
    print(f"  information per glyph: {next_glyph_entropy(before):.2f} -> {next_glyph_entropy(after):.2f} bit")
    distinct_before = len({w for line in voynich_lines for w in line})
    distinct_after = len({w for line in stripped for w in line if w})
    print(f"  distinct words: {distinct_before} -> {distinct_after}")
    for line in random.Random(7).sample(voynich_lines, 4):
        print("   " + " ".join(line))
        print("   " + " ".join(strip(w) or "∅" for w in line) + "\n")


def prefix(text: str):
    return lambda word: (word.startswith(text) and len(word) > len(text), word[len(text) :] if word.startswith(text) else word)


def suffix(text: str):
    return lambda word: (word.endswith(text) and len(word) > len(text), word[: -len(text)] if word.endswith(text) else word)


def la_ma(word: str) -> str:
    """
    Children's la/ma code: before every vowel insert "la" or "ma", alternating (ahoj -> laahmaoj).
    """
    output, pads = [], itertools.cycle(("la", "ma"))
    for letter in word:
        if letter in VOWELS:
            output.append(next(pads))
        output.append(letter)
    return "".join(output)


def strip(word: str) -> str:
    if word.startswith("qo"):
        word = word[2:]
    if word.endswith("ey"):
        word = word[:-2]
    return word


def collect(lines: list[list[str]], element) -> list[dict]:
    occurrences = []
    position = 0
    for line in lines:
        for i, word in enumerate(line):
            present, core = element(word)
            occurrences.append(
                {
                    "choice": present,
                    "core": core,
                    "previous_end": line[i - 1][-1:] if i > 0 else "#",
                    "next_start": line[i + 1][:1] if i + 1 < len(line) else "#",
                    "page": position // PAGE,
                }
            )
            position += 1
    return occurrences


if __name__ == "__main__":
    main()
