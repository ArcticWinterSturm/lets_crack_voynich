"""
Hypothesis (a): a text without readable content, made by a simple procedure. Does it pass the fact sieve?

No Voynich word list is used. Word shapes come from a glyph trigram model trained on Voynich B word tokens
(the script's spelling rules). A global lexicon of generated words gets Zipf weights by the model's
probability rank; every paragraph draws its own small lexicon (topic) from it plus a few fresh words.
Inside a line each word is drawn from the paragraph lexicon or the global one, reweighted by how well its
first glyph follows the previous word's last glyph (a glyph-level rule, measured on B), gallows stems get
the qo-/o- prefix by the previous final glyph, and with a small probability the word from two places back
is repeated. Line lengths copy Voynich B.

Scored with facts.py; the two sequence facts added last (word-bigram gain, ABA) were not used for tuning.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/gen_a.py
"""

from __future__ import annotations

import math
import random
from facts import FACTS
from facts import score
from order_null import split
from collections import Counter
from collections import defaultdict
from order_null import prefix_table
from lines import voynich_paragraphs

GLOBAL = 3000
ZIPF = 0.9
LOCAL = 50
FRESH = 40
LOCAL_SHARE = 0.45
ABA = 0.012

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(101)
    template = voynich_paragraphs("B")
    text = generate(template, rng)
    results = score(text)
    reference = score(template)
    for fact in FACTS:
        value, ok = results[fact.name]
        print(f"  {fact.name:<34}{f'{fact.low:g}–{fact.high:g}':>14}{value:10.3f} {'ok' if ok else 'NO'}   (B {reference[fact.name][0]:.3f})")
    print(f"  passed {sum(ok for _, ok in results.values())}/{len(FACTS)}")


def generate(template: list[list[list[Word]]], rng: random.Random) -> list[list[list[Word]]]:
    tokens = [w for p in template for line in p for w in line]
    model = glyph_model(tokens)
    lexicon = global_lexicon(model, rng)
    words, weights = zip(*lexicon.items())
    boundary = boundary_lift(template)
    prefixes = prefix_table(template)

    output = []
    for p in template:
        local = rng.choices(words, weights=weights, k=LOCAL) + [sample_word(model, rng) for _ in range(FRESH)]
        paragraph = []
        for line in p:
            out: list[Word] = []
            for position in range(len(line)):
                if position >= 2 and rng.random() < ABA:
                    out.append(out[-2])
                    continue
                last = out[-1][-1] if out else "^"
                out.append(draw(local, words, weights, boundary, prefixes, last, rng))
            paragraph.append(out)
        output.append(paragraph)
    return output


def glyph_model(tokens: list[Word]) -> dict[tuple[str, str], Counter]:
    model = defaultdict(Counter)
    for w in tokens:
        padded = ("^", "^") + w + ("$",)
        for i in range(2, len(padded)):
            model[padded[i - 2], padded[i - 1]][padded[i]] += 1
    return model


def sample_word(model: dict, rng: random.Random) -> Word:
    context, out = ("^", "^"), []
    while True:
        options = model[context]
        glyph = rng.choices(list(options), weights=list(options.values()))[0]
        if glyph == "$" and 2 <= len(out) <= 9:
            return tuple(out)
        if glyph == "$":
            context, out = ("^", "^"), []
            continue
        out.append(glyph)
        context = (context[1], glyph)
        if len(out) > 9:
            context, out = ("^", "^"), []


def word_probability(model: dict, word: Word) -> float:
    padded = ("^", "^") + word + ("$",)
    logp = 0.0
    for i in range(2, len(padded)):
        options = model[padded[i - 2], padded[i - 1]]
        logp += math.log(options[padded[i]] / sum(options.values()))
    return logp


def global_lexicon(model: dict, rng: random.Random) -> dict[Word, float]:
    found = set()
    while len(found) < GLOBAL:
        found.add(sample_word(model, rng))
    ranked = sorted(found, key=lambda w: -word_probability(model, w))
    return {w: 1 / (rank + 1) ** ZIPF for rank, w in enumerate(ranked)}


def boundary_lift(template: list[list[list[Word]]]) -> dict[tuple[str, str], float]:
    pairs = Counter()
    for p in template:
        for line in p:
            for left, word in zip(["^"] + [w[-1] for w in line], line):
                pairs[left, split(word)[1][0]] += 1
    left = Counter()
    right = Counter()
    for (a, b), c in pairs.items():
        left[a] += c
        right[b] += c
    total = sum(pairs.values())
    return {(a, b): c * total / (left[a] * right[b]) for (a, b), c in pairs.items()}


def draw(local, words, weights, boundary, prefixes, last, rng) -> Word:
    for _ in range(30):
        word = rng.choice(local) if rng.random() < LOCAL_SHARE else rng.choices(words, weights=weights)[0]
        stem = split(word)[1]
        lift = boundary.get((last, stem[0]), 0.2)
        if rng.random() < min(lift / 3, 1):
            break
    if stem[0] in ("k", "p"):
        options = prefixes.get((last, stem[0])) or prefixes[None, stem[0]]
        return rng.choices(list(options), weights=list(options.values()))[0] + stem
    return word


if __name__ == "__main__":
    main()
