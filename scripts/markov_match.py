from __future__ import annotations

import re
import html
import math
import random
import numpy as np
from pathlib import Path
from collections import Counter
from q_marker import read_lines
from dataclasses import dataclass
from scipy.optimize import quadratic_assignment

TOP = 200
BLOCK = 10_000
UNKNOWN = TOP


def main() -> None:
    corpora = load_corpora()
    report_start_end_entropy(corpora)

    blocks = cut_blocks(corpora)
    rng = random.Random(408)
    blocks.append(shuffled(blocks, "Latin-1", rng))
    blocks.append(shuffled(blocks, "Voynich B-1", rng))

    print(f"\n== blocks of {BLOCK} tokens, top {TOP} words + unknown")
    for block in blocks:
        print(f"  {block.name:<14} unknown share {block.unknown_share:.0%}")

    report_self_recovery(blocks)
    report_similarity(blocks)


def load_corpora() -> dict[str, list[str]]:
    lucanor = Path("spanish_lucanor.txt").read_text().splitlines()[505:8843]
    corpora = {
        "Latin": Path("latin_caesar.txt").read_text().split(),
        "German": plain_words(Path("german_ackermann.html.txt").read_text()),
        "Old Czech": plain_words(Path("czech_dalimil.txt").read_text()),
        "Czech": plain_words(Path("czech_babicka.txt").read_text()),
        "Italian": plain_words(Path("italian_boccaccio.txt").read_text()),
        "Spanish": plain_words("\n".join(lucanor)),
    }

    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.locus_type == "P"]
    for language in ("A", "B"):
        corpora[f"Voynich {language}"] = [w for line in lines if line.language == language for w in line.words]

    return corpora


def plain_words(text: str) -> list[str]:
    return re.findall(r"[^\W\d_]+", html.unescape(text).lower())


def report_start_end_entropy(corpora: dict[str, list[str]]) -> None:
    print("== entropy of first vs last letter")
    for name, words in corpora.items():
        pattern = r"c[ktpf]h|[cs]h|." if name.startswith("Voynich") else r"ch|."
        split = [re.findall(pattern, w) for w in words if "?" not in w]
        first = entropy(Counter(w[0] for w in split if w))
        last = entropy(Counter(w[-1] for w in split if w))
        print(f"  {name:<10} start {first:.2f}  end {last:.2f}  diff {first - last:+.2f}")


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


def cut_blocks(corpora: dict[str, list[str]]) -> list[Block]:
    blocks = []
    for name, words in corpora.items():
        for index in range(2):
            chunk = words[index * BLOCK : (index + 1) * BLOCK]
            if len(chunk) == BLOCK:
                blocks.append(Block.from_words(f"{name}-{index + 1}", chunk))
    return blocks


def shuffled(blocks: list[Block], name: str, rng: random.Random) -> Block:
    source = next(block for block in blocks if block.name == name)
    words = rng.sample(source.words, len(source.words))
    return Block.from_words(f"{name} shuf", words)


def report_self_recovery(blocks: list[Block]) -> None:
    """
    Match the two halves of the same language and count correctly paired words.

    This is the cipher-free sanity check: both halves use the same vocabulary, so
    a correct match pairs each word with itself. Frequency rank alone is the
    baseline the Markov structure has to beat.
    """
    print("\n== same language, block 1 vs block 2: words paired with themselves")
    by_name = {block.name: block for block in blocks}
    for block in blocks:
        if not block.name.endswith("-1") or block.name[:-2] + "-2" not in by_name:
            continue

        other = by_name[block.name[:-2] + "-2"]
        mapping, _ = match(block, other)
        shared = [i for i, word in enumerate(block.vocabulary) if word in other.index]
        by_rank = sum(1 for i in shared if other.vocabulary[i] == block.vocabulary[i])
        by_markov = sum(1 for i in shared if other.vocabulary[mapping[i]] == block.vocabulary[i])
        top50 = [i for i in shared if i < 50]
        markov50 = sum(1 for i in top50 if other.vocabulary[mapping[i]] == block.vocabulary[i])
        print(
            f"  {block.name[:-2]:<10} shared {len(shared)}: frequency rank {by_rank / len(shared):.0%},"
            f" Markov match {by_markov / len(shared):.0%} (top 50: {markov50 / len(top50):.0%})"
        )


def report_similarity(blocks: list[Block]) -> None:
    print("\n== similarity after best word permutation (cosine of sqrt bigram matrices)")
    names = [block.name for block in blocks]
    scores = np.zeros((len(blocks), len(blocks)))
    for i, a in enumerate(blocks):
        for j in range(i + 1, len(blocks)):
            _, scores[i, j] = match(a, blocks[j])
            scores[j, i] = scores[i, j]

    print(" " * 15 + " ".join(f"{n[:6]:>6}" for n in names))
    for i, name in enumerate(names):
        print(f"{name:<15}" + " ".join("   -  " if i == j else f"{scores[i, j]:6.3f}" for j in range(len(names))))

    print("\n== nearest blocks")
    for i, name in enumerate(names):
        order = [j for j in np.argsort(-scores[i]) if j != i][:4]
        print(f"  {name:<15} " + ", ".join(f"{names[j]} {scores[i, j]:.3f}" for j in order))


def match(a: Block, b: Block) -> tuple[np.ndarray, float]:
    """
    Find the word permutation that best overlays b's bigram matrix onto a's.

    The unknown-word node is pinned to itself; everything else is free. FAQ is a
    local optimizer, so it starts from both the frequency-rank identity and the
    barycenter and keeps the better optimum.
    """
    seed = np.array([[UNKNOWN, UNKNOWN]])
    best = None
    for start in (np.eye(TOP), "barycenter"):
        result = quadratic_assignment(
            a.matrix, b.matrix, method="faq", options={"maximize": True, "partial_match": seed, "P0": start}
        )
        if best is None or result.fun > best.fun:
            best = result

    mapping = best.col_ind
    permuted = b.matrix[np.ix_(mapping, mapping)]
    return mapping, cosine(a.matrix[:TOP, :TOP], permuted[:TOP, :TOP])


def cosine(x: np.ndarray, y: np.ndarray) -> float:
    return float((x * y).sum() / math.sqrt((x * x).sum() * (y * y).sum()))


@dataclass
class Block:
    name: str
    words: list[str]
    vocabulary: list[str]
    index: dict[str, int]
    matrix: np.ndarray
    unknown_share: float

    @classmethod
    def from_words(cls, name: str, words: list[str]) -> Block:
        vocabulary = [word for word, _ in Counter(words).most_common(TOP)]
        index = {word: i for i, word in enumerate(vocabulary)}
        ids = [index.get(word, UNKNOWN) for word in words]
        counts = np.zeros((TOP + 1, TOP + 1))
        for current, following in zip(ids, ids[1:]):
            counts[current, following] += 1

        unknown_share = ids.count(UNKNOWN) / len(ids)
        return cls(name, words, vocabulary, index, np.sqrt(counts / counts.sum()), unknown_share)


if __name__ == "__main__":
    main()
