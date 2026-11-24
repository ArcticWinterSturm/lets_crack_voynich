"""
The autokey on the plain place before, the table learnt softly: a hidden chain of places (the battery's Latin over
the letters of the places), a symbol drawn from a table [row][symbol] at row = place - hidden * place before (the
first of a stretch at row = place), the table learnt by EM over the exact forward and backward sums. Diagnostics
of where the joint search breaks: the letters of the places learnt by swaps on the expected pairs of places (from
a random order, or `--given` the true one, `--swaps` from it, `--order-starts` restarts each round), or softly as
a hidden (letter, place) with the place of a letter learnt (`--soft`); the table from random, or `--true-table`
with `--spoilt` of its symbols on a random row.

Run from data/:
  PYTHONPATH=../scripts:.. ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-23_autokey/soft_em.py --hidden 5
"""

from __future__ import annotations

import time
import argparse

import numpy as np

from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import state_sweep as sweep

from window_climb import planted
from window_climb import rows_right
from window_climb import PLACES

ROUNDS = 150


def main() -> None:
    args = parse_args()
    lines, kinds = sweep.numbered(sweep.written(args.scheme))
    text = untwist.Text.of(lines, np.zeros((len(lines), max(sum(len(w) for w in line) for line in lines)), dtype=np.int64))
    rng = streams.np_rng(SEED, "autokey_soft", args.scheme, args.hidden, args.seed)
    language = untwist.language_of("latin")
    letters = untwist.letters_of("latin", len(text.symbols))
    plant, row_of, order = planted(text, kinds, rng, args.hidden, letters)
    lam = np.argsort(order)
    uni, chain = language_on(language, lam)
    rows = (np.arange(PLACES)[None, :] - args.hidden * np.arange(PLACES)[:, None]) % PLACES
    count = len(kinds)
    truth = np.full((PLACES, count), 1e-6)
    np.add.at(truth, (row_of, np.arange(count)), 1.0)
    truth /= truth.sum(1, keepdims=True)
    value, _, posterior, _, _ = forward_backward(plant, truth, rows, uni, chain)
    print(
        f"{len(plant.symbols)} symbols of {count}, hidden {args.hidden}; the true table {value / len(letters):.4f}, letters back {float((lam[posterior.argmax(1)] == letters).mean()):.3f}",
        flush=True,
    )
    if args.soft:
        for start in range(args.starts):
            started = time.time()
            table, places_of, value, posterior, rounds = learnt_softly(plant, count, rows, language, rng, args.heat, order if args.given else None)
            back = float((posterior.sum(2).argmax(1) == letters).mean())
            order_right = max(float(((a * places_of.argmax(1)) % PLACES == order).mean()) for a in range(1, PLACES))
            print(
                f"  start {start}: {value / len(letters):.4f}, letters back {back:.3f}, symbols on the right row {rows_right(table.argmax(0), row_of, plant):.3f}, order right {order_right:.2f}; {rounds} rounds, {time.time() - started:.0f} s",
                flush=True,
            )
        return

    for start in range(args.starts):
        started = time.time()
        table = truth.copy() if args.true_table else rng.dirichlet(np.ones(count), PLACES)
        if args.true_table and args.spoilt:
            spoilt = np.flatnonzero(rng.random(count) < args.spoilt)
            table[:, spoilt] = 1e-6
            table[rng.integers(PLACES, size=len(spoilt)), spoilt] = 1.0
            table /= table.sum(1, keepdims=True)
        found = lam.copy() if args.given else rng.permutation(PLACES)
        for _ in range(args.swaps):
            one, two = rng.choice(PLACES, size=2, replace=False)
            found[[one, two]] = found[[two, one]]
        uni, chain = language_on(language, found)
        before = -np.inf
        for round_ in range(ROUNDS):
            heat = min(1.0, args.heat + (1 - args.heat) * round_ / (ROUNDS * 0.6))
            value, counts, posterior, firsts, pairs = forward_backward(plant, table**heat / (table**heat).sum(1, keepdims=True), rows, uni, chain)
            table = counts + 1e-3
            table /= table.sum(1, keepdims=True)
            if not args.given or args.learn:
                found = order_climbed(language, found, firsts, pairs)
                for _ in range(args.order_starts):
                    other = order_climbed(language, rng.permutation(PLACES), firsts, pairs)
                    if order_value(language, other, firsts, pairs) > order_value(language, found, firsts, pairs) + 1e-9:
                        found = other
                uni, chain = language_on(language, found)
            if heat == 1.0 and value - before < 1e-5 * len(letters):
                break
            before = value
        back = float((found[posterior.argmax(1)] == letters).mean())
        print(
            f"  start {start}: {value / len(letters):.4f}, letters back {back:.3f}, symbols on the right row {rows_right(table.argmax(0), row_of, plant):.3f}; {round_ + 1} rounds, {time.time() - started:.0f} s",
            flush=True,
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--scheme", default="core")
    parser.add_argument("--hidden", type=int, default=5)
    parser.add_argument("--starts", type=int, default=4)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--heat", type=float, default=1.0, help="the power of the table in the first round (deterministic annealing below 1)")
    parser.add_argument("--given", action="store_true", help="diagnostic: the letters of the places given true")
    parser.add_argument("--swaps", type=int, default=0, help="with --given: so many random swaps of the true order at the start")
    parser.add_argument("--learn", action="store_true", help="with --given: the order starts true and is learnt on")
    parser.add_argument("--order-starts", type=int, default=0, help="random restarts of the climb of the order in every round")
    parser.add_argument("--true-table", action="store_true", help="diagnostic: the table starts true")
    parser.add_argument("--spoilt", type=float, default=0.0, help="with --true-table: this share of the symbols put on a random row")
    parser.add_argument("--soft", action="store_true", help="the hidden state a letter and its place, the place of a letter learnt softly")
    return parser.parse_args()


def learnt_softly(
    text: untwist.Text, count: int, rows: np.ndarray, language: untwist.Language, rng: np.random.Generator, heat0: float, order: np.ndarray | None = None
) -> tuple[np.ndarray, np.ndarray, float, np.ndarray, int]:
    """EM over (letter, place): the table [row][symbol], the place of a letter [letter][place]; the last likelihood, the posteriors, the rounds."""
    uni = np.exp2(language.uni)
    uni /= uni.sum()
    chain = np.exp2(language.pairs)
    chain /= chain.sum(1, keepdims=True)
    table = rng.dirichlet(np.ones(count), PLACES)
    places_of = rng.dirichlet(np.ones(PLACES) * 5, PLACES)
    if order is not None:
        places_of = 0.3 / PLACES + 0.7 * np.eye(PLACES)[order]
    before = -np.inf
    for round_ in range(ROUNDS):
        heat = min(1.0, heat0 + (1 - heat0) * round_ / (ROUNDS * 0.6))
        tempered = table**heat
        value, counts, posterior = forward_backward_soft(text, tempered / tempered.sum(1, keepdims=True), rows, uni, chain, places_of)
        table = counts + 1e-3
        table /= table.sum(1, keepdims=True)
        places_of = posterior.sum(0) + 1e-3
        places_of /= places_of.sum(1, keepdims=True)
        if heat == 1.0 and value - before < 1e-5 * len(text.symbols):
            break
        before = value
    return table, places_of, value, posterior, round_ + 1


def forward_backward_soft(
    text: untwist.Text, table: np.ndarray, rows: np.ndarray, uni: np.ndarray, chain: np.ndarray, places_of: np.ndarray
) -> tuple[float, np.ndarray, np.ndarray]:
    """
    The hidden state (letter, place): a letter after a letter by the language, its place by places_of, a symbol by
    the table at row = place - hidden * place before. The log2 likelihood, the expected counts [row][symbol], the
    posteriors [time][letter][place].
    """
    size = len(text.symbols)
    alpha = np.zeros((size, PLACES, PLACES))
    scale = np.zeros(size)
    for at in range(size):
        symbol = text.symbols[at]
        if text.starts[at]:
            alpha[at] = uni[:, None] * places_of * table[None, :, symbol]
        else:
            alpha[at] = (chain.T @ alpha[at - 1]) @ table[rows, symbol] * places_of
        scale[at] = alpha[at].sum()
        alpha[at] /= scale[at]
    beta = np.ones((size, PLACES, PLACES))
    counts = np.zeros_like(table)
    for at in range(size - 1, -1, -1):
        symbol = text.symbols[at]
        posterior = alpha[at] * beta[at]
        if text.starts[at]:
            counts[:, symbol] += posterior.sum(0)
            if at:
                beta[at - 1] = (uni[:, None] * places_of * table[None, :, symbol] * beta[at]).sum() / scale[at]
            continue

        emit = table[rows, symbol]
        weighted = places_of * beta[at]
        both = emit * (alpha[at - 1].T @ chain @ weighted) / scale[at]
        np.add.at(counts[:, symbol], rows.ravel(), both.ravel())
        beta[at - 1] = chain @ (weighted @ emit.T) / scale[at]
    return float(np.log2(scale).sum()), counts, alpha * beta


def language_on(language: untwist.Language, letters: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The language over the places whose letters are `letters`: the first place of a stretch, a place after a place."""
    uni = np.exp2(language.uni[letters])
    chain = np.exp2(language.pairs[np.ix_(letters, letters)])
    return uni / uni.sum(), chain / chain.sum(1, keepdims=True)


def order_climbed(language: untwist.Language, letters: np.ndarray, firsts: np.ndarray, pairs: np.ndarray) -> np.ndarray:
    """The letters of two places swapped while the expected log2 of the places under the language rises."""

    def value(of: np.ndarray) -> float:
        return order_value(language, of, firsts, pairs)

    letters = letters.copy()
    held = value(letters)
    moved = True
    while moved:
        moved = False
        for one in range(PLACES):
            for two in range(one + 1, PLACES):
                letters[[one, two]] = letters[[two, one]]
                now = value(letters)
                if now > held + 1e-9:
                    held, moved = now, True
                else:
                    letters[[one, two]] = letters[[two, one]]
    return letters


def order_value(language: untwist.Language, letters: np.ndarray, firsts: np.ndarray, pairs: np.ndarray) -> float:
    return float(firsts @ language.uni[letters] + (pairs * language.pairs[np.ix_(letters, letters)]).sum())


def forward_backward(
    text: untwist.Text, table: np.ndarray, rows: np.ndarray, uni: np.ndarray, chain: np.ndarray
) -> tuple[float, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """The log2 likelihood, the expected counts [row][symbol], the posteriors of the places, the expected first places and pairs of places."""
    size = len(text.symbols)
    emit = table[rows]  # [before][place][symbol]
    alpha = np.zeros((size, PLACES))
    scale = np.zeros(size)
    pairs = np.zeros((PLACES, PLACES))
    for at in range(size):
        symbol = text.symbols[at]
        if text.starts[at]:
            alpha[at] = uni * table[:, symbol]
        else:
            alpha[at] = alpha[at - 1] @ (chain * emit[:, :, symbol])
        scale[at] = alpha[at].sum()
        alpha[at] /= scale[at]
    beta = np.ones((size, PLACES))
    counts = np.zeros_like(table)
    for at in range(size - 1, -1, -1):
        symbol = text.symbols[at]
        if text.starts[at]:
            counts[:, symbol] += alpha[at] * beta[at]
            if at:
                beta[at - 1] = (uni * table[:, symbol]) @ beta[at] / scale[at]
            continue

        step = chain * emit[:, :, symbol]
        both = alpha[at - 1][:, None] * step * beta[at][None, :] / scale[at]
        np.add.at(counts[:, symbol], rows.ravel(), both.ravel())
        pairs += both
        beta[at - 1] = (step @ beta[at]) / scale[at]
    posterior = alpha * beta
    return (float(np.log2(scale).sum()), counts, posterior, posterior[text.starts].sum(0), pairs)


if __name__ == "__main__":
    main()
