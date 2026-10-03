from __future__ import annotations

import re
import random
from pathlib import Path
from markov_match import BLOCK
from markov_match import Block
from markov_match import match
from collections import Counter
from q_marker import read_lines
from markov_match import load_corpora

PAGE = 280


def main() -> None:
    even, odd = interleaved_voynich_b()
    qok_tokens = sum(1 for word in even + odd if word.startswith("qok"))
    qok_types = len({word for word in even + odd if word.startswith("qok")})
    print(f"qok- family: {qok_types} types, {qok_tokens} tokens ({qok_tokens / len(even + odd):.1%} of B)")

    print("\n== Voynich B, even vs odd pages")
    variants = {
        "raw": lambda word: word,
        "collapse ee/ii": collapse,
        "qok- as one": merge_qok,
        "both": lambda word: merge_qok(collapse(word)),
    }
    for name, transform in variants.items():
        report_self_match(name, [transform(w) for w in even], [transform(w) for w in odd])

    print("\n== null: random non-qok types with the same token share merged into one symbol")
    rng = random.Random(408)
    for attempt in range(10):
        merged = random_merge_set(even + odd, qok_tokens, rng)
        transform = lambda word: "RND" if word in merged else word
        report_self_match(f"random #{attempt + 1} ({len(merged)} types)", [transform(w) for w in even], [transform(w) for w in odd])

    print("\n== merged Voynich B (both) vs languages, compared with language vs itself")
    voynich = Block.from_words("Voynich B both", [merge_qok(collapse(w)) for w in even][:BLOCK])
    corpora = load_corpora()
    for language in ("Latin", "Old Czech", "Czech", "Italian", "Spanish"):
        own_even, own_odd = interleave(corpora[language])
        own = Block.from_words(f"{language}-even", own_even[:BLOCK])
        _, self_score = match(own, Block.from_words(f"{language}-odd", own_odd[:BLOCK]))
        _, voynich_score = match(own, voynich)
        print(f"  {language:<10} self {self_score:.3f}  vs merged Voynich B {voynich_score:.3f}")


def interleaved_voynich_b() -> tuple[list[str], list[str]]:
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.locus_type == "P" and line.language == "B"]
    pages: dict[str, list[str]] = {}
    for line in lines:
        pages.setdefault(line.page, []).extend(line.words)

    ordered = list(pages.values())
    return flatten(ordered[0::2]), flatten(ordered[1::2])


def interleave(words: list[str]) -> tuple[list[str], list[str]]:
    pages = [words[i : i + PAGE] for i in range(0, len(words), PAGE)]
    return flatten(pages[0::2]), flatten(pages[1::2])


def flatten(pages: list[list[str]]) -> list[str]:
    return [word for page in pages for word in page]


def collapse(word: str) -> str:
    return re.sub(r"i+", "i", re.sub(r"e+", "e", word))


def merge_qok(word: str) -> str:
    return "QOK" if word.startswith("qok") else word


def random_merge_set(words: list[str], target_tokens: int, rng: random.Random) -> set[str]:
    counts = Counter(word for word in words if not word.startswith("qok"))
    candidates = list(counts)
    rng.shuffle(candidates)
    merged, tokens = set(), 0
    for word in candidates:
        if tokens >= target_tokens:
            break

        merged.add(word)
        tokens += counts[word]

    return merged


def report_self_match(name: str, even: list[str], odd: list[str]) -> None:
    a = Block.from_words("even", even[:BLOCK])
    b = Block.from_words("odd", odd[:BLOCK])
    mapping, score = match(a, b)
    shared = [i for i, word in enumerate(a.vocabulary) if word in b.index]
    correct = {i for i in shared if b.vocabulary[mapping[i]] == a.vocabulary[i]}
    top50 = [i for i in shared if i < 50]
    print(
        f"  {name:<28} cosine {score:.3f}  unknown {a.unknown_share:.0%}  matched {len(correct) / len(shared):.0%}"
        f"  top 50 {sum(1 for i in top50 if i in correct) / len(top50):.0%}"
    )


if __name__ == "__main__":
    main()
