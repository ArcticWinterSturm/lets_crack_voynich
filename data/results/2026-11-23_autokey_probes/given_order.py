"""
The autokey on the plain place before, with the order of the alphabet and the multiplier GIVEN: the table
[row][symbol] learnt by EM over the exact forward and backward sums (soft_em.forward_backward), the best of the
starts by its likelihood, its places through the battery. The inner loop of any search whose outer loop proposes
orders (from the wheel, or the order of box.plaintext.latin17); how often it finds the table, on how much text.

Null      the same planted text with the words of every line in another order (the chain of the autokey broken),
          searched by the same code.

Run from data/:
  PYTHONPATH=../scripts:.. ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-23_autokey/given_order.py --hidden 5 --battery
"""

from __future__ import annotations

import time
import argparse

import numpy as np

from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import state_sweep as sweep

from soft_em import language_on
from soft_em import forward_backward
from window_climb import planted
from window_climb import rows_right
from window_climb import FOUR_PAGES
from window_climb import PLACES

ROUNDS = 150


def main() -> None:
    args = parse_args()
    words = sweep.written(args.scheme)
    if args.four:
        words = [line for line in words if line[0].page in FOUR_PAGES]
    lines, kinds = sweep.numbered(words)
    text = untwist.Text.of(lines, np.zeros((len(lines), max(sum(len(w) for w in line) for line in lines)), dtype=np.int64))
    for seed in args.seeds:
        run_seed(args, seed, lines, kinds, text)


def run_seed(args: argparse.Namespace, seed: int, lines: list[list[tuple[int, ...]]], kinds: np.ndarray, text: untwist.Text) -> None:
    rng = streams.np_rng(SEED, "autokey_given_order", args.scheme, args.hidden, seed, args.four)
    language = untwist.language_of("latin")
    letters = untwist.letters_of("latin", len(text.symbols))
    plant, row_of, order = planted(text, kinds, rng, args.hidden, letters)
    uni, chain = language_on(language, np.argsort(order))
    rows = (np.arange(PLACES)[None, :] - args.hidden * np.arange(PLACES)[:, None]) % PLACES
    count = len(kinds)
    truth = np.full((PLACES, count), 1e-6)
    np.add.at(truth, (row_of, np.arange(count)), 1.0)
    truth /= truth.sum(1, keepdims=True)
    size = len(letters)
    print(
        f"{args.scheme} {'four pages' if args.four else 'eight pages'}, seed {seed}: {size} symbols of {count}, hidden {args.hidden}; the true table {forward_backward(plant, truth, rows, uni, chain)[0] / size:.4f}",
        flush=True,
    )
    for name, searched in (("planted", plant), ("null", shuffled(plant, lines, rng)))[: 1 if args.no_null else 2]:
        started = time.time()
        found = []
        for _ in range(args.starts):
            table, value, posterior = learnt(searched, count, rows, uni, chain, rng)
            found.append((value, table, posterior))
        values = np.array([one[0] for one in found]) / size
        value, table, posterior = max(found, key=lambda one: one[0])
        places = posterior.argmax(1)
        line = f"  {name}: starts {np.round(values, 4).tolist()}; best {value / size:.4f}"
        if name == "planted":
            line += f", letters back {float((np.argsort(order)[places] == letters).mean()):.3f}, symbols on the right row {rows_right(table.argmax(0), row_of, plant):.3f}"
        print(f"{line}; {time.time() - started:.0f} s", flush=True)
        if args.battery:
            judged = untwist.judged_by_battery(sections_of(places, lines), seed=1)
            print(f"    the battery: {judged['battery']}", flush=True)
            print(f"    it reads: {judged['latin'][:160]}", flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--scheme", default="core")
    parser.add_argument("--hidden", type=int, default=5)
    parser.add_argument("--starts", type=int, default=4)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0])
    parser.add_argument("--four", action="store_true", help="only RemoteFox's four pages")
    parser.add_argument("--battery", action="store_true")
    parser.add_argument("--no-null", action="store_true")
    return parser.parse_args()


def learnt(
    text: untwist.Text, count: int, rows: np.ndarray, uni: np.ndarray, chain: np.ndarray, rng: np.random.Generator
) -> tuple[np.ndarray, float, np.ndarray]:
    table = rng.dirichlet(np.ones(count), PLACES)
    before = -np.inf
    for _ in range(ROUNDS):
        value, counts, posterior, _, _ = forward_backward(text, table, rows, uni, chain)
        table = counts + 1e-3
        table /= table.sum(1, keepdims=True)
        if value - before < 1e-5 * len(text.symbols):
            break
        before = value
    return table, value, posterior


def shuffled(text: untwist.Text, lines: list[list[tuple[int, ...]]], rng: np.random.Generator) -> untwist.Text:
    """The text with the words of every line in another order."""
    at, out = 0, []
    for line in lines:
        words = []
        for word in line:
            words.append(text.symbols[at : at + len(word)])
            at += len(word)
        out += [words[one] for one in rng.permutation(len(words))]
    return untwist.Text(np.concatenate(out), text.turns, text.starts)


def sections_of(places: np.ndarray, lines: list[list[tuple[int, ...]]]) -> untwist.Sections:
    read = iter(places.tolist())
    return [[tuple(next(read) for _ in word) for word in line] for line in lines]


if __name__ == "__main__":
    main()
