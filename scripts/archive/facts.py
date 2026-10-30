"""
Measured facts about Voynich B as checks with tolerances.

A text is a list of paragraphs, each a list of lines, each line a list of words, each
word a tuple of glyphs.
Every fact returns a number and has an allowed range taken from Voynich B (both halves
must pass) that plain Italian must fail. `score(lines)` says which facts a candidate text
(a cipher, a generator, a language) satisfies.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/facts.py
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from burst import adjacent
from endings import shuffled
from lm_gain import evaluate
from collections import Counter
from forward import fingerprint
from dataclasses import dataclass
from lm_gain import voynich_class
from word_parts import parts
from burst import block_information
from collections import defaultdict
from lines import voynich_paragraphs
from endings import same_ending_rate
from lines import excess_information
from markov_match import plain_words

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    texts = reference_texts()
    print(f"  {'fact':<34}{'range':>16}" + "".join(f"{name[:14]:>16}" for name in texts))
    results = {name: score(paragraphs) for name, paragraphs in texts.items()}
    for fact in FACTS:
        cells = []
        for name in texts:
            value, ok = results[name][fact.name]
            cells.append(f"{value:11.3f} {'ok ' if ok else 'NO '}")
        print(f"  {fact.name:<34}{f'{fact.low:g}–{fact.high:g}':>16}" + "".join(f"{c:>16}" for c in cells))
    print(f"  {'passed':<34}{'':>16}" + "".join(f"{sum(ok for _, ok in results[name].values()):>12}/{len(FACTS):<3}" for name in texts))


def reference_texts() -> dict[str, list[list[Line]]]:
    paragraphs = voynich_paragraphs("B")
    words = plain_words(Path("italian_boccaccio.txt").read_text())[:25_000]
    lines = [[tuple(w) for w in words[i : i + 10]] for i in range(0, len(words), 10)]
    italian = [lines[i : i + 8] for i in range(0, len(lines), 8)]
    half = len(paragraphs) // 2
    return {"Voynich B 1st": paragraphs[:half], "Voynich B 2nd": paragraphs[half:], "Italian plain": italian}


def score(paragraphs: list[list[Line]]) -> dict[str, tuple[float, bool]]:
    context = Context(paragraphs)
    results = {}
    for fact in FACTS:
        value = fact.measure(context)
        results[fact.name] = (value, fact.low <= value <= fact.high)

    return results


class Context:
    """
    Shared, lazily computed views of one text.
    """

    def __init__(self, paragraphs: list[list[Line]]):
        self.paragraphs = [[line for line in p if line] for p in paragraphs]
        self.lines = [line for p in self.paragraphs for line in p]
        self.words = [w for line in self.lines for w in line]
        self.rng = random.Random(1)
        self._fingerprint = None

    @property
    def fingerprint(self) -> dict[str, float]:
        if self._fingerprint is None:
            self._fingerprint = fingerprint([list(w) for w in self.words])
        return self._fingerprint


def ending_agreement(context: Context) -> float:
    pages = [context.words[i : i + 280] for i in range(0, len(context.words), 280)]
    observed, _ = same_ending_rate(pages, 1, 1)
    null = sum(same_ending_rate(shuffled(pages, context.rng), 1, 1)[0] for _ in range(5)) / 5
    return observed / null


def across_line_coupling(context: Context) -> float:
    pairs = [(upper[-1], lower[0]) for p in context.paragraphs for upper, lower in zip(p, p[1:])]
    return excess_information([(x[-1], y[0]) for x, y in pairs], context.rng)


def inside_line_coupling(context: Context) -> float:
    pairs = [(a[-1], b[0]) for line in context.lines for a, b in zip(line, line[1:])]
    return excess_information(pairs, context.rng)


def last_glyph_versus_word(context: Context) -> float:
    """
    How well the previous word's last glyph predicts a word's first glyph, relative to the previous word's identity.
    """
    pairs = [(a, b) for line in context.lines for a, b in zip(line, line[1:]) if len(a) > 1 and len(b) > 1]
    top = {w for w, _ in Counter(a for a, _ in pairs).most_common(50)}
    by_word = excess_information([(a if a in top else ("<other>",), b[0]) for a, b in pairs], context.rng)
    by_glyph = excess_information([(a[-1], b[0]) for a, b in pairs], context.rng)
    return by_glyph / max(by_word, 1e-9)


def zipf_abbreviation_ratio(context: Context) -> float:
    counts = Counter(context.words)
    top = [w for w, _ in counts.most_common(20)]
    return (sum(len(w) for w in top) / 20) / (sum(len(w) for w in context.words) / len(context.words))


def word_entropy(context: Context) -> float:
    words = context.words[:20_000]
    counts = Counter(words)
    return -sum(c / len(words) * math.log2(c / len(words)) for c in counts.values())


def top10_coverage(context: Context) -> float:
    words = context.words[:12_000]
    return sum(c for _, c in Counter(words).most_common(10)) / len(words)


def k_stem_form_share(context: Context, final: str, form: Word) -> float:
    """
    Among words whose stem starts with gallows k (bare k-, ok-, qok-), the share of `form` after a word ending in `final`.
    """
    forms = [k_stem_form(b) for line in context.lines for a, b in zip(line, line[1:]) if a and a[-1] == final]
    forms = [f for f in forms if f is not None]
    return sum(1 for f in forms if f == form) / len(forms) if forms else 0.0


def k_stem_form(word: Word) -> Word | None:
    for form in (("q", "o", "k"), ("o", "k"), ("k",)):
        if word[: len(form)] == form:
            return form
    return None


def repeated_bigram_ratio(context: Context) -> float:
    """
    Share of word bigrams that already occurred earlier in the text, relative to the same words shuffled.
    """
    words = context.words[:25_000]

    def rate(sequence: list[Word]) -> float:
        seen, repeats = set(), 0
        for pair in zip(sequence, sequence[1:]):
            repeats += pair in seen
            seen.add(pair)
        return repeats / len(sequence)

    return rate(words) / max(rate(context.rng.sample(words, len(words))), 1 / len(words))


def word_bigram_gain(context: Context) -> float:
    """
    Held-out bits per word that the previous word's identity adds over its class (lm_gain.py).
    """
    lines = [["".join(w) for w in line] for line in context.lines]
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    _, class_bigram, word_bigram = evaluate(train, test, voynich_class)
    return class_bigram - word_bigram


def aba_ratio(context: Context) -> float:
    """
    Rate of w[i] == w[i+2] inside lines, relative to a chain that draws each word given only the previous word's last glyph.
    """
    lines = context.lines
    table = defaultdict(Counter)
    for line in lines:
        for previous, w in zip([None] + [x[-1] for x in line], line):
            table[previous][w] += 1
    options = {k: (list(v), list(v.values())) for k, v in table.items()}
    rate = lambda ls: sum(l[i] == l[i + 2] for l in ls for i in range(len(l) - 2)) / sum(max(len(l) - 2, 0) for l in ls)
    chains = []
    for _ in range(3):
        chain = []
        for line in lines:
            previous, out = None, []
            for _ in line:
                w = context.rng.choices(*options.get(previous, options[None]))[0]
                out.append(w)
                previous = w[-1]
            chain.append(out)
        chains.append(rate(chain))
    return rate(lines) / (sum(chains) / len(chains))


def frequent_word_burstiness(context: Context) -> float:
    """
    Counts of the 20 most frequent words in neighbouring blocks of 200 words, against a coin toss (1).
    """
    return adjacent(context.words, 200, 0, 20)


def ending_climate(context: Context) -> float:
    """
    Millibits a block of 100 consecutive words tells about a word's ending, above the same words shuffled.
    """
    return 1000 * block_information([parts(w)[2] for w in context.words], 100, context.rng)


def ch_stem_prefix_share(context: Context) -> float:
    ch_words = [w for w in context.words if w[:1] == ("ch",) or w[:2] == ("o", "ch") or w[:3] == ("q", "o", "ch")]
    return sum(1 for w in ch_words if w[:1] != ("ch",)) / len(ch_words) if ch_words else 1.0


@dataclass
class Fact:
    name: str
    measure: object
    low: float
    high: float


FACTS = [
    Fact("bits per glyph", lambda c: c.fingerprint["bits_per_glyph"], 1.7, 2.15),
    Fact("positional rigidity", lambda c: c.fingerprint["positional_rigidity"], 0.75, 1.0),
    Fact("word length spread", lambda c: c.fingerprint["word_length_sd"], 1.2, 1.75),
    Fact("hapax share", lambda c: c.fingerprint["hapax_share"], 0.58, 0.74),
    Fact("type/token (9000 words)", lambda c: c.fingerprint["type_token"], 0.12, 0.26),
    Fact("word boundary coupling", lambda c: c.fingerprint["boundary_mi"], 0.15, 0.45),
    Fact("ending agreement (neighbours)", ending_agreement, 0.9, 1.1),
    Fact("coupling inside line (mbit)", inside_line_coupling, 150, 600),
    Fact("coupling across line (mbit)", across_line_coupling, -30, 25),
    Fact("last glyph / word as predictor", last_glyph_versus_word, 1.05, 3.0),
    Fact("Zipf top-20 length ratio", zipf_abbreviation_ratio, 0.8, 1.2),
    Fact("word entropy (bits)", word_entropy, 8.4, 9.6),
    Fact("top-10 word coverage", top10_coverage, 0.18, 0.28),
    Fact("k-stems: qok after -y", lambda c: k_stem_form_share(c, "y", ("q", "o", "k")), 0.45, 1.0),
    Fact("k-stems: ok after -n", lambda c: k_stem_form_share(c, "n", ("o", "k")), 0.55, 1.0),
    Fact("ch-stems with a prefix", ch_stem_prefix_share, 0.0, 0.03),
    Fact("repeated bigrams vs shuffled", repeated_bigram_ratio, 1.0, 1.6),
    Fact("word-bigram gain (bits)", word_bigram_gain, -0.02, 0.025),
    Fact("ABA vs last-glyph chain", aba_ratio, 1.5, 4.0),
    Fact("frequent words in bursts", frequent_word_burstiness, 1.25, 2.0),
    Fact("ending climate (mbit)", ending_climate, 70, 200),
]


if __name__ == "__main__":
    main()
