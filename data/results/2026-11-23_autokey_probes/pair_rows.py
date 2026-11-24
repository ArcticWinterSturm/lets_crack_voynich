"""
The autokey with no order of the alphabet in the search: the hidden chain is the LETTERS (the battery's Latin over
the 17 classes, no permutation anywhere), a pair of letters (before, now) is written from one row rho[before][now]
of a table [row][symbol], the first letter of a stretch from row rho0[letter]. rho, rho0 and the table are learnt by
EM (rho by the row that explains the pair's expected symbols best). The autokey with a shuffled alphabet is the
case rho[a][b] = sigma(order[b] - hidden * order[a]); its order and multiplier are read off rho afterwards.

Run from data/:
  PYTHONPATH=../scripts:.. ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-23_autokey/pair_rows.py --hidden 5
"""

from __future__ import annotations

import time
import argparse

import numpy as np
from scipy.optimize import linear_sum_assignment

from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import state_sweep as sweep

from window_climb import planted
from window_climb import PLACES

ROUNDS = 200


def main() -> None:
    args = parse_args()
    lines, kinds = sweep.numbered(sweep.written(args.scheme))
    text = untwist.Text.of(lines, np.zeros((len(lines), max(sum(len(w) for w in line) for line in lines)), dtype=np.int64))
    rng = streams.np_rng(SEED, "autokey_pair_rows", args.scheme, args.hidden, args.seed)
    language = untwist.language_of("latin")
    letters = untwist.letters_of("latin", len(text.symbols))
    plant, row_of, order = planted(text, kinds, rng, args.hidden, letters)
    count = len(kinds)
    uni = np.exp2(language.uni)
    uni /= uni.sum()
    chain = np.exp2(language.pairs)
    chain /= chain.sum(1, keepdims=True)
    true_rho = (order[None, :] - args.hidden * order[:, None]) % PLACES
    truth = np.full((PLACES, count), 1e-6)
    np.add.at(truth, (row_of, np.arange(count)), 1.0)
    truth /= truth.sum(1, keepdims=True)
    value = forward_backward(plant, truth, true_rho, order, uni, chain, count)[0]
    print(f"{len(plant.symbols)} symbols of {count}, hidden {args.hidden}; the truth {value / len(letters):.4f}", flush=True)
    for start in range(args.starts):
        started = time.time()
        table = rng.dirichlet(np.ones(count), PLACES)
        rho, rho0 = rng.integers(PLACES, size=(PLACES, PLACES)), rng.integers(PLACES, size=PLACES)
        left, right, shift = rng.permutation(PLACES), rng.permutation(PLACES), 0
        if args.latin:
            rho, rho0 = (left[:, None] + right[None, :]) % PLACES, (right + shift) % PLACES
        before = -np.inf
        for round_ in range(ROUNDS):
            value, counts, posterior, pair_counts, first_counts = forward_backward(plant, table, rho, rho0, uni, chain, count)
            table = counts + 1e-3
            table /= table.sum(1, keepdims=True)
            fit = pair_counts @ np.log(table).T  # [before][now][row]
            first_fit = first_counts @ np.log(table).T  # [letter][row]
            if args.latin:
                left, right, shift = latin_fitted(fit, first_fit, left, right)
                rho, rho0 = (left[:, None] + right[None, :]) % PLACES, (right + shift) % PLACES
            else:
                rho, rho0 = fit.argmax(2), first_fit.argmax(1)
            if value - before < 1e-6 * len(letters):
                break
            before = value
        back = float((posterior.argmax(1) == letters).mean())
        print(
            f"  start {start}: {value / len(letters):.4f}, letters back {back:.3f}, pairs on a row of the truth {square_match(rho, true_rho, chain, uni):.3f}; {round_ + 1} rounds, {time.time() - started:.0f} s",
            flush=True,
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--scheme", default="core")
    parser.add_argument("--hidden", type=int, default=5)
    parser.add_argument("--starts", type=int, default=4)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--latin", action="store_true", help="rho = left[before] + right[now], two permutations (a Latin square of the cyclic kind)")
    return parser.parse_args()


def latin_fitted(fit: np.ndarray, first_fit: np.ndarray, left: np.ndarray, right: np.ndarray) -> tuple[np.ndarray, np.ndarray, int]:
    """
    left and right in turn by an exact assignment until they stand, then the row of the first letter of a stretch
    as right + shift: fit [before][now][row] the expected log of the pair's symbols were it written from that row.
    """
    rows = np.arange(PLACES)
    for _ in range(20):
        gain_right = np.array([[fit[rows, now, (left + value) % PLACES].sum() for value in rows] for now in rows])
        _, new_right = linear_sum_assignment(-gain_right)
        gain_left = np.array([[fit[before, rows, (value + new_right) % PLACES].sum() for value in rows] for before in rows])
        _, new_left = linear_sum_assignment(-gain_left)
        if (new_right == right).all() and (new_left == left).all():
            break
        left, right = new_left, new_right
    shift = int(np.argmax([first_fit[rows, (right + value) % PLACES].sum() for value in rows]))
    return left, right, shift


def square_match(rho: np.ndarray, truth: np.ndarray, chain: np.ndarray, uni: np.ndarray) -> float:
    """The weight of the pairs of letters whose found row maps to their true row under the best renaming of the rows (each found row to its commonest true row)."""
    weight = uni[:, None] * chain
    joint = np.zeros((PLACES, PLACES))
    np.add.at(joint, (rho.ravel(), truth.ravel()), weight.ravel())
    return float(joint.max(1).sum() / joint.sum())


def forward_backward(
    text: untwist.Text, table: np.ndarray, rho: np.ndarray, rho0: np.ndarray, uni: np.ndarray, chain: np.ndarray, count: int
) -> tuple[float, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """The log2 likelihood; the expected counts [row][symbol]; the posteriors of the letters; the expected [before][now][symbol] and [first letter][symbol]."""
    size = len(text.symbols)
    alpha = np.zeros((size, PLACES))
    scale = np.zeros(size)
    for at in range(size):
        symbol = text.symbols[at]
        if text.starts[at]:
            alpha[at] = uni * table[rho0, symbol]
        else:
            alpha[at] = alpha[at - 1] @ (chain * table[rho, symbol])
        scale[at] = alpha[at].sum()
        alpha[at] /= scale[at]
    beta = np.ones((size, PLACES))
    pair_counts = np.zeros((PLACES, PLACES, count))
    first_counts = np.zeros((PLACES, count))
    for at in range(size - 1, -1, -1):
        symbol = text.symbols[at]
        if text.starts[at]:
            first_counts[:, symbol] += alpha[at] * beta[at]
            if at:
                beta[at - 1] = (uni * table[rho0, symbol]) @ beta[at] / scale[at]
            continue

        step = chain * table[rho, symbol]
        pair_counts[:, :, symbol] += alpha[at - 1][:, None] * step * beta[at][None, :] / scale[at]
        beta[at - 1] = (step @ beta[at]) / scale[at]
    counts = np.zeros((PLACES, count))
    np.add.at(counts, rho.ravel(), pair_counts.reshape(PLACES * PLACES, count))
    np.add.at(counts, rho0, first_counts)
    return float(np.log2(scale).sum()), counts, alpha * beta, pair_counts, first_counts


if __name__ == "__main__":
    main()
