"""
Is a Voynich line a unit of its own, or is it prose wrapped into lines?

Compare word pairs inside a line with pairs across a line break inside a paragraph
(last word of a line -> first word of the next line). Wrapped prose has the same
coupling across the break as inside a line; a list of independent lines has none.

Measures: the -y -> qo- rule, last glyph -> first glyph coupling and whole-word
coupling (both in millibits above the same pairs re-paired at random).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/lines.py
"""

from __future__ import annotations

import re
import math
import random
import statistics
from pathlib import Path
from variants import merge
from collections import Counter
from variants import FREE_VARIANTS
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import tokenize
from q_marker import PAGE_HEADER
from markov_match import plain_words

GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|.")
TOP_WORDS = 50
SHUFFLES = 20

Word = tuple[str, ...]
Line = list[Word]
Paragraph = list[Line]


def main() -> None:
    rng = random.Random(11)
    voynich = {language: voynich_paragraphs(language) for language in ("A", "B")}
    italian = [tuple(w) for w in plain_words(Path("italian_boccaccio.txt").read_text())]
    texts = {
        "Voynich A": voynich["A"],
        "Voynich B": voynich["B"],
        "Italian wrapped": wrapped_like(italian, voynich["B"], rng, independent_lines=False),
        "Italian list": wrapped_like(italian, voynich["B"], rng, independent_lines=True),
        "Italian sentence": units_as_lines(r"[.;:?!]", voynich["B"]),
        "Italian clause": units_as_lines(r"[.;:?!,]", voynich["B"]),
    }

    print(f"  {'':<16}{'pairs':>7}{'qo after -y':>13}{'after other':>13}{'ratio':>7}{'glyph mbit':>12}{'word mbit':>11}")
    for name, paragraphs in texts.items():
        for where, pairs in (("inside line", inside_pairs(paragraphs)), ("across break", across_pairs(paragraphs))):
            after_y, after_other = qo_rates(pairs)
            glyph = excess_information([(a[-1], b[0]) for a, b in pairs], rng)
            word = excess_information(top_word_pairs(pairs), rng)
            print(
                f"  {name + ' ' + where:<30}{len(pairs):>7}{after_y:13.1%}{after_other:13.1%}"
                f"{after_y / after_other:7.2f}{glyph:12.0f}{word:11.0f}"
            )

    print("\n== inside-line pairs cut down to the across-break count (mean ± sd of 20 draws), and glyph variety in bits")
    for name, paragraphs in texts.items():
        report_subsampled(name, inside_pairs(paragraphs), across_pairs(paragraphs), rng)

    print("\n== word coupling two apart (mbit): inside line vs over the break, skipping the first or the last word of a line")
    for name, paragraphs in texts.items():
        report_two_apart(name, paragraphs, rng)

    texts["Old Czech verse"] = verse_paragraphs(Path("czech_dalimil.txt"))
    print("\n== rhyme: last words of lines 1 and 2 apart share their ending, observed / random line ends (± sd)")
    for name, paragraphs in texts.items():
        cells = [rhyme_lift(paragraphs, k, gap, rng) for k in (1, 2) for gap in (1, 2)]
        print(f"  {name:<18}" + "".join(f"   k={k} gap={gap} {m:5.2f} ±{s:4.2f}" for (k, gap), (m, s) in zip(((1, 1), (1, 2), (2, 1), (2, 2)), cells)))


def report_two_apart(name: str, paragraphs: list[Paragraph], rng: random.Random) -> None:
    """
    If only the first word of a line were written differently, last -> second-of-next-line
    would keep the coupling of any pair two apart; if the line content is independent, it goes.
    """
    inside = [(a, b) for p in paragraphs for line in p for a, b in zip(line, line[2:])]
    over_first = [(u[-1], l[1]) for p in paragraphs for u, l in zip(p, p[1:]) if len(l) > 1]
    over_last = [(u[-2], l[0]) for p in paragraphs for u, l in zip(p, p[1:]) if len(u) > 1]

    samples = [excess_information(top_word_pairs(rng.sample(inside, len(over_first))), rng) for _ in range(20)]
    print(
        f"  {name:<18} inside {statistics.mean(samples):5.0f} ±{statistics.stdev(samples):3.0f}"
        f"   last -> 2nd of next {excess_information(top_word_pairs(over_first), rng):5.0f}"
        f"   2nd-to-last -> 1st of next {excess_information(top_word_pairs(over_last), rng):5.0f}"
    )


def verse_paragraphs(path: Path) -> list[Paragraph]:
    verses = [[tuple(w) for w in plain_words(line)] for line in path.read_text().splitlines()]
    verses = [v for v in verses if v]
    return [verses[i : i + 12] for i in range(0, len(verses), 12)]


def rhyme_lift(paragraphs: list[Paragraph], k: int, gap: int, rng: random.Random) -> tuple[float, float]:
    ends = [[line[-1] for line in paragraph] for paragraph in paragraphs]
    observed = rhyme_rate(ends, k, gap)
    pool = [w for paragraph in ends for w in paragraph]
    null = []
    for _ in range(SHUFFLES):
        shuffled = iter(rng.sample(pool, len(pool)))
        null.append(rhyme_rate([[next(shuffled) for _ in paragraph] for paragraph in ends], k, gap))

    mean = statistics.mean(null)
    return observed / mean, statistics.stdev(null) / mean


def rhyme_rate(ends: list[list[Word]], k: int, gap: int) -> float:
    pairs = [(a, b) for paragraph in ends for a, b in zip(paragraph, paragraph[gap:]) if a != b]
    return sum(a[-k:] == b[-k:] for a, b in pairs) / len(pairs)


def report_subsampled(name: str, inside: list, across: list, rng: random.Random) -> None:
    glyph, word = [], []
    for _ in range(20):
        sample = rng.sample(inside, len(across))
        glyph.append(excess_information([(a[-1], b[0]) for a, b in sample], rng))
        word.append(excess_information(top_word_pairs(sample), rng))

    variety = lambda glyphs: entropy(Counter(glyphs))
    print(
        f"  {name:<16} glyph {statistics.mean(glyph):5.0f} ±{statistics.stdev(glyph):3.0f}"
        f"   word {statistics.mean(word):5.0f} ±{statistics.stdev(word):3.0f}"
        f"   last glyph: inside {variety(a[-1] for a, _ in inside):.2f} / line end {variety(a[-1] for a, _ in across):.2f}"
        f"   first glyph: inside {variety(b[0] for _, b in inside):.2f} / line start {variety(b[0] for _, b in across):.2f}"
    )


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


def voynich_paragraphs(language: str) -> list[Paragraph]:
    variants = dict(FREE_VARIANTS, sh="ch")
    paragraphs: list[Paragraph] = []
    current_language = None
    open_paragraph = False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            current_language = dict(PAGE_VAR.findall(header.group(2))).get("L")
            open_paragraph = False
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or current_language != language:
            continue

        text = locus.group(6)
        words = [tuple(GLYPHS.findall(merge(w, variants))) for w in tokenize(text) if "?" not in w]
        if "<%>" in text or locus.group(3) in "@*" or not open_paragraph:
            paragraphs.append([])
            open_paragraph = True
        if words:
            paragraphs[-1].append(words)
        if "<$>" in text:
            open_paragraph = False

    return [p for p in paragraphs if p]


def wrapped_like(words: list[Word], template: list[Paragraph], rng: random.Random, independent_lines: bool) -> list[Paragraph]:
    """
    Italian laid out with the same paragraph and line lengths as the template.

    With `independent_lines`, every line is cut from a random place in the text, so
    nothing carries over a line break.
    """
    paragraphs = []
    position = 0
    for template_paragraph in template:
        paragraph = []
        for template_line in template_paragraph:
            size = len(template_line)
            start = rng.randrange(len(words) - size) if independent_lines else position
            paragraph.append(words[start : start + size])
            position += size
        paragraphs.append(paragraph)

    return paragraphs


def units_as_lines(separators: str, template: list[Paragraph]) -> list[Paragraph]:
    """
    Italian with every sentence (or clause) on its own line, grouped into paragraphs of the template's line counts.
    """
    text = Path("italian_boccaccio.txt").read_text()
    units = [[tuple(w) for w in plain_words(chunk)] for chunk in re.split(separators, text)]
    lines = iter(u for u in units if len(u) > 1)
    return [[next(lines) for _ in paragraph] for paragraph in template]


def inside_pairs(paragraphs: list[Paragraph]) -> list[tuple[Word, Word]]:
    return [(a, b) for paragraph in paragraphs for line in paragraph for a, b in zip(line, line[1:])]


def across_pairs(paragraphs: list[Paragraph]) -> list[tuple[Word, Word]]:
    return [(upper[-1], lower[0]) for paragraph in paragraphs for upper, lower in zip(paragraph, paragraph[1:])]


def qo_rates(pairs: list[tuple[Word, Word]]) -> tuple[float, float]:
    """
    For Italian the analogous letters are compared, so the rule reads "a word ending in y is followed by q-o".
    """
    after_y = [b for a, b in pairs if a[-1] == "y"]
    after_other = [b for a, b in pairs if a[-1] != "y"]
    share = lambda words: sum(1 for w in words if w[:2] == ("q", "o")) / max(1, len(words))
    return share(after_y), max(share(after_other), 1e-9)


def top_word_pairs(pairs: list[tuple[Word, Word]]) -> list[tuple[Word, Word]]:
    counts = Counter(w for pair in pairs for w in pair)
    top = {w for w, _ in counts.most_common(TOP_WORDS)}
    other = ("<other>",)
    return [(a if a in top else other, b if b in top else other) for a, b in pairs]


def excess_information(pairs: list[tuple], rng: random.Random) -> float:
    """
    Mutual information of the pairs minus the mean over random re-pairings, in millibits.
    """
    firsts = [a for a, _ in pairs]
    seconds = [b for _, b in pairs]
    null = []
    for _ in range(SHUFFLES):
        shuffled = rng.sample(seconds, len(seconds))
        null.append(mutual_information(list(zip(firsts, shuffled))))

    return 1000 * (mutual_information(pairs) - statistics.mean(null))


def mutual_information(pairs: list[tuple]) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


if __name__ == "__main__":
    main()
