"""
A text written with a turning wheel untwisted into places of the row, with no order of the alphabet assumed, and
judged by the battery of tests (box.battery).

RemoteFox, 20 Nov 2026: "od toho mame nejaky ty gradient descent baterie testu a dalsi veci co umi vystupy
odprehazet"; "jak doprdele poznate ze jste neco nasly nebo ne?"; "se ma pouzivat pokazdy kdyz zkousime neco
bruteforcovat". The readers of this folder fitted a table with the alphabet lying on the row in its order and gave a
likelihood, no text. Here the two unknowns are taken apart: under a rule whose turns are seen in what is written
(state_sweep.turns_of), a symbol of the text stands on one row of the table and

    place of the row = row of the symbol - turn of the wheel there.

Which row a symbol stands on is searched; which letter a place of the row is, is searched beside it only to score
the search, and the battery finds it again by itself (its solver does not mind the order).

Search    by turns until nothing moves: every symbol to the row that scores best, the others kept (all 17 rows of
          a symbol at once); then the letters of two places swapped while it helps. From random starts, the best
          kept (a score that comes twice is no sign of the best one: two starts may end in the same wrong place).
Score     the battery's own measure in its cheap form: log2 P(the letters of the untwisted places) under the
          bigram of Latin over the 17 classes, plus the channel of homophones, log2 of a symbol's share among the
          symbols of its row (without it everything runs into a few rows).
Needs     a text of about 4 000 symbols: Latin planted in 3 840 and 7 680 symbols comes back whole, in 1 800 it
          does not (the search ends below the truth). RemoteFox's four pages alone are too few.
Battery   judged_by_battery: the untwisted places as a box.battery.decrypt.Reading (a section a line, a word its
          places) through decrypt.measure with the null `words`: A, C after the solver, d1, d2, E, each against
          the words of a line in another order, and the Latin letters the solver reads.

Run from data/ (the control: Latin on a row in a secret order, written by a rule, read back):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist.py control --scheme core --rule one.sum.line.5 --battery
"""

from __future__ import annotations

import sys
import time
import argparse
from dataclasses import dataclass

import numpy as np

from box.battery import decrypt
from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import disc_reader
from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc

PLACES = sweep.PLACES
STARTS = 20
NULL_DRAWS = 3
LATIN_SHOWN = 300
UNI, BI = one_disc.language_chain("latin")
LOG_UNI, LOG_BI = np.log2(UNI), np.log2(BI)
Sections = list[list[tuple[int, ...]]]


def main() -> None:
    args = parse_args()
    words = sweep.written(args.scheme)
    lines, kinds = sweep.numbered(words)
    turns = sweep.turns_of(words, args.rule)
    rng = streams.np_rng(SEED, "untwist", "control", args.scheme, args.rule)
    text = Text.of(lines, turns)
    plant, letters, row_of = planted(text, kinds, rng)
    started = time.time()
    found = searched(plant, len(kinds), rng, args.starts)
    truth = scored(plant, row_of, np.argsort(secret_order(letters, plant, row_of)))
    back = float((found.letters[found.places(plant)] == letters).mean())
    print(f"{args.scheme} {args.rule}: {len(plant.symbols)} symbols of {len(kinds)}, Latin on the row in a secret order")
    print(
        f"  score a symbol of the truth {truth / len(letters):.4f}, found {found.score / len(letters):.4f}; letters given back {back:.3f}; {time.time() - started:.0f} s, {found.starts} starts"
    )
    if args.battery:
        started = time.time()
        judged = judged_by_battery(sections_of(plant, found.rows, lines), seed=1)
        print(f"  the battery: {judged['battery']}; {time.time() - started:.0f} s")
        print(f"  it reads: {judged['latin']}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    control = commands.add_parser("control", help="Latin on a row in a secret order written by a rule of state_sweep, untwisted and read back")
    control.add_argument("--scheme", default="core")
    control.add_argument("--rule", default="one.sum.line.5")
    control.add_argument("--starts", type=int, default=STARTS)
    control.add_argument("--battery", action="store_true", help="the untwisted places through the battery of tests too")
    return parser.parse_args()


def planted(text: Text, kinds: np.ndarray, rng: np.random.Generator) -> tuple[Text, np.ndarray, np.ndarray]:
    """
    Held-out Latin, its letters on the row in a secret random order, written with the turns of the text: at every
    place a symbol of the kind the text has there, a row by one of the symbols of that kind. The planted text, its
    letters, and the row of every symbol.
    """
    letters = np.array([x for word in decrypt.latin_words(len(text.symbols) + 400) for x in word][: len(text.symbols)])
    order = rng.permutation(PLACES)
    row_of = np.zeros(len(kinds), dtype=np.int64)
    homophones = {}
    for kind in np.unique(kinds):
        homophones[int(kind)] = disc_reader.symbols_of_moves(np.flatnonzero(kinds == kind), rng)
        for row, own in enumerate(homophones[int(kind)]):
            row_of[own] = row
    rows = (order[letters] + text.turns) % PLACES
    symbols = np.array([int(rng.choice(homophones[int(kind)][row])) for kind, row in zip(kinds[text.symbols], rows)])
    return Text(symbols, text.turns, text.starts), letters, row_of


def secret_order(letters: np.ndarray, text: Text, row_of: np.ndarray) -> np.ndarray:
    """[letter] its place on the row, read off a planted text."""
    order = np.zeros(PLACES, dtype=np.int64)
    order[letters] = (row_of[text.symbols] - text.turns) % PLACES
    return order


def searched(text: Text, count: int, rng: np.random.Generator, starts: int = STARTS) -> Found:
    """The rows of the symbols and the letters of the places that score best (module, Search)."""
    best: Found | None = None
    for start in range(starts):
        rows = rng.integers(PLACES, size=count)
        letters = rng.permutation(PLACES)
        value = scored(text, rows, letters)
        while True:
            rows = rows_climbed(text, rows, letters, rng)
            letters = letters_climbed(text, rows, letters)
            now = scored(text, rows, letters)
            if now <= value + 1e-9:
                break
            value = now
        if best is None or value > best.score:
            best = Found(rows.copy(), letters.copy(), value, start + 1)
    return best


def scored(text: Text, rows: np.ndarray, letters: np.ndarray) -> float:
    """log2 P(the Latin letters of the untwisted places) + log2 P(a symbol | its row) (module, Score)."""
    read = letters[(rows[text.symbols] - text.turns) % PLACES]
    language = LOG_UNI[read[text.starts]].sum() + LOG_BI[read[:-1], read[1:]][~text.starts[1:]].sum()
    of_symbol = np.bincount(text.symbols, minlength=len(rows)).astype(float)
    return float(language + channel(of_symbol, np.bincount(rows, weights=of_symbol, minlength=PLACES)))


def channel(of_symbol: np.ndarray, of_row: np.ndarray) -> float:
    used, held = of_symbol[of_symbol > 0], of_row[of_row > 0]
    return float((used * np.log2(used)).sum() - (held * np.log2(held)).sum())


def rows_climbed(text: Text, rows: np.ndarray, letters: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Every symbol in turn to the row that scores best, until nothing moves; only the places the symbol stands at and their neighbours are counted."""
    rows = rows.copy()
    of_symbol = np.bincount(text.symbols, minlength=len(rows)).astype(float)
    where = [np.flatnonzero(text.symbols == symbol) for symbol in range(len(rows))]
    read = letters[(rows[text.symbols] - text.turns) % PLACES]
    of_row = np.bincount(rows, weights=of_symbol, minlength=PLACES)
    moved = True
    while moved:
        moved = False
        for symbol in rng.permutation(len(rows)):
            there = where[symbol]
            if not len(there):
                continue

            values = language_of_rows(text, read, letters, there)
            without = of_row.copy()
            without[rows[symbol]] -= of_symbol[symbol]
            held = without + of_symbol[symbol] * np.eye(PLACES)
            values = values - (held * np.log2(np.where(held > 0, held, 1.0))).sum(1)
            best = int(np.argmax(values))
            if values[best] > values[rows[symbol]] + 1e-9:
                rows[symbol] = best
                of_row = held[best]
                read[there] = letters[(best - text.turns[there]) % PLACES]
                moved = True
    return rows


def language_of_rows(text: Text, read: np.ndarray, letters: np.ndarray, there: np.ndarray) -> np.ndarray:
    """
    [row] the part of the language score that the places `there` (those of one symbol) take part in, were the symbol
    on that row: the start of a line, the pair with the letter before, the pair with the letter after (once, when
    the letter after is the same symbol).
    """
    last = len(read) - 1
    new = letters[(np.arange(PLACES)[:, None] - text.turns[there][None, :]) % PLACES]
    at = np.full(len(read), -1)
    at[there] = np.arange(len(there))
    starts = text.starts[there]
    before = np.maximum(there - 1, 0)
    same_before = at[before] >= 0
    letter_before = np.where(same_before[None, :], new[:, np.maximum(at[before], 0)], read[before][None, :])
    out = np.where(starts[None, :], LOG_UNI[new], LOG_BI[letter_before, new]).sum(1)
    after = np.minimum(there + 1, last)
    counted = (there < last) & ~text.starts[after] & (at[after] < 0)
    return out + (LOG_BI[new, read[after][None, :]] * counted[None, :]).sum(1)


def letters_climbed(text: Text, rows: np.ndarray, letters: np.ndarray) -> np.ndarray:
    """The letters of two places swapped while it helps: scored on the counts of the places and of their pairs."""
    places = (rows[text.symbols] - text.turns) % PLACES
    first = np.bincount(places[text.starts], minlength=PLACES).astype(float)
    pairs = np.bincount((places[:-1] * PLACES + places[1:])[~text.starts[1:]], minlength=PLACES * PLACES).reshape(PLACES, PLACES).astype(float)

    def value(of: np.ndarray) -> float:
        return float((first * LOG_UNI[of]).sum() + (pairs * LOG_BI[np.ix_(of, of)]).sum())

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
                    held = now
                    moved = True
                else:
                    letters[[one, two]] = letters[[two, one]]
    return letters


def sections_of(text: Text, rows: np.ndarray, lines: one_disc.Lines) -> Sections:
    """The untwisted places as the battery takes them: a section a line of the text, a word the places of its symbols."""
    places = iter(((rows[text.symbols] - text.turns) % PLACES).tolist())
    return [[tuple(next(places) for _ in word) for word in line] for line in lines]


def judged_by_battery(sections: Sections, seed: int = 0, null_draws: int = NULL_DRAWS) -> dict:
    """
    Places of the row through the battery of tests against the words of a line in another order (module, Battery):
    per test its value and its z against the nulls, and the Latin letters the solver reads.
    """
    measured = decrypt.measure(decrypt.Reading(sections), null_draws=null_draws, seed=seed, shifts=False, null="words")
    tests = {}
    for name in ("A_latin", "C_latin", "d1", "d2", "E_covered", "E_bits"):
        one = measured.measured[name]
        tests[name] = [round(float(one.value), 4), round(float(decrypt.z_against(one.value, np.array(one.nulls))), 2)]
    latin = " ".join(form for section in measured.split.words for form in section)
    return {"battery": tests, "latin": latin[:LATIN_SHOWN], "key": measured.solution.table()}


@dataclass(frozen=True)
class Text:
    """A text as the search takes it: its symbols in a row, the turn of the wheel at each, and where a line starts."""

    symbols: np.ndarray
    turns: np.ndarray
    starts: np.ndarray

    @classmethod
    def of(cls, lines: one_disc.Lines, turns: np.ndarray) -> Text:
        symbols, there = one_disc.padded(lines)
        starts = np.zeros(int(there.sum()), dtype=bool)
        starts[np.concatenate([[0], np.cumsum(there.sum(1))[:-1]])] = True
        return cls(symbols[there], turns[there], starts)


@dataclass(frozen=True)
class Found:
    """What a search found: the row of every symbol, the letter of every place, its score, the starts it took."""

    rows: np.ndarray
    letters: np.ndarray
    score: float
    starts: int

    def places(self, text: Text) -> np.ndarray:
        return (self.rows[text.symbols] - text.turns) % PLACES


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
