"""
The autokey on the plain place before, searched with a score that has no cliff.

Model     a letter lies on a place of the row in an unknown order; a symbol has a row; inside a stretch (a line or
          a page) place = row(symbol) + hidden * (place before), the first place of a stretch = its row.
Score     a window score: log2 P(row_t | the J-1 rows before it), the place before the window summed over its 17
          values (each window on its own), the places in the window then follow from the rows; the language is
          the battery's Latin over the letters of the places (untwist.Language) + the channel of homophones. A
          wrong row of one symbol spoils the J windows over each of its places and nothing after them, where the
          exact score (one sum over the place before a whole stretch) loses everything after it.
Search    untwist's climb with this score: every symbol to its best row (all 17 at once), the letters of two places
          swapped while it helps; random starts, the best kept.
Control   held-out Latin planted with a random order and the given multiplier; the letters given back by the exact
          recursion with the found rows; the score of the truth beside the found one.

Run from data/:
  PYTHONPATH=../scripts:.. ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-23_autokey/window_climb.py --hidden 5
"""

from __future__ import annotations

import time
import argparse

import numpy as np

from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import disc_reader
from analysis.slovo import state_sweep as sweep

PLACES = 17
FOUR_PAGES = ("f66r", "f58r", "f49v", "f85r1")


def main() -> None:
    args = parse_args()
    words = sweep.written(args.scheme)
    if args.four:
        words = [line for line in words if line[0].page in FOUR_PAGES]
    lines, kinds = sweep.numbered(words)
    text = untwist.Text.of(lines, np.zeros((len(lines), max(sum(len(w) for w in line) for line in lines)), dtype=np.int64))
    if args.stretch == "page":
        text = by_pages(text, words)
    rng = streams.np_rng(SEED, "autokey_window", args.scheme, args.hidden, args.seed, args.four, args.stretch)
    language = untwist.language_of("latin")
    letters = untwist.letters_of("latin", len(text.symbols))
    plant, row_of, order = planted(text, kinds, rng, args.hidden, letters)
    truth_letters = np.argsort(order)
    count = len(kinds)
    window = Window(plant, count, args.hidden, args.window, language)
    truth = window.score(row_of, truth_letters)
    print(
        f"{args.scheme} {'four pages' if args.four else 'eight pages'}, stretch {args.stretch}: {len(plant.symbols)} symbols of {count}, hidden {args.hidden}, window {args.window}; truth {truth / len(letters):.4f}",
        flush=True,
    )
    if args.begin == "landscape":
        for kept in np.linspace(1.0, 0.0, 11):
            values = []
            for _ in range(3):
                rows = row_of.copy()
                spoilt = rng.random(count) >= kept
                rows[spoilt] = rng.integers(PLACES, size=int(spoilt.sum()))
                values.append(window.score(rows, truth_letters) / len(letters))
            print(f"  {kept:.1f} of the symbols on their row: {np.mean(values):.4f}", flush=True)
        return

    for start in range(args.starts):
        started = time.time()
        rows = row_of.copy() if args.begin == "truth" else rng.integers(PLACES, size=count)
        found = truth_letters.copy() if args.begin in ("truth", "letters") else rng.permutation(PLACES)
        if args.sweeps:
            rows, found = annealed(window, rows, found, rng, args.sweeps, args.beta, fixed_letters=args.begin == "letters")
        rows, found = climbed(window, rows, found, rng)
        value = window.score(rows, found)
        back = float((found[decrypted(plant, rows, args.hidden)] == letters).mean())
        right = rows_right(rows, row_of, plant)
        print(
            f"  start {start}: {value / len(letters):.4f}, letters back {back:.3f}, symbols on the right row (up to a multiple) {right:.3f}; {time.time() - started:.0f} s",
            flush=True,
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--scheme", default="core")
    parser.add_argument("--hidden", type=int, default=5)
    parser.add_argument("--window", type=int, default=4)
    parser.add_argument("--starts", type=int, default=5)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--four", action="store_true", help="only RemoteFox's four pages")
    parser.add_argument("--stretch", choices=("line", "page"), default="line")
    parser.add_argument("--sweeps", type=int, default=0, help="sweeps of annealing before the climb")
    parser.add_argument("--beta", type=float, nargs=2, default=(0.05, 2.0), help="the inverse temperature at the first and the last sweep")
    parser.add_argument(
        "--begin",
        choices=("random", "letters", "truth", "landscape"),
        default="random",
        help="diagnostics: start from the true letters, or from the whole truth",
    )
    return parser.parse_args()


def by_pages(text: untwist.Text, words: list[list[sweep.Word]]) -> untwist.Text:
    pages = np.array([word.page for line in words for word in line for _ in word.symbols])
    starts = np.zeros(len(pages), dtype=bool)
    starts[0] = True
    starts[1:] = pages[1:] != pages[:-1]
    return untwist.Text(text.symbols, text.turns, starts)


def planted(text: untwist.Text, kinds: np.ndarray, rng: np.random.Generator, hidden: int, letters: np.ndarray) -> tuple[untwist.Text, np.ndarray, np.ndarray]:
    """Latin written by the autokey: row = place - hidden * place before (0 before a stretch); the plant, the row of every symbol, the order."""
    order = rng.permutation(PLACES)
    places = order[letters]
    before = np.roll(places, 1)
    before[text.starts] = 0
    rows = (places - hidden * before) % PLACES
    row_of = np.zeros(len(kinds), dtype=np.int64)
    homophones = {}
    for kind in np.unique(kinds):
        homophones[int(kind)] = disc_reader.symbols_of_moves(np.flatnonzero(kinds == kind), rng)
        for row, own in enumerate(homophones[int(kind)]):
            row_of[own] = row
    symbols = np.array([int(rng.choice(homophones[int(kind)][row])) for kind, row in zip(kinds[text.symbols], rows)])
    return untwist.Text(symbols, text.turns, text.starts), row_of, order


def decrypted(text: untwist.Text, rows: np.ndarray, hidden: int) -> np.ndarray:
    """The places by the exact recursion."""
    read = rows[text.symbols]
    out = np.zeros(len(read), dtype=np.int64)
    place = 0
    for at, row in enumerate(read):
        place = row if text.starts[at] else (row + hidden * place) % PLACES
        out[at] = place
    return out


def rows_right(rows: np.ndarray, truth: np.ndarray, text: untwist.Text) -> float:
    """The share of the text's symbols whose row is right up to a multiple of all rows (a symmetry of the cipher)."""
    weight = np.bincount(text.symbols, minlength=len(rows))
    return max(float(weight[(a * rows) % PLACES == truth].sum() / weight.sum()) for a in range(1, PLACES))


def climbed(window: Window, rows: np.ndarray, letters: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    value = window.score(rows, letters)
    while True:
        rows = window.rows_climbed(rows, letters, rng)
        letters = window.letters_climbed(rows, letters)
        now = window.score(rows, letters)
        if now <= value + 1e-9:
            return rows, letters
        value = now


def annealed(
    window: Window, rows: np.ndarray, letters: np.ndarray, rng: np.random.Generator, sweeps: int, beta: tuple[float, float], fixed_letters: bool = False
) -> tuple[np.ndarray, np.ndarray]:
    """Heat-bath sweeps over the rows of the symbols, the inverse temperature rising geometrically; the letters climbed every tenth sweep."""
    rows = rows.copy()
    for step in range(sweeps):
        heat = beta[0] * (beta[1] / beta[0]) ** (step / max(sweeps - 1, 1))
        rows = window.rows_sampled(rows, letters, rng, heat)
        if not fixed_letters and step % 10 == 9:
            letters = window.letters_climbed(rows, letters)
        if step % 50 == 49:
            print(f"    sweep {step + 1}, beta {heat:.3f}: {window.score(rows, letters) / len(window.text.symbols):.4f}", flush=True)
    return rows, letters


def lse2(values: np.ndarray) -> np.ndarray:
    top = values.max(-1)
    return top + np.log2(np.exp2(values - top[..., None]).sum(-1))


class Window:
    """The window score of a text (module, Score) and the moves of its climb."""

    def __init__(self, text: untwist.Text, count: int, hidden: int, size: int, language: untwist.Language) -> None:
        self.text, self.count, self.hidden, self.size, self.language = (text, count, hidden, size, language)
        pad = size - 1
        self.symbols = np.concatenate([np.full(pad, -1), text.symbols])
        self.starts = np.concatenate([np.ones(pad, dtype=bool), text.starts])
        self.at = np.arange(len(text.symbols))[:, None] + np.arange(size)[None, :]
        self.of_symbol = np.bincount(text.symbols, minlength=count).astype(float)
        self.where = [np.flatnonzero(text.symbols == symbol) for symbol in range(count)]

    def score(self, rows: np.ndarray, letters: np.ndarray) -> float:
        return float(self.terms(self.rows_at(rows, self.at), self.starts[self.at], letters).sum() + self.channel(rows))

    def rows_at(self, rows: np.ndarray, at: np.ndarray) -> np.ndarray:
        return np.where(self.symbols[at] >= 0, rows[np.maximum(self.symbols[at], 0)], 0)

    def channel(self, rows: np.ndarray) -> float:
        return untwist.channel(self.of_symbol, np.bincount(rows, weights=self.of_symbol, minlength=PLACES))

    def terms(self, rows: np.ndarray, starts: np.ndarray, letters: np.ndarray) -> np.ndarray:
        """[..., window] -> [...]: log2 P(the last row | the rows before it in the window)."""
        uni, pairs = (self.language.uni[letters], self.language.pairs[np.ix_(letters, letters)])
        place = np.broadcast_to(np.arange(PLACES), rows.shape[:-1] + (PLACES,))
        value = np.broadcast_to(uni, place.shape).copy()
        before = None
        for step in range(self.size):
            row, start = rows[..., step, None], starts[..., step, None]
            new = np.where(start, row, row + self.hidden * place) % PLACES
            if step == self.size - 1:
                before = lse2(value)
            value += np.where(start, uni[new], pairs[place, new])
            place = new
        return lse2(value) - before

    def rows_climbed(self, rows: np.ndarray, letters: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        rows = rows.copy()
        moved = True
        while moved:
            moved = False
            for symbol in rng.permutation(self.count):
                if not len(self.where[symbol]):
                    continue

                values = self.values_of_rows(rows, letters, symbol)
                best = int(np.argmax(values))
                if values[best] > values[rows[symbol]] + 1e-9:
                    rows[symbol] = best
                    moved = True
        return rows

    def rows_sampled(self, rows: np.ndarray, letters: np.ndarray, rng: np.random.Generator, heat: float) -> np.ndarray:
        rows = rows.copy()
        for symbol in rng.permutation(self.count):
            if not len(self.where[symbol]):
                continue

            values = heat * self.values_of_rows(rows, letters, symbol)
            weights = np.exp2(values - values.max())
            rows[symbol] = int(rng.choice(PLACES, p=weights / weights.sum()))
        return rows

    def values_of_rows(self, rows: np.ndarray, letters: np.ndarray, symbol: int) -> np.ndarray:
        """[row] the part of the score that changes with the row of one symbol, were it on that row."""
        touched = np.unique((self.where[symbol][:, None] + np.arange(self.size)[None, :]).ravel())
        touched = touched[touched < len(self.text.symbols)]
        at = self.at[touched]
        mine = self.symbols[at] == symbol
        trial = np.where(mine[None], np.arange(PLACES)[:, None, None], self.rows_at(rows, at)[None])
        values = self.terms(trial, np.broadcast_to(self.starts[at], trial.shape), letters).sum(1)
        without = np.bincount(rows, weights=self.of_symbol, minlength=PLACES)
        without[rows[symbol]] -= self.of_symbol[symbol]
        held = without + self.of_symbol[symbol] * np.eye(PLACES)
        return values - (held * np.log2(np.where(held > 0, held, 1.0))).sum(1)

    def letters_climbed(self, rows: np.ndarray, letters: np.ndarray) -> np.ndarray:
        window_rows, starts = self.rows_at(rows, self.at), self.starts[self.at]
        letters = letters.copy()
        held = float(self.terms(window_rows, starts, letters).sum())
        moved = True
        while moved:
            moved = False
            for one in range(PLACES):
                for two in range(one + 1, PLACES):
                    letters[[one, two]] = letters[[two, one]]
                    now = float(self.terms(window_rows, starts, letters).sum())
                    if now > held + 1e-9:
                        held, moved = now, True
                    else:
                        letters[[one, two]] = letters[[two, one]]
        return letters


if __name__ == "__main__":
    main()
