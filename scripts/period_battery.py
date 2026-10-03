"""
Run the main measurements over the period corpora in data/period/.

Per language (file name prefix before the first "_"), a balanced sample: the same
share from every work, cut into contiguous chunks so word order survives. Measured:
the 12-feature fingerprint and its distance to Voynich A and B, adjacent-word ending
agreement, word-graph similarity to Voynich B relative to the language against
itself, and for Latin-script languages the simulated scripts H13–H16.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/period_battery.py
"""

from __future__ import annotations

import re
import random
import itertools
import statistics
from pathlib import Path
from forward import abjad
from variants import merge
from forward import FEATURES
from forward import contract
from endings import shuffled
from markov_match import Block
from markov_match import match
from q_marker import read_lines
from forward import fingerprint
from forward import verbose_abjad
from variants import FREE_VARIANTS
from endings import same_ending_rate
from real_scripts import arabic_forms

SAMPLE = 30_000
CHUNK = 2_000
PAGE = 280
GRAPH_BLOCK = 10_000
GLYPHS = re.compile(r"c[ktpf]h|ch|i+|.")
LETTERS = {
    "arabic": r"[ء-ي]+",
    "judeoarabic": r"[א-ת]+",
    "hebrew": r"[א-ת]+",
    "persian": r"[ءآ-يپچژکگی]+",
    "greek": r"[Ͱ-Ͽἀ-῿]+",
}
MARKS = r"[֑-ׇً-ٰٟـ̀-ͯ]"
LATIN_LETTERS = r"[^\W\d_]+"


def main() -> None:
    rng = random.Random(29)
    voynich = {language: voynich_words(language) for language in ("A", "B")}
    samples = load_period_samples(Path("period"))

    texts: dict[str, list[list[str]]] = {f"Voynich {k}": v for k, v in voynich.items()}
    for language, words in samples.items():
        texts[language] = [list(w) for w in words]
        if language == "arabic":
            texts["arabic positional forms"] = [arabic_forms(w) for w in words]
        if language not in LETTERS:
            texts[f"{language} H13 no vowels"] = [abjad(w, final_forms=False) for w in words]
            texts[f"{language} H14 +finals"] = [abjad(w, final_forms=True) for w in words]
            texts[f"{language} H15 contraction"] = [contract(w) for w in words]
            texts[f"{language} H16 abjad+2 glyphs"] = verbose_abjad(words, random.Random(408))

    print("== sample sizes (words): " + ", ".join(f"{k} {len(v)}" for k, v in samples.items()))
    prints = {name: fingerprint(words) for name, words in texts.items()}
    report_fingerprints(prints)
    report_endings(texts, rng)
    report_graphs(voynich["B"], samples)


def voynich_words(language: str) -> list[list[str]]:
    variants = dict(FREE_VARIANTS, sh="ch")
    return [
        GLYPHS.findall(merge(w, variants))
        for line in read_lines(Path("ZL3b-n.txt"))
        if line.locus_type == "P" and line.language == language
        for w in line.words
        if "?" not in w
    ]


def load_period_samples(folder: Path) -> dict[str, list[str]]:
    """
    Every language gets SAMPLE words spread evenly over its works, in contiguous CHUNK-word pieces.
    """
    works: dict[str, list[list[str]]] = {}
    for path in sorted(folder.glob("*.txt")):
        language = path.name.split("_", 1)[0]
        text = re.sub(MARKS, "", path.read_text(encoding="utf-8")).replace("ſ", "s").replace("σ", "s")
        words = re.findall(LETTERS.get(language, LATIN_LETTERS), text.lower())
        if len(words) >= CHUNK:
            works.setdefault(language, []).append(words)

    samples = {}
    for language, texts in works.items():
        per_work = SAMPLE // len(texts)
        chunked = [spread_chunks(words, per_work) for words in texts]
        interleaved = [chunk for round_ in itertools.zip_longest(*chunked) for chunk in round_ if chunk]
        samples[language] = [w for chunk in interleaved for w in chunk]

    return samples


def spread_chunks(words: list[str], take: int) -> list[list[str]]:
    """
    Cut `take` words out of a work as contiguous chunks spread evenly over its length.
    """
    take = min(take, len(words))
    count = max(1, round(take / CHUNK))
    size = take // count
    starts = [i * (len(words) - size) // max(1, count - 1) for i in range(count)] if count > 1 else [0]
    return [words[start : start + size] for start in starts]


def report_fingerprints(prints: dict[str, dict[str, float]]) -> None:
    spread = {f: (max(p[f] for p in prints.values()) - min(p[f] for p in prints.values())) or 1.0 for f in FEATURES}

    def distance(a: dict[str, float], b: dict[str, float]) -> float:
        return sum(abs(a[f] - b[f]) / spread[f] for f in FEATURES) / len(FEATURES)

    short = ("bits", "len", "len_sd", "rigid", "st-end", "once", "certain", "ttr", "hapax", "repeat", "bnd_mi", "nb_mi")
    print("\n== fingerprints, sorted by distance to Voynich B (distance to A in the last column)")
    print(f"  {'':<30}" + "".join(f"{s:>8}" for s in short) + f"{'to B':>8}{'to A':>8}")
    target_b, target_a = prints["Voynich B"], prints["Voynich A"]
    for name in sorted(prints, key=lambda n: distance(prints[n], target_b)):
        values = prints[name]
        cells = "".join(f"{values[f]:8.0f}" if f == "neighbour_mi" else f"{values[f]:8.2f}" for f in FEATURES)
        print(f"  {name:<30}{cells}{distance(values, target_b):8.3f}{distance(values, target_a):8.3f}")


def report_endings(texts: dict[str, list[list[str]]], rng: random.Random) -> None:
    print("\n== adjacent-word ending agreement (last glyph), observed / shuffled within page, d = 1, 2, 3")
    rows = []
    for name, words in texts.items():
        tokens = [tuple(w) for w in words if w]
        pages = [tokens[i : i + PAGE] for i in range(0, len(tokens), PAGE)]
        lifts = []
        for d in (1, 2, 3):
            observed, _ = same_ending_rate(pages, 1, d)
            null = statistics.mean(same_ending_rate(shuffled(pages, rng), 1, d)[0] for _ in range(10))
            lifts.append(observed / null)
        rows.append((lifts, name))

    for lifts, name in sorted(rows, reverse=True):
        print(f"  {name:<30}" + "".join(f"{lift:7.2f}" for lift in lifts))


def report_graphs(voynich_b: list[list[str]], samples: dict[str, list[str]]) -> None:
    """
    Word-graph similarity (graph matching as in markov_match.py): Voynich B against the language,
    next to the language against itself (two interleaved halves) — word-for-word substitution
    of that language would score like the latter.
    """
    print("\n== word-graph similarity: Voynich B vs language | shuffled Voynich B vs language | language vs itself | ratio")
    voynich_tokens = ["".join(w) for w in voynich_b][:GRAPH_BLOCK]
    voynich_block = Block.from_words("Voynich B", voynich_tokens)
    shuffled_block = Block.from_words("Voynich B shuffled", random.Random(1).sample(voynich_tokens, len(voynich_tokens)))
    rows = []
    for language, words in samples.items():
        if len(words) < 2 * GRAPH_BLOCK:
            continue

        even = [w for i in range(0, len(words), 560) for w in words[i : i + 280]]
        odd = [w for i in range(280, len(words), 560) for w in words[i : i + 280]]
        half_a = Block.from_words(f"{language} a", even[:GRAPH_BLOCK])
        half_b = Block.from_words(f"{language} b", odd[:GRAPH_BLOCK])
        _, versus_voynich = match(half_a, voynich_block)
        _, versus_shuffled = match(half_a, shuffled_block)
        _, versus_self = match(half_a, half_b)
        rows.append((versus_voynich / versus_self, language, versus_voynich, versus_shuffled, versus_self))

    for ratio, language, versus_voynich, versus_shuffled, versus_self in sorted(rows, reverse=True):
        print(f"  {language:<16}{versus_voynich:8.3f}{versus_shuffled:8.3f}{versus_self:8.3f}{ratio:8.2f}")


if __name__ == "__main__":
    main()
