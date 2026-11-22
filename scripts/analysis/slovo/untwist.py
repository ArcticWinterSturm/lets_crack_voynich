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
Score     the battery's own measure in its cheap form: log2 P(the letters of the untwisted places) under a
          language of box.battery.models over the 17 classes (Language: its pairs of letters, or its triples;
          Latin and pairs when none is given), plus the channel of homophones, log2 of a symbol's share among the
          symbols of its row (without it everything runs into a few rows).
Needs     a text of about 4 000 symbols: Latin planted in 3 840 and 7 680 symbols comes back whole, in 1 800 it
          does not (the search ends below the truth). RemoteFox's four pages alone are too few.
Battery   judged_by_battery: the untwisted places as a box.battery.decrypt.Reading (a section a line, a word its
          places) through decrypt.measure with the null `words`: A, C after the solver, d1, d2, E, each against
          the words of a line in another order, and the Latin letters the solver reads. The solver and the
          dictionary of the battery are Latin; a text of another language is judged by its score against its
          nulls and its planted text.

Run from data/ (the control: a language on a row in a secret order, written by a rule, read back):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist.py control --scheme core --rule one.sum.line.5 --battery
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist.py control --scheme front,ending --rule none --triples --language italian
"""

from __future__ import annotations

import sys
import json
import time
import argparse
import functools
from dataclasses import dataclass

import numpy as np

from box import sources
from box.battery import models
from box.battery import decrypt
from box.control import streams
from box.plaintext import latin17
from analysis.kolo.line_ways import SEED
from analysis.slovo import disc_reader
from analysis.slovo import state_more as more
from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc

PLACES = sweep.PLACES
STARTS = 20
NULL_DRAWS = 3
LATIN_SHOWN = 300
PLANT_SKIPPED = 300
Sections = list[list[tuple[int, ...]]]


def main() -> None:
    args = parse_args()
    words = sweep.written(args.scheme)
    lines, kinds = sweep.numbered(words)
    turns = more.turns_of(words, args.rule)
    rng = streams.np_rng(SEED, "untwist", "control", args.scheme, args.rule, args.language, args.triples)
    language = language_of(args.language, triples=args.triples)
    text = Text.of(lines, turns)
    plant, letters, row_of = planted(text, kinds, rng, letters_of(args.language, len(text.symbols)))
    started = time.time()
    found = searched(plant, len(kinds), rng, args.starts, language)
    truth = scored(plant, row_of, np.argsort(secret_order(letters, plant, row_of)), language)
    back = float((found.letters[found.places(plant)] == letters).mean())
    print(
        f"{args.scheme} {args.rule}: {len(plant.symbols)} symbols of {len(kinds)}, {args.language} on the row in a secret order, scored by {'triples' if args.triples else 'pairs'}"
    )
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
    control = commands.add_parser("control", help="a language on a row in a secret order written by a rule of state_sweep, untwisted and read back")
    control.add_argument("--scheme", default="core")
    control.add_argument("--rule", default="one.sum.line.5")
    control.add_argument("--language", default="latin")
    control.add_argument("--triples", action="store_true", help="score by the triples of letters of the language, not by its pairs")
    control.add_argument("--starts", type=int, default=STARTS)
    control.add_argument("--battery", action="store_true", help="the untwisted places through the battery of tests too")
    return parser.parse_args()


@functools.cache
def language_of(name: str = "latin", triples: bool = False) -> Language:
    """
    A language of the battery over the 17 classes: log2 of its letters, of a letter after a letter, and with
    `triples` of a letter after two.

    Raises:
        ValueError: The battery has no such language.
    """
    data = json.loads(models.bundled(models.LANGUAGES_FILE).read_text())
    if name not in data["names"]:
        raise ValueError(f"the battery has no language {name!r}")

    at = data["names"].index(name)
    uni = np.array(data["log_uni"][at])
    pairs = np.array(data["log_bi"][at]).reshape(PLACES, PLACES)
    return Language(name, uni, pairs, np.array(data["log_tri"][at]).reshape(PLACES, PLACES, PLACES) if triples else None)


def letters_of(language: str, count: int) -> np.ndarray:
    """
    `count` letters of a text of a language in the 17 classes, to plant: the text the models of the battery leave
    out where there is one (Latin, Early New High German), else the texts of the language as they come (the models
    have seen them: the control then says the search works, not how the language is known).

    Raises:
        ValueError: The texts of the language have fewer letters.
    """
    out: list[int] = []
    skipped = 0
    for line in sources.corpora.words(language, tokenizer="model", only=models.HELD_OUT.get(language)):
        for word in line:
            folded = latin17.fold(word)
            if not folded:
                continue
            if skipped < PLANT_SKIPPED:
                skipped += 1
                continue

            out += folded
            if len(out) >= count:
                return np.array(out[:count])
    raise ValueError(f"the texts of {language!r} have fewer than {count} letters")


def planted(text: Text, kinds: np.ndarray, rng: np.random.Generator, letters: np.ndarray | None = None) -> tuple[Text, np.ndarray, np.ndarray]:
    """
    Held-out Latin (or `letters`), its letters on the row in a secret random order, written with the turns of the
    text: at every place a symbol of the kind the text has there, a row by one of the symbols of that kind. The
    planted text, its letters, and the row of every symbol.
    """
    if letters is None:
        letters = letters_of("latin", len(text.symbols))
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


def searched(text: Text, count: int, rng: np.random.Generator, starts: int = STARTS, language: Language | None = None) -> Found:
    """
    The rows of the symbols and the letters of the places that score best (module, Search). A language with
    triples: every other start climbs by its pairs first (their slope is smoother) and then by its triples (they
    know the truth where the pairs do not); the others climb by the triples from the start.
    """
    language = language or language_of()
    by_pairs = Language(language.name, language.uni, language.pairs, None)
    best: Found | None = None
    for start in range(starts):
        rows = rng.integers(PLACES, size=count)
        letters = rng.permutation(PLACES)
        if language.triples is not None and start % 2 == 0:
            rows, letters = climbed(text, rows, letters, rng, by_pairs)
        rows, letters = climbed(text, rows, letters, rng, language)
        value = scored(text, rows, letters, language)
        if best is None or value > best.score:
            best = Found(rows.copy(), letters.copy(), value, start + 1)
    return Found(best.rows, best.letters, best.score, starts)


def climbed(text: Text, rows: np.ndarray, letters: np.ndarray, rng: np.random.Generator, language: Language) -> tuple[np.ndarray, np.ndarray]:
    """The rows of the symbols and the letters of the places climbed in turn until the score stands."""
    value = scored(text, rows, letters, language)
    while True:
        rows = rows_climbed(text, rows, letters, rng, language)
        letters = letters_climbed(text, rows, letters, language)
        now = scored(text, rows, letters, language)
        if now <= value + 1e-9:
            return rows, letters
        value = now


def scored(text: Text, rows: np.ndarray, letters: np.ndarray, language: Language | None = None) -> float:
    """log2 P(the letters of the untwisted places) under the language + log2 P(a symbol | its row) (module, Score)."""
    language = language or language_of()
    read = letters[(rows[text.symbols] - text.turns) % PLACES]
    everywhere = np.arange(len(read))
    of_symbol = np.bincount(text.symbols, minlength=len(rows)).astype(float)
    spoken = language.terms(
        read[np.maximum(everywhere - 2, 0)][None, :], read[np.maximum(everywhere - 1, 0)][None, :], read[None, :], text.starts, text.seconds
    )
    return float(spoken.sum() + channel(of_symbol, np.bincount(rows, weights=of_symbol, minlength=PLACES)))


def channel(of_symbol: np.ndarray, of_row: np.ndarray) -> float:
    used, held = of_symbol[of_symbol > 0], of_row[of_row > 0]
    return float((used * np.log2(used)).sum() - (held * np.log2(held)).sum())


def rows_climbed(text: Text, rows: np.ndarray, letters: np.ndarray, rng: np.random.Generator, language: Language | None = None) -> np.ndarray:
    """Every symbol in turn to the row that scores best, until nothing moves; only the places the symbol stands at and those after them are counted."""
    language = language or language_of()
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

            values = language_of_rows(text, read, letters, there, language)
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


def language_of_rows(text: Text, read: np.ndarray, letters: np.ndarray, there: np.ndarray, language: Language | None = None) -> np.ndarray:
    """
    [row] the part of the language score that the places `there` (those of one symbol) take part in, were the symbol
    on that row: the terms of those places and of the `language.reach` places after each of them.
    """
    language = language or language_of()
    new = letters[(np.arange(PLACES)[:, None] - text.turns[there][None, :]) % PLACES]
    at = np.full(len(read), -1)
    at[there] = np.arange(len(there))
    touched = np.unique(np.concatenate([there + ahead for ahead in range(language.reach + 1)]))
    touched = touched[touched < len(read)]

    def letters_at(places: np.ndarray) -> np.ndarray:
        places = np.maximum(places, 0)
        return np.where((at[places] >= 0)[None, :], new[:, np.maximum(at[places], 0)], read[places][None, :])

    return language.terms(letters_at(touched - 2), letters_at(touched - 1), letters_at(touched), text.starts[touched], text.seconds[touched]).sum(1)


def letters_climbed(text: Text, rows: np.ndarray, letters: np.ndarray, language: Language | None = None) -> np.ndarray:
    """The letters of two places swapped while it helps: scored on the counts of the places, of their pairs and (with triples) of their triples."""
    language = language or language_of()
    places = (rows[text.symbols] - text.turns) % PLACES
    everywhere = np.arange(len(places))
    before, earlier = places[np.maximum(everywhere - 1, 0)], places[np.maximum(everywhere - 2, 0)]
    first = np.bincount(places[text.starts], minlength=PLACES).astype(float)
    in_pairs = text.seconds if language.triples is not None else ~text.starts
    pairs = np.bincount((before * PLACES + places)[in_pairs], minlength=PLACES**2).reshape(PLACES, PLACES).astype(float)
    in_triples = ~text.starts & ~text.seconds
    triples = np.bincount(((earlier * PLACES + before) * PLACES + places)[in_triples], minlength=PLACES**3).reshape(PLACES, PLACES, PLACES).astype(float)

    def value(of: np.ndarray) -> float:
        out = float((first * language.uni[of]).sum() + (pairs * language.pairs[np.ix_(of, of)]).sum())
        if language.triples is not None:
            out += float((triples * language.triples[np.ix_(of, of, of)]).sum())
        return out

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
    per test its value and its z against the nulls, the Latin letters the solver reads, and the language test A
    takes the places for (A_best; test A takes the alphabet to lie on the row in its order).
    """
    measured = decrypt.measure(decrypt.Reading(sections), null_draws=null_draws, seed=seed, shifts=False, null="words")
    tests = {}
    for name in ("A_latin", "C_latin", "d1", "d2", "E_covered", "E_bits"):
        one = measured.measured[name]
        tests[name] = [round(float(one.value), 4), round(float(decrypt.z_against(one.value, np.array(one.nulls))), 2)]
    latin = " ".join(form for section in measured.split.words for form in section)
    best = measured.measured["A_best"]
    spoken = [round(float(best.value), 4), round(float(decrypt.z_against(best.value, np.array(best.nulls))), 2)]
    return {"battery": tests, "latin": latin[:LATIN_SHOWN], "key": measured.solution.table(), "language": measured.best_language, "A_best": spoken}


@dataclass(frozen=True, eq=False)
class Language:
    """A language over the 17 classes: log2 of a letter, of a letter after a letter, of a letter after two (none: scored by pairs)."""

    name: str
    uni: np.ndarray
    pairs: np.ndarray
    triples: np.ndarray | None

    @property
    def reach(self) -> int:
        """How many places after a place its letter is part of the score of."""
        return 2 if self.triples is not None else 1

    def terms(self, earlier: np.ndarray, before: np.ndarray, here: np.ndarray, starts: np.ndarray, seconds: np.ndarray) -> np.ndarray:
        """
        [candidate][place] the log2 of the letter `here` after the letters `before` and `earlier`: the first of a
        line by itself, the second after the first, the others after one letter (pairs) or two (triples).
        """
        out = self.pairs[before, here] if self.triples is None else np.where(seconds[None, :], self.pairs[before, here], self.triples[earlier, before, here])
        return np.where(starts[None, :], self.uni[here], out)


@dataclass(frozen=True, eq=False)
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

    @functools.cached_property
    def seconds(self) -> np.ndarray:
        """Where the second symbol of a line stands."""
        out = np.zeros(len(self.starts), dtype=bool)
        out[1:] = self.starts[:-1] & ~self.starts[1:]
        return out


@dataclass(frozen=True, eq=False)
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
