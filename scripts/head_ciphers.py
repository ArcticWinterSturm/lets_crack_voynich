"""
Ciphers one can do in the head, built on the slot structure of the Voynich word (RemoteFox, 1 Oct 2026).

Constraint: one or two operations per written word, one small table, no scratch paper. The Voynich word has
two big slots, core and ending (16 endings that go on any core). So every cipher here fills the two slots from
two small tables, taken from Voynich B itself: the i-th most frequent plaintext unit gets the i-th most
frequent core (or ending). The qo-/o- prefix before gallows is added by the previous final glyph (a habit of
the script, as in bruteforce.py).

- pairs: the plaintext letters are taken two at a time; first letter -> core, second letter -> ending.
  Table: 2 x ~23 entries.
- syllable: every syllable is one word; its onset -> core, its rime -> ending. Table: ~40 + 16 entries.
- first+last: every plaintext word is one word; first letter -> core, last letter -> ending (a contraction).
- two+last: first two letters -> two cores glued together, last letter -> ending.
- skeleton+vowel: the consonants of the plaintext word (first three) -> cores glued together, its last vowel
  -> ending.
Variants: "list" = the same plaintext with the words shuffled inside every 300 words (keywords without
sentences); "nulls" = every third written word is a filler drawn from the frequent words written so far;
"flow" = the dice is only in the ending: the plaintext value picks one of CLASSES ending classes, each class
has CHOICES endings, and the writer takes the one that runs best into the start of the next word (boundary
table of Voynich B), with a taste for endings that is redrawn every SHEET words.

Reported: facts passed (facts.py), bits per word, one-off words, the two gains of lm_gain.py (class of the
previous word, identity of the previous word), endings for 90 % of words and endings per stem
(ending_typology.py), boundary coupling.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/head_ciphers.py
"""

from __future__ import annotations

import sys
import math
import random
from facts import FACTS
from facts import score
from gen_a import generate
from gen_a import boundary_lift
from order_null import split as split_prefix
from lm_gain import evaluate
from collections import Counter
from lm_gain import read_text
from word_parts import split
from bruteforce import prefixed
from multiprocessing import Pool
from lm_gain import voynich_class
from lexical_share import syllabify
from order_null import prefix_table
from ending_typology import features
from lines import voynich_paragraphs

WORDS = 30_000
OUTPUT = 23_000
LINE = 9
VOWELS = "aeiouy"
TEXTS = {
    "Italian": "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "Latin": "latin_platearius_practica",
}
CIPHERS = ("pairs", "syllable", "first+last", "two+last", "skeleton+vowel")
VARIANTS = ("text", "list", "nulls", "list+flow", "text+flow")
SHEET = 1100
CLASSES = 5
CHOICES = 3
BETA = 3
TASTE = 0.7

Word = tuple[str, ...]


def main() -> None:
    selected = [a for a in sys.argv[1:]]
    jobs = [(text, cipher, variant) for text in TEXTS for cipher in CIPHERS for variant in VARIANTS if not selected or variant in selected]
    with Pool(4) as pool:
        rows = pool.map(run, jobs)
    template = voynich_paragraphs("B")
    print(f"  {'':<38}{'facts':>7}{'bits/word':>11}{'one-off':>9}{'class gain':>12}{'word gain':>11}{'end. 90 %':>11}{'end./stem':>11}{'seam':>7}   fails")
    report("Voynich B", template)
    report("generator gen_a (no content)", generate(template, random.Random(101)))
    for (text, cipher, variant), paragraphs in zip(jobs, rows):
        report(f"{text} {cipher}, {variant}", paragraphs)


def report(name: str, paragraphs: list) -> None:
    results = score(paragraphs)
    lines = [["".join(w) for w in line] for p in paragraphs for line in p]
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    unigram, class_bigram, word_bigram = evaluate(train, test, voynich_class)
    typology = features([w for p in paragraphs for line in p for w in line][:10_000])
    failed = [f.name for f in FACTS if not results[f.name][1]]
    print(
        f"  {name:<38}{len(FACTS) - len(failed):>4}/{len(FACTS)}{results['word entropy (bits)'][0]:>11.2f}{results['hapax share'][0]:>9.2f}"
        f"{unigram - class_bigram:>12.3f}{class_bigram - word_bigram:>11.3f}{typology[0]:>11.0f}{typology[3]:>11.2f}{results['word boundary coupling'][0]:>7.2f}   " + ", ".join(failed)[:160],
        flush=True,
    )


def run(job: tuple[str, str, str]) -> list:
    text, cipher, variant = job
    rng = random.Random(11)
    template = voynich_paragraphs("B")
    words = read_text(TEXTS[text])[:WORDS]
    if variant.startswith("list"):
        words = [w for i in range(0, len(words), 300) for w in rng.sample(words[i : i + 300], len(words[i : i + 300]))]

    parts = Counter()
    endings = Counter()
    for w in (w for p in template for line in p for w in line):
        _, core, ending = split(w)
        parts[core] += 1
        endings[ending] += 1
    cores = [c for c, _ in parts.most_common(60)]
    ends = [e for e, _ in endings.most_common()]

    units = [unit for w in words for unit in cut(w, cipher)] if cipher != "pairs" else pairs_of(words)
    left = rank([u[0] for u in units])
    right = rank([u[1] for u in units])
    extra = rank([c for u in units for c in u[2:]])

    flow = variant.endswith("flow")
    lift = boundary_lift(template)
    chosen = [cores[left[u[0]] % len(cores)] + tuple(g for c in u[2:] for g in (cores[extra[c] % len(cores)] or ("e",))) for u in units]
    out: list[Word] = []
    taste = {}
    for i, unit in enumerate(units):
        core = chosen[i]
        position = right[unit[1]]
        if flow:
            if len(out) % SHEET == 0:
                taste = {e: math.exp(rng.gauss(0, TASTE)) for e in ends}
            following = chosen[i + 1] if i + 1 < len(chosen) else ()
            start = split_prefix(following)[1][:1] or ("^",)
            options = [ends[(position % CLASSES) + CLASSES * k] for k in range(CHOICES) if (position % CLASSES) + CLASSES * k < len(ends)]
            weights = [taste[e] * lift.get(((e or core or ("o",))[-1], start[0]), 0.2) ** BETA for e in options]
            ending = rng.choices(options, weights=weights)[0]
        else:
            ending = ends[position if position < len(ends) else len(ends) - 1 - position % 4]
        word = core + ending
        out.append(word if word else ("o",))
        if variant == "nulls" and rng.random() < 1 / 3:
            out.append(rng.choice(out[-200:]))
    out = out[:OUTPUT]

    prefixes = prefix_table(template)
    lines = [prefixed(out[i : i + LINE], prefixes, rng) for i in range(0, len(out), LINE)]
    return [lines[i : i + 8] for i in range(0, len(lines), 8)]


def rank(values: list[str]) -> dict[str, int]:
    return {v: i for i, (v, _) in enumerate(Counter(values).most_common())}


def pairs_of(words: list[str]) -> list[tuple[str, ...]]:
    letters = [c for w in words for c in w]
    return [(letters[i], letters[i + 1]) for i in range(0, len(letters) - 1, 2)]


def cut(word: str, cipher: str) -> list[tuple[str, ...]]:
    """
    Plaintext units of one word as (what goes to the core, what goes to the ending, further core pieces...).
    """
    if cipher == "syllable":
        units = []
        for syllable in syllabify(word):
            onset = next((i for i, c in enumerate(syllable) if c in VOWELS), len(syllable))
            units.append((syllable[:onset], syllable[onset:]))
        return units
    if cipher == "first+last":
        return [(word[0], word[-1])]
    if cipher == "two+last":
        return [(word[0], word[-1]) + tuple(word[1:2])]
    consonants = [c for c in word if c not in VOWELS] or [word[0]]
    vowels = [c for c in word if c in VOWELS] or [""]
    return [(consonants[0], vowels[-1]) + tuple(consonants[1:3])]


if __name__ == "__main__":
    main()
