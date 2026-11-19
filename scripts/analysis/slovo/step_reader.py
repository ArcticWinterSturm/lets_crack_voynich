"""
Is the wheel turned by a fixed step after every word? A reader for it, tried on the text.

RemoteFox, 10 Nov 2026: "moje představa je něco ve stylu po každém slově otočím tenhle disk o písmeno a tenhle o
dva, nebo tak něco (jasný pattern, co se bude opakovat na celou řádku), ne po každém slově otočím všechny disky
náhodně". Every reader so far kept no state, or a state set by the letter before, or a turn shared by the lines of
a label; none turned the wheel by the same step after every word whatever the letter was. Such a text writes the
same word for another letter at the next place, and its neighbours do not follow one another.

Reader    the hidden chain of letters and the table [place or move][symbol] of move_reader.py (`letters`, `one
          disc`). The n-th word of a stretch is read with the table turned by n times the step: a symbol of
          place (or move) x is one the table has at x + n * step. A scheme of two symbols a word has a step for
          each kind. The count of words starts anew at every line (`line`) or at every page (`page`).
Measured  for every step (17, or 17 * 17 for two kinds) the log2 likelihood of the text a symbol under its own
          fitted table; the best step against step 0, which is the reader with no state.
Nulls     the words of every line in another order, and a text drawn from the chain of the text's own symbols:
          each with its own best step, so the choice among the steps is in the null too.
Control   held-out Latin written with a secret step (not 0) in the lines of the text. The secret step must be the
          best one and give the letters back. A text whose control does not come back in the same run is not
          judged.
Assumed   by the agent, not said by RemoteFox: the step is counted in places of the row of 17 and is the same for
          the whole text; the alphabet lies on the row in the order of box.plaintext.latin17; Latin.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/step_reader.py run --scheme core --anew line > results/<dir>/step_reader_core_line_run.txt
"""

from __future__ import annotations

import sys
import time
import argparse
import itertools

import numpy as np

from box import sources
from box.battery import decrypt
from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import disc_reader
from analysis.slovo import setting_reader
from analysis.slovo import move_reader as one_disc

PLACES = one_disc.PLACES
DIFFERENCE = one_disc.DIFFERENCE
FOLDED = one_disc.FOLDED
SCHEMES = ("core", "front", "core,ending", "front,ending")
READERS = ("letters", "one disc")
ANEW = ("line", "page")
ROUNDS = 100
RESTARTS = 4
SHOWN = 6
Lines = one_disc.Lines
Steps = tuple[int, ...]


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    print(sources.banner(*[sources.page(name) for name in pages]))
    rows, names = setting_reader.labelled(pages, args.scheme, "page")
    lines, count, number = one_disc.numbered(rows)
    kinds = disc_reader.kinds_of(number, count)
    stretches = setting_reader.as_numbers(names)[0] if args.anew == "page" else np.arange(len(lines))
    print(f"the scheme `{args.scheme}`: {one_disc.symbols_in(lines)} symbols of {count} in {len(lines)} lines; the count of words anew at every {args.anew}")
    uni, transition = one_disc.language_chain(args.language)
    rng = streams.np_rng(SEED, "step_reader", args.scheme, args.pages, args.anew)
    dice = streams.rng(SEED, "step_reader", "nulls", args.scheme, args.pages, args.anew)
    for reader in args.readers.split(","):
        plant_rng = streams.np_rng(SEED, "step_reader", "plant", reader, args.scheme, args.anew)
        secret = tuple(int(step) for step in plant_rng.integers(1, PLACES, size=int(kinds.max()) + 1))
        plant, letters = planted(lines, kinds, stretches, secret, plant_rng, reader)
        print(describe(f"the planted Latin ({reader}, the secret step {secret})", plant, kinds, stretches, uni, transition, reader, args, rng, letters), flush=True)
        print(describe("the manuscript", lines, kinds, stretches, uni, transition, reader, args, rng), flush=True)
        shuffled = [dice.sample(line, len(line)) for line in lines]
        print(describe("the manuscript, the words of a line in another order", shuffled, kinds, stretches, uni, transition, reader, args, rng), flush=True)
        drawn = one_disc.drawn_from_chain(lines, dice)
        print(describe("a text drawn from the manuscript's chain of symbols", drawn, kinds, stretches, uni, transition, reader, args, rng), flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="the planted Latin, the text and its nulls under every step of the wheel a word")
    run.add_argument("--scheme", choices=SCHEMES, default="core")
    run.add_argument("--anew", choices=ANEW, default="line")
    run.add_argument("--readers", default=",".join(READERS))
    run.add_argument("--pages", default=one_disc.PAGES)
    run.add_argument("--language", default="latin")
    run.add_argument("--restarts", type=int, default=RESTARTS)
    return parser.parse_args()


def describe(
    label: str,
    lines: Lines,
    kinds: np.ndarray,
    stretches: np.ndarray,
    uni: np.ndarray,
    transition: np.ndarray,
    reader: str,
    args: argparse.Namespace,
    rng: np.random.Generator,
    letters: list[int] | None = None,
) -> str:
    """A text under every step: the best steps, what the best has above step 0, and with the true letters the share given back."""
    started = time.time()
    symbols, there = one_disc.padded(lines)
    words = word_numbers(lines, stretches)
    found = {}
    for steps in itertools.product(range(PLACES), repeat=int(kinds.max()) + 1):
        found[steps] = fitted(symbols, there, offsets_of(symbols, words, kinds, steps), kinds, uni, transition, reader, rng, args.restarts)
    still = (0,) * (int(kinds.max()) + 1)
    ranked = sorted(found, key=lambda steps: -found[steps][0])
    values = np.array([found[steps][0] for steps in ranked])
    out = [f"  {label}: {one_disc.symbols_in(lines)} symbols in {len(lines)} lines, read as {reader}"]
    out.append(
        f"    the best step {ranked[0]} {values[0]:.3f} bits a symbol, no step {found[still][0]:.3f}: the step gives {values[0] - found[still][0]:+.3f}; "
        f"the next {values[1]:.3f}, the median of the steps {np.median(values):.3f}"
    )
    out.append("    the steps: " + ", ".join(f"{steps} {found[steps][0]:.3f}" for steps in ranked[:SHOWN]))
    if letters is not None:
        best = ranked[0]
        back = given_back(lines, offsets_of(symbols, words, kinds, best), found[best][1], uni, transition, reader, letters)
        out.append(f"    letters given back under the best step {back:.3f}")
    out.append(f"    ({time.time() - started:.0f} s)")
    return "\n".join(out)


def word_numbers(lines: Lines, stretches: np.ndarray) -> np.ndarray:
    """[line][place in the line] the number of the word a symbol stands in, counted from the start of its stretch."""
    longest = max(sum(len(word) for word in line) for line in lines)
    out = np.zeros((len(lines), longest), dtype=np.int64)
    before: dict[int, int] = {}
    for at, (line, stretch) in enumerate(zip(lines, stretches)):
        number = before.get(int(stretch), 0)
        place = 0
        for word in line:
            out[at, place : place + len(word)] = number
            place += len(word)
            number += 1
        before[int(stretch)] = number
    return out


def offsets_of(symbols: np.ndarray, words: np.ndarray, kinds: np.ndarray, steps: Steps) -> np.ndarray:
    """[line][place in the line] by how many places the table is turned for the symbol there."""
    return (words * np.array(steps)[kinds[symbols]]) % PLACES


def planted(lines: Lines, kinds: np.ndarray, stretches: np.ndarray, steps: Steps, rng: np.random.Generator, reader: str) -> tuple[Lines, list[int]]:
    """Held-out Latin written as the reader reads with the wheel turned by the steps after every word (module, Control). The lines and the letters."""
    letters = [x for word in decrypt.latin_words(one_disc.symbols_in(lines) + 400) for x in word]
    homophones = {int(kind): disc_reader.symbols_of_moves(np.flatnonzero(kinds == kind), rng) for kind in np.unique(kinds)}
    symbols, _ = one_disc.padded(lines)
    turned = offsets_of(symbols, word_numbers(lines, stretches), kinds, steps)
    out, at = [], 0
    for number, line in enumerate(lines):
        row, before, place = [], 0, 0
        for word in line:
            written = []
            for symbol in word:
                value = letters[at] if reader == "letters" else (letters[at] - before) % PLACES
                written.append(int(rng.choice(homophones[int(kinds[symbol])][(value + turned[number, place]) % PLACES])))
                before = letters[at]
                at += 1
                place += 1
            row.append(tuple(written))
        out.append(row)
    return out, letters[:at]


def fitted(
    symbols: np.ndarray,
    there: np.ndarray,
    offsets: np.ndarray,
    kinds: np.ndarray,
    uni: np.ndarray,
    transition: np.ndarray,
    reader: str,
    rng: np.random.Generator,
    restarts: int = RESTARTS,
) -> tuple[float, np.ndarray]:
    """
    EM from random starts under given turns of the table: the best log2 likelihood a symbol and its table.

    Raises:
        ValueError: An unknown reader.
    """
    if reader not in READERS:
        raise ValueError(f"a reader is one of {', '.join(READERS)}, not {reader!r}")

    total = int(there.sum())
    count = len(kinds)
    best_value, best_table = -np.inf, None
    for _ in range(restarts):
        table = disc_reader.by_kind(rng.dirichlet(np.ones(count), PLACES), kinds)
        value = -np.inf
        for _ in range(ROUNDS):
            likelihood, posterior = read(symbols, there, offsets, table, uni, transition, reader)
            counts = np.full((PLACES, count), 1e-3)
            rows = (np.arange(PLACES)[None, :] + offsets[there][:, None]) % PLACES
            np.add.at(counts, (rows, symbols[there][:, None]), posterior[there])
            table = disc_reader.by_kind(counts, kinds)
            settled = likelihood - value < 1e-4 * total
            value = likelihood
            if settled:
                break
        if value > best_value:
            best_value, best_table = value, table
    return best_value / total, best_table


def read(
    symbols: np.ndarray, there: np.ndarray, offsets: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str
) -> tuple[float, np.ndarray]:
    """
    Forward and backward over all the lines at once, the table turned for every symbol by its offset: the log2
    likelihood, and for every symbol the shares [line][place in the line][place or move] of what it stands for.
    """
    lines, longest = symbols.shape
    moves = reader == "one disc"
    places = np.arange(PLACES)
    written = table[(places[None, None, :] + offsets[:, :, None]) % PLACES, symbols[:, :, None]]
    if moves:
        step = transition[None, None] * table[(DIFFERENCE[None, None] + offsets[:, :, None, None]) % PLACES, symbols[:, :, None, None]]
    else:
        step = transition[None, None] * written[:, :, None, :]
    forward = np.empty((longest, lines, PLACES))
    scale = np.ones((longest, lines))
    first = uni[None, :] * written[:, 0]
    scale[0] = first.sum(1)
    forward[0] = first / scale[0][:, None]
    for at in range(1, longest):
        now = np.einsum("la,lab->lb", forward[at - 1], step[:, at])
        held = there[:, at]
        scale[at, held] = now[held].sum(1)
        forward[at] = np.where(held[:, None], now / np.where(held, now.sum(1), 1.0)[:, None], forward[at - 1])

    backward = np.ones((longest, lines, PLACES))
    for at in range(longest - 1, 0, -1):
        now = np.einsum("lab,lb->la", step[:, at], backward[at])
        held = there[:, at]
        backward[at - 1] = np.where(held[:, None], now / np.where(held, now.sum(1), 1.0)[:, None], backward[at])

    posterior = np.zeros((lines, longest, PLACES))
    start = forward[0] * backward[0]
    posterior[:, 0] = start / start.sum(1, keepdims=True)
    for at in range(1, longest):
        if moves:
            joint = forward[at - 1][:, :, None] * step[:, at] * backward[at][:, None, :]
            joint /= joint.sum((1, 2), keepdims=True)
            posterior[:, at] = joint.reshape(lines, -1) @ FOLDED
        else:
            here = forward[at] * backward[at]
            posterior[:, at] = here / here.sum(1, keepdims=True)
    return float(np.log2(scale).sum()), posterior


def given_back(lines: Lines, offsets: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str, letters: list[int]) -> float:
    """The share of the true letters the best paths of the lines give back, the table turned for every symbol by its offset."""
    at = right = 0
    tiny = 1e-300
    for number, line in enumerate(lines):
        row = one_disc.symbols_of_line(line)
        turned = offsets[number, : len(row)]
        if reader == "letters":
            steps = [transition * table[(np.arange(PLACES) + turn) % PLACES, symbol][None, :] for symbol, turn in zip(row, turned)]
        else:
            steps = [transition * table[(DIFFERENCE + turn) % PLACES, symbol] for symbol, turn in zip(row, turned)]
        score = np.log2(uni * table[(np.arange(PLACES) + turned[0]) % PLACES, row[0]] + tiny)
        back = []
        for matrix in steps[1:]:
            through = score[:, None] + np.log2(matrix + tiny)
            back.append(through.argmax(0))
            score = through.max(0)
        path = [int(score.argmax())]
        for pointer in reversed(back):
            path.insert(0, int(pointer[path[0]]))
        right += sum(one == other for one, other in zip(path, letters[at : at + len(path)]))
        at += len(path)
    return right / at


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
