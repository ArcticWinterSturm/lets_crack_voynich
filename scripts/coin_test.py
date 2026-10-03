from __future__ import annotations

import re
import math
import random
import itertools
from pathlib import Path
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import tokenize
from collections import Counter
from q_marker import PAGE_HEADER
from glyph_pairs import cosine
from glyph_pairs import contexts
from glyph_pairs import BOUNDARY
from markov_match import load_corpora
from merge_test import interleaved_voynich_b

BASIC = r"c[ktpf]h|[cs]h|."
RUNS = r"c[ktpf]h|[cs]h|e+|i+|."
CODE_ALPHABET = "abcdefghiklmnopr"


def main() -> None:
    lines = read_paragraph_lines(Path("ZL3b-n.txt"))
    report_share_by_scribe(lines, ("k", "t"), BASIC)
    report_repeats(lines, ("k", "t"), BASIC)

    print("\n== triples of mutually interchangeable units (score = weakest of the three pair similarities)")
    czech = load_corpora()["Czech"][:23_000]
    report_triples("Czech (plain)", [re.findall(r"ch|.", w) for w in czech])
    cipher, code_letter = encrypt_three(czech, random.Random(408))
    report_triples("Czech + cipher, 3 codes per letter", [re.findall(r"..", w) for w in cipher], code_letter)
    even, odd = interleaved_voynich_b()
    voynich = [w for w in (even + odd)[:23_000] if "?" not in w]
    report_triples("Voynich B (basic glyphs)", [re.findall(BASIC, w) for w in voynich])
    report_triples("Voynich B (e/ee, i/ii/iii as own glyphs)", [re.findall(RUNS, w) for w in voynich])

    print("\n== coin test for i / ii / iii")
    report_share_by_scribe(lines, ("i", "ii", "iii"), RUNS)
    report_repeats(lines, ("i", "ii", "iii"), RUNS)


def read_paragraph_lines(transcription: Path) -> list[tuple[str, list[str]]]:
    lines = []
    scribe = "?"
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            scribe = dict(PAGE_VAR.findall(header.group(2))).get("H", "?")
            continue

        locus = LOCUS.match(raw)
        if locus and locus.group(4) == "P":
            lines.append((scribe, tokenize(locus.group(6))))
    return lines


def choices_in_line(words: list[str], targets: tuple[str, ...], pattern: str) -> list[str]:
    return [unit for word in words for unit in re.findall(pattern, word) if unit in targets]


def report_share_by_scribe(lines: list[tuple[str, list[str]]], targets: tuple[str, ...], pattern: str) -> None:
    by_scribe: dict[str, Counter] = {}
    for scribe, words in lines:
        by_scribe.setdefault(scribe, Counter()).update(choices_in_line(words, targets, pattern))

    first = targets[0]
    print(f"\n== share of '{first}' among {'/'.join(targets)}, per scribe (± 95 % interval)")
    for scribe in sorted(by_scribe):
        counts = by_scribe[scribe]
        n = sum(counts.values())
        if n < 50:
            continue

        share = counts[first] / n
        margin = 1.96 * math.sqrt(share * (1 - share) / n)
        rest = ", ".join(f"{t} {counts[t] / n:.1%}" for t in targets[1:])
        print(f"  scribe {scribe}: n={n:5}  {first} {share:.1%} ± {margin:.1%}   ({rest})")


def report_repeats(lines: list[tuple[str, list[str]]], targets: tuple[str, ...], pattern: str) -> None:
    """
    How often the next choice on the same line repeats the previous one, against chance.

    Chance is computed per scribe from that scribe's own shares, so different
    habits of different scribes cannot fake a repeat excess. People producing
    "random" choices from their head repeat less than chance.
    """
    observed, expected, pairs = 0, 0.0, 0
    shares = scribe_shares(lines, targets, pattern)
    for scribe, words in lines:
        sequence = choices_in_line(words, targets, pattern)
        for previous, current in zip(sequence, sequence[1:]):
            observed += previous == current
            expected += sum(p * p for p in shares[scribe].values())
            pairs += 1

    print(f"  consecutive choices on a line: {pairs} pairs, repeats {observed / pairs:.1%}, chance {expected / pairs:.1%}")


def scribe_shares(lines: list[tuple[str, list[str]]], targets: tuple[str, ...], pattern: str) -> dict[str, dict[str, float]]:
    counts: dict[str, Counter] = {}
    for scribe, words in lines:
        counts.setdefault(scribe, Counter()).update(choices_in_line(words, targets, pattern))
    return {s: {t: c[t] / max(1, sum(c.values())) for t in targets} for s, c in counts.items()}


def report_triples(name: str, words: list[list[str]], truth: dict[str, str] | None = None) -> None:
    stream = [BOUNDARY]
    for word in words:
        stream.extend(word)
        stream.append(BOUNDARY)

    counts = Counter(unit for unit in stream if unit != BOUNDARY)
    units = [unit for unit, count in counts.items() if count >= 100]
    left, right = contexts(stream, set(units))
    similarity = {}
    for a, b in itertools.combinations(units, 2):
        similarity[frozenset((a, b))] = (cosine(left[a], left[b]) + cosine(right[a], right[b])) / 2

    triples = []
    for triple in itertools.combinations(units, 3):
        weakest = min(similarity[frozenset(pair)] for pair in itertools.combinations(triple, 2))
        triples.append((weakest, triple))
    triples.sort(reverse=True)

    print(f"  {name}:")
    for weakest, triple in triples[:4]:
        mark = ""
        if truth is not None:
            letters = {truth[u] for u in triple}
            mark = f"  ✓ all '{letters.pop()}'" if len(letters) == 1 else "  ✗"
        print(f"    {' / '.join(triple):<18} {weakest:.3f}{mark}")


def encrypt_three(words: list[str], rng: random.Random) -> tuple[list[str], dict[str, str]]:
    letters = sorted({letter for word in words for letter in word})
    codes = ["".join(pair) for pair in itertools.product(CODE_ALPHABET, repeat=2)]
    rng.shuffle(codes)
    table = {letter: codes[3 * i : 3 * i + 3] for i, letter in enumerate(letters)}
    code_letter = {code: letter for letter, options in table.items() for code in options}
    return ["".join(rng.choice(table[letter]) for letter in word) for word in words], code_letter


if __name__ == "__main__":
    main()
