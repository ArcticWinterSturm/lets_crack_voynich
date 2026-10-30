"""
Brute force over cipher mechanisms: which (language, mechanism) turns a real period text into Voynich B?

Every run enciphers a real text and scores the result with the fact sieve (facts.py). Grid:
- language: period sample groups,
- unit: letter, letter pair, syllable or word of the plaintext,
- homophones k per unit: every unit gets k Voynich-like words from the glyph model of gen_a.py,
- choice of homophone: random, or the one whose stem start fits the previous word's final glyph best
  (boundary lift measured on B, so the "sandhi" comes from the choice),
- nulls: share of inserted filler words,
- transposition: words shuffled inside each line or not.
The qo-/o- prefix of gallows stems is set by the previous final glyph in every run (a script convention).
Output follows the line and paragraph layout of Voynich B; the boundary context resets at every line start while the plaintext runs on.

Results go to data/bruteforce.tsv (round 1) or data/bruteforceN.tsv, one row per run, written as runs finish.
Round 2 refines around the round-1 optimum: stronger homophone choice (beta), more homophones, nulls that
sometimes copy the word two places back.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/bruteforce.py [round]
"""

from __future__ import annotations

import sys
import random
import itertools
from pathlib import Path
from gen_a import split
from facts import FACTS
from facts import score
from gen_a import glyph_model
from gen_a import sample_word
from gen_a import boundary_lift
from letter_hmm import normalize
from multiprocessing import Pool
from lexical_share import syllabify
from order_null import prefix_table
from lines import voynich_paragraphs
from period_battery import load_period_samples

LANGUAGES = ("italian", "latin", "occitan", "castilian", "catalan", "mhg", "oldczech", "venetian")
UNITS = ("letter", "pair", "syllable", "word")
HOMOPHONES = (1, 4, 16)
CHOICES = ("random", "fit")
NULLS = (0.0, 0.5)
TRANSPOSE = (False, True)
WORKERS = 10
ROUNDS = {
    1: (LANGUAGES, UNITS, HOMOPHONES, CHOICES, NULLS, TRANSPOSE, (2,), ("fresh",)),
    2: (("italian", "latin", "mhg"), ("letter", "pair"), (4, 8, 16), ("fit",), (0.5, 0.7), (False,), (2, 6), ("fresh", "copy2")),
}

Word = tuple[str, ...]


def main() -> None:
    round_number = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    output = Path("bruteforce.tsv" if round_number == 1 else f"bruteforce{round_number}.tsv")
    grid = list(itertools.product(*ROUNDS[round_number]))
    done = set()
    if output.exists():
        done = {tuple(line.split("\t")[:8]) for line in output.read_text().splitlines()[1:]}
    else:
        output.write_text("language\tunit\tk\tchoice\tnulls\ttranspose\tbeta\tnull_kind\tpassed\t" + "\t".join(f.name for f in FACTS) + "\n")
    todo = [g for g in grid if tuple(map(str, g)) not in done]
    print(f"{len(todo)} runs to do of {len(grid)}", flush=True)
    with Pool(WORKERS) as pool:
        for row in pool.imap_unordered(run, todo):
            with output.open("a") as out:
                out.write(row + "\n")
            print(row[:120], flush=True)


def units_of(words: list[str], unit: str) -> list[str]:
    words = [w for w in map(normalize, words) if w]
    if unit == "word":
        return words
    if unit == "syllable":
        return [s for w in words for s in syllabify(w)]
    if unit == "pair":
        return [w[i : i + 2] for w in words for i in range(0, len(w), 2)]
    return [c for w in words for c in w]


def run(config: tuple) -> str:
    results = score(encipher_text(config, random.Random(hash(config) % 2**32)))
    passed = sum(ok for _, ok in results.values())
    return "\t".join(map(str, config)) + f"\t{passed}\t" + "\t".join(f"{results[f.name][0]:.4f}" for f in FACTS)


def encipher_text(config: tuple, rng: random.Random) -> list[list[list[Word]]]:
    language, unit, k, choice, nulls, transpose, beta, null_kind = config
    template = voynich_paragraphs("B")
    tokens = [w for p in template for line in p for w in line]
    model = glyph_model(tokens)
    lift = boundary_lift(template)
    prefixes = prefix_table(template)
    stream = units_of(load_period_samples(Path("period"))[language], unit)
    needed = len(tokens)
    start = rng.randrange(max(1, len(stream) - needed))
    stream = stream[start : start + needed]

    used = set()
    homophones = {}

    def fresh() -> Word:
        while True:
            w = sample_word(model, rng)
            if w not in used:
                used.add(w)
                return w

    feed = iter(stream)

    def encipher(words: list[Word]) -> Word:
        last = words[-1][-1] if words else "^"
        if nulls and rng.random() < nulls:
            if null_kind == "copy2" and len(words) >= 2 and rng.random() < 0.05:
                return words[-2]
            return fresh() if rng.random() < 0.3 else sample_word(model, rng)
        u = next(feed, None) or rng.choice(stream)
        if u not in homophones:
            homophones[u] = [fresh() for _ in range(k)]
        return pick(homophones[u], last, choice, lift, beta, rng)

    paragraphs = []
    for p in template:
        paragraph = []
        for line in p:
            words: list[Word] = []
            for _ in line:
                words.append(encipher(words))
            if transpose:
                rng.shuffle(words)
            paragraph.append(prefixed(words, prefixes, rng))
        paragraphs.append(paragraph)
    return paragraphs


def pick(options: list[Word], last: str, choice: str, lift: dict, beta: float, rng: random.Random) -> Word:
    if choice == "random" or len(options) == 1:
        return rng.choice(options)
    weights = [lift.get((last, split(w)[1][0]), 0.2) ** beta for w in options]
    return rng.choices(options, weights=weights)[0]


def prefixed(words: list[Word], prefixes: dict, rng: random.Random) -> list[Word]:
    out = []
    for word in words:
        stem = split(word)[1]
        if stem[0] in ("k", "p"):
            last = out[-1][-1] if out else "^"
            options = prefixes.get((last, stem[0])) or prefixes[None, stem[0]]
            word = rng.choices(list(options), weights=list(options.values()))[0] + stem
        out.append(word)
    return out


if __name__ == "__main__":
    main()
