from __future__ import annotations

import math
import numpy as np
from markov_match import TOP
from markov_match import BLOCK
from collections import Counter
from markov_match import UNKNOWN
from merge_test import merge_qok
from dataclasses import dataclass
from merge_test import interleave
from markov_match import load_corpora
from merge_test import interleaved_voynich_b
from scipy.optimize import linear_sum_assignment

PIN_BONUS = 1e6
ITERATIONS = 40


def main() -> None:
    corpora = load_corpora()
    even_b, odd_b = interleaved_voynich_b()
    pairs = {name: interleave(corpora[name]) for name in ("Latin", "Old Czech", "Czech", "Italian", "Spanish")}
    pairs["Voynich B"] = (even_b, odd_b)
    pairs["Voynich B qok"] = ([merge_qok(w) for w in even_b], [merge_qok(w) for w in odd_b])

    print("== self match (even vs odd), matched / top 50 / cosine")
    for name, (even, odd) in pairs.items():
        cells = []
        for hops in ((1,), (1, 2)):
            a = Block.from_words(even[:BLOCK], hops)
            b = Block.from_words(odd[:BLOCK], hops)
            mapping, score = match(a, b)
            matched, top50 = recovery(a, b, mapping)
            cells.append(f"hops {hops}: {matched:4.0%} {top50:4.0%} {score:.3f}")
        print(f"  {name:<14} " + "   |   ".join(cells))

    print("\n== hops (1, 2): language vs itself, vs Voynich B, vs Voynich B qok")
    voynich = Block.from_words(even_b[:BLOCK], (1, 2))
    voynich_qok = Block.from_words([merge_qok(w) for w in even_b][:BLOCK], (1, 2))
    for name in ("Latin", "Old Czech", "Czech", "Italian", "Spanish"):
        even, odd = pairs[name]
        own = Block.from_words(even[:BLOCK], (1, 2))
        _, self_score = match(own, Block.from_words(odd[:BLOCK], (1, 2)))
        _, voynich_score = match(own, voynich)
        _, qok_score = match(own, voynich_qok)
        print(f"  {name:<10} self {self_score:.3f}   Voynich B {voynich_score:.3f}   Voynich B qok {qok_score:.3f}")


def match(a: Block, b: Block) -> tuple[np.ndarray, float]:
    """
    Find one word permutation that overlays all of b's hop matrices onto a's at once.

    Maximizes sum_k trace(A_k P B_k P^T) with FAQ: Frank-Wolfe over doubly
    stochastic matrices, then projection to the nearest permutation. The unknown
    node is pinned to itself through a large bonus in the assignment step.
    Runs from the frequency-rank identity and from the barycenter, keeps the better.
    """
    n = TOP + 1
    best_mapping, best_value = None, -math.inf
    for start in (np.eye(n), np.full((n, n), 1 / n)):
        mapping = frank_wolfe(a.matrices, b.matrices, start)
        permutation = np.eye(n)[mapping]
        value = objective(a.matrices, b.matrices, permutation)
        if value > best_value:
            best_mapping, best_value = mapping, value

    return best_mapping, cosine(a.matrices, b.matrices, best_mapping)


def frank_wolfe(a_matrices: list[np.ndarray], b_matrices: list[np.ndarray], start: np.ndarray) -> np.ndarray:
    p = start.copy()
    for _ in range(ITERATIONS):
        gradient = sum(a @ p @ b.T + a.T @ p @ b for a, b in zip(a_matrices, b_matrices))
        q = assignment_matrix(gradient)
        d = q - p
        quadratic = sum(np.trace(a.T @ d @ b @ d.T) for a, b in zip(a_matrices, b_matrices))
        linear = sum(np.trace(a.T @ d @ b @ p.T) + np.trace(a.T @ p @ b @ d.T) for a, b in zip(a_matrices, b_matrices))
        step = best_step(quadratic, linear)
        if step == 0:
            break

        p = p + step * d

    return assignment(p)


def best_step(quadratic: float, linear: float) -> float:
    if quadratic < 0:
        return float(min(1, max(0, -linear / (2 * quadratic))))
    return 1.0 if quadratic + linear > 0 else 0.0


def assignment(weights: np.ndarray) -> np.ndarray:
    weights = weights.copy()
    weights[UNKNOWN, UNKNOWN] += PIN_BONUS
    rows, cols = linear_sum_assignment(-weights)
    return cols[np.argsort(rows)]


def assignment_matrix(weights: np.ndarray) -> np.ndarray:
    return np.eye(len(weights))[assignment(weights)]


def objective(a_matrices: list[np.ndarray], b_matrices: list[np.ndarray], p: np.ndarray) -> float:
    return float(sum(np.trace(a.T @ p @ b @ p.T) for a, b in zip(a_matrices, b_matrices)))


def cosine(a_matrices: list[np.ndarray], b_matrices: list[np.ndarray], mapping: np.ndarray) -> float:
    dot, norm_a, norm_b = 0.0, 0.0, 0.0
    for a, b in zip(a_matrices, b_matrices):
        x = a[:TOP, :TOP]
        y = b[np.ix_(mapping, mapping)][:TOP, :TOP]
        dot += (x * y).sum()
        norm_a += (x * x).sum()
        norm_b += (y * y).sum()
    return dot / math.sqrt(norm_a * norm_b)


def recovery(a: Block, b: Block, mapping: np.ndarray) -> tuple[float, float]:
    shared = [i for i, word in enumerate(a.vocabulary) if word in b.index]
    correct = {i for i in shared if b.vocabulary[mapping[i]] == a.vocabulary[i]}
    top50 = [i for i in shared if i < 50]
    return len(correct) / len(shared), sum(1 for i in top50 if i in correct) / len(top50)


@dataclass
class Block:
    vocabulary: list[str]
    index: dict[str, int]
    matrices: list[np.ndarray]

    @classmethod
    def from_words(cls, words: list[str], hops: tuple[int, ...]) -> Block:
        vocabulary = [word for word, _ in Counter(words).most_common(TOP)]
        index = {word: i for i, word in enumerate(vocabulary)}
        ids = [index.get(word, UNKNOWN) for word in words]
        matrices = []
        for hop in hops:
            counts = np.zeros((TOP + 1, TOP + 1))
            for current, later in zip(ids, ids[hop:]):
                counts[current, later] += 1
            matrices.append(np.sqrt(counts / counts.sum()))

        return cls(vocabulary, index, matrices)


if __name__ == "__main__":
    main()
