"""
Two discs, each set by every second letter: a reader for it, tried on the text.

RemoteFox, 18 Nov 2026, of the wheel: "tam nějak leze cleartext pořád, takže nějaká rotace se musí dělat co
písmeno"; 10 Nov: "nastavíš něco ... na písmeno co chceš zašifrovat"; the drawing at the foot of f66r has two discs
on a standing piece. When the letters set two discs in turn and a disc stays where its own letter before left it,
what is copied after a letter depends on that letter and on the letter two back, not on the letter before. The
reader of moves of move_reader.py reads one disc (a symbol is the difference of a letter and the one before it);
this one reads two: a symbol is the difference of a letter and the letter two before it.

Reader    the hidden chain of letters of move_reader.py (the 17 classes of box.plaintext.latin17 on the row in
          their order, the bigram of a language). A symbol depends on the move from the letter two back to this
          one (a table [move][symbol], fitted by EM from random starts); the first two symbols of a line move
          from place 0 of the row. The symbols of a kind (`front`, `ending` ...) share the rows among themselves:
          which kind stands where is seen. Lines of fewer than three symbols are left out.
Measured  the log2 likelihood of the text a symbol, beside the reader of one disc and the reader of letters of
          move_reader.py on the same lines.
Null      the words of every line in another order, fitted anew by the same code.
Control   held-out Latin written so: a symbol of the text's kind at that place for the move from the letter two
          back, a move by one of its symbols (as many symbols of a kind as the text has, by the move's share).
          The reader of two discs must stand above its null and give the letters back; the reader of one disc
          must not. A text whose control does not come back in the same run is not judged.
Chain     texts drawn from the first-order chain of the text's own symbols (move_reader.drawn_from_chain): a
          gain such a text has too is not a cipher of two discs.
Assumed   by the agent, not said by RemoteFox: the discs take strict turns, a disc starts a line at place 0, and
          the alphabet lies on the row in the order of latin17 (another order is not searched: with two pairs of
          letters swapped the reader of one disc gives nothing back, the probe of 18 Nov 2026).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/disc_reader.py run --scheme core > results/<dir>/disc_reader_core_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/disc_reader.py run --scheme front,ending > results/<dir>/disc_reader_front_ending_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse

import numpy as np

from box import sources
from box.battery import decrypt
from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import move_reader as one_disc

PLACES = one_disc.PLACES
DIFFERENCE = one_disc.DIFFERENCE
FOLDED = one_disc.FOLDED
SCHEMES = ("core", "front", "core,ending", "front,ending")
SHORTEST = 3
ROUNDS = 120
RESTARTS = 6
NULLS = 3
CHAINS = 2
Lines = one_disc.Lines


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    print(sources.banner(*[sources.page(name) for name in pages]))
    lines, count, number = one_disc.numbered(one_disc.manuscript(pages, args.scheme))
    lines = long_enough(lines)
    kinds = kinds_of(number, count)
    print(f"the scheme `{args.scheme}`: {one_disc.symbols_in(lines)} symbols of {count} in {len(lines)} lines of at least {SHORTEST}")
    uni, transition = one_disc.language_chain(args.language)
    rng = streams.np_rng(SEED, "disc_reader", args.scheme, args.pages, args.language)
    dice = streams.rng(SEED, "disc_reader", "nulls", args.scheme, args.pages)
    plant_rng = streams.np_rng(SEED, "disc_reader", "plant", args.scheme, args.pages)

    plant, letters = planted(lines, kinds, plant_rng, discs=2)
    print(describe("the planted Latin (two discs)", plant, kinds, uni, transition, args, rng, dice, letters), flush=True)
    single, letters = planted(lines, kinds, plant_rng, discs=1)
    print(describe("the planted Latin (one disc)", single, kinds, uni, transition, args, rng, dice, letters), flush=True)
    print(describe("the manuscript", lines, kinds, uni, transition, args, rng, dice), flush=True)
    for draw in range(args.chains):
        drawn = long_enough(one_disc.drawn_from_chain(lines, dice))
        print(describe(f"a text drawn from the manuscript's chain of symbols ({draw + 1})", drawn, kinds, uni, transition, args, rng, dice), flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="the planted Latin, the text and texts of its chain under the readers of two discs, one disc and letters")
    run.add_argument("--scheme", choices=SCHEMES, default="core")
    run.add_argument("--pages", default=one_disc.PAGES)
    run.add_argument("--language", default="latin")
    run.add_argument("--nulls", type=int, default=NULLS)
    run.add_argument("--chains", type=int, default=CHAINS)
    run.add_argument("--restarts", type=int, default=RESTARTS)
    return parser.parse_args()


def long_enough(lines: Lines) -> Lines:
    return [line for line in lines if sum(len(word) for word in line) >= SHORTEST]


def kinds_of(number: dict[one_disc.Symbol, int], count: int) -> np.ndarray:
    """[symbol] the number of its kind (`core`, `front`, `ending` ...)."""
    names: dict[str, int] = {}
    out = np.zeros(count, dtype=np.int64)
    for symbol, at in number.items():
        out[at] = names.setdefault(symbol[0], len(names))
    return out


def describe(
    label: str,
    lines: Lines,
    kinds: np.ndarray,
    uni: np.ndarray,
    transition: np.ndarray,
    args: argparse.Namespace,
    rng: np.random.Generator,
    dice: random.Random,
    letters: list[int] | None = None,
) -> str:
    """A text under the readers of two discs, one disc and letters, each against the words of its lines in another order."""
    started = time.time()
    out = [f"  {label}: {one_disc.symbols_in(lines)} symbols in {len(lines)} lines"]
    mixed = [[dice.sample(line, len(line)) for line in lines] for _ in range(args.nulls)]
    for reader in ("two discs", "one disc", "letters"):
        own, table = fitted(lines, kinds, uni, transition, reader, rng, args.restarts)
        null = [fitted(one, kinds, uni, transition, reader, rng, args.restarts)[0] for one in mixed]
        row = (
            f"    read as {reader}: {own:.3f} bits a symbol, the words of a line shuffled {np.mean(null):.3f} ({min(null):.3f} to {max(null):.3f}), "
            f"above {own - np.mean(null):+.3f} (z {(own - np.mean(null)) / (np.std(null) + 1e-9):+.1f})"
        )
        if letters is not None:
            row += f"; letters given back {given_back(lines, table, uni, transition, reader, letters):.3f}"
        out.append(row)
    out.append(f"    ({time.time() - started:.0f} s)")
    return "\n".join(out)


def planted(lines: Lines, kinds: np.ndarray, rng: np.random.Generator, discs: int) -> tuple[Lines, list[int]]:
    """
    Held-out Latin written with `discs` discs set in turn (module, Control), in the lines and the kinds of symbols of
    the text. The lines and the letters.
    """
    letters = [x for word in decrypt.latin_words(one_disc.symbols_in(lines) + 400) for x in word]
    homophones = {int(kind): symbols_of_moves(np.flatnonzero(kinds == kind), rng) for kind in np.unique(kinds)}
    out, at = [], 0
    for line in lines:
        row, before = [], []
        for word in line:
            symbols = []
            for symbol in word:
                move = (letters[at] - (before[-discs] if len(before) >= discs else 0)) % PLACES
                symbols.append(int(rng.choice(homophones[int(kinds[symbol])][move])))
                before.append(letters[at])
                at += 1
            row.append(tuple(symbols))
        out.append(row)
    return out, letters[:at]


def symbols_of_moves(own: np.ndarray, rng: np.random.Generator) -> list[np.ndarray]:
    """
    The symbols of one kind dealt to the 17 moves, each move at least one.

    Raises:
        ValueError: The kind has fewer symbols than there are moves: such a text could not be read back.
    """
    if len(own) < PLACES:
        raise ValueError(f"a kind of {len(own)} symbols cannot write {PLACES} moves apart")

    dealt = rng.permutation(own)
    cuts = np.linspace(0, len(own), PLACES + 1).astype(int)
    return [dealt[cuts[move] : cuts[move + 1]] for move in range(PLACES)]


def fitted(
    lines: Lines, kinds: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str, rng: np.random.Generator, restarts: int = RESTARTS
) -> tuple[float, np.ndarray]:
    """
    EM from random starts: the best log2 likelihood a symbol and its table [move or letter][symbol].

    Raises:
        ValueError: An unknown reader.
    """
    if reader not in ("two discs", "one disc", "letters"):
        raise ValueError(f"a reader is two discs, one disc or letters, not {reader!r}")

    symbols, there = one_disc.padded(lines)
    total = int(there.sum())
    count = len(kinds)
    best_value, best_table = -np.inf, None
    for _ in range(restarts):
        table = by_kind(rng.dirichlet(np.ones(count), PLACES), kinds)
        value = -np.inf
        for _ in range(ROUNDS):
            counts = np.full((PLACES, count), 1e-3)
            if reader == "two discs":
                likelihood = expected(symbols, there, table, uni, transition, counts)
            else:
                absolute = np.full(count, reader == "letters")
                likelihood = one_disc.expected(symbols, there, table, uni, transition, absolute, counts)
            table = by_kind(counts, kinds)
            settled = likelihood - value < 1e-4 * total
            value = likelihood
            if settled:
                break
        if value > best_value:
            best_value, best_table = value, table
    return best_value / total, best_table


def by_kind(counts: np.ndarray, kinds: np.ndarray) -> np.ndarray:
    """The table from counts [move][symbol]: a move writes one of the symbols of the kind that stands there."""
    out = np.array(counts, dtype=float)
    for kind in np.unique(kinds):
        own = kinds == kind
        out[:, own] /= out[:, own].sum(1, keepdims=True)
    return out


def expected(symbols: np.ndarray, there: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, counts: np.ndarray) -> float:
    """
    Forward and backward over all the lines at once, the state the last two letters: adds the expected counts
    [move][symbol], returns the log2 likelihood. Every line has at least SHORTEST symbols.
    """
    lines, longest = symbols.shape
    # [place in the line][line][letter two back][letter]: what the symbol there gives the move between them.
    moved = table[DIFFERENCE][:, :, symbols].transpose(3, 2, 0, 1)
    first = uni[None, :] * table[:, symbols[:, 0]].T
    second = first[:, :, None] * transition[None] * table[:, symbols[:, 1]].T[:, None, :]
    forward = np.empty((longest, lines, PLACES, PLACES))
    scale = np.ones((longest, lines))
    scale[1] = second.sum((1, 2))
    forward[1] = second / scale[1][:, None, None]
    for at in range(2, longest):
        now = np.einsum("lab,bc,lac->lbc", forward[at - 1], transition, moved[at])
        held = there[:, at]
        scale[at, held] = now[held].sum((1, 2))
        forward[at] = np.where(held[:, None, None], now / np.where(held, now.sum((1, 2)), 1.0)[:, None, None], forward[at - 1])

    backward = np.ones((longest, lines, PLACES, PLACES))
    for at in range(longest - 1, 1, -1):
        now = np.einsum("bc,lac,lbc->lab", transition, moved[at], backward[at])
        held = there[:, at]
        backward[at - 1] = np.where(held[:, None, None], now / np.where(held, now.sum((1, 2)), 1.0)[:, None, None], backward[at])

    start = forward[1] * backward[1]
    start /= start.sum((1, 2), keepdims=True)
    np.add.at(counts.T, symbols[:, 0], start.sum(2))
    np.add.at(counts.T, symbols[:, 1], start.sum(1))
    for at in range(2, longest):
        held = there[:, at]
        joint = np.einsum("lab,bc,lac,lbc->lac", forward[at - 1][held], transition, moved[at][held], backward[at][held])
        joint /= joint.sum((1, 2), keepdims=True)
        np.add.at(counts.T, symbols[held, at], joint.reshape(len(joint), -1) @ FOLDED)
    return float(np.log2(scale).sum())


def given_back(lines: Lines, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str, letters: list[int]) -> float:
    """The share of the true letters the best paths of the lines give back."""
    at = right = 0
    for line in lines:
        row = one_disc.symbols_of_line(line)
        if reader == "two discs":
            path = best_path(row, table, uni, transition)
        else:
            path = one_disc.best_path(row, table, uni, transition, "letter" if reader == "letters" else "move")
        right += sum(one == other for one, other in zip(path, letters[at : at + len(path)]))
        at += len(path)
    return right / at


def best_path(row: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray) -> list[int]:
    """The likeliest letters of a line under a fitted table of two discs."""
    tiny = 1e-300
    score = np.log2(uni + tiny)[:, None] + np.log2(table[:, row[0]] + tiny)[:, None] + np.log2(transition + tiny) + np.log2(table[:, row[1]] + tiny)[None, :]
    back = []
    for symbol in row[2:]:
        through = score[:, :, None] + np.log2(transition + tiny)[None, :, :] + np.log2(table[DIFFERENCE, symbol] + tiny)[:, None, :]
        back.append(through.argmax(0))
        score = through.max(0)
    before, last = np.unravel_index(score.argmax(), score.shape)
    path = [int(before), int(last)]
    for pointer in reversed(back):
        path.insert(0, int(pointer[path[0], path[1]]))
    return path


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
