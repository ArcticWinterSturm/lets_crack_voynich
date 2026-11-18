"""
Is the wheel set anew for a line? A reader with a hidden turn of the wheel shared by the lines of one label.

RemoteFox, 10 Nov 2026, of the sign glued to the start of a line: "pismeno je realne nejaky nastaveni, ktery ti rika
at pretocis kola na tohle ... casto byva na zacatku odstavce a kdybych to delal ja, tak si udelam nastaveni presne
tam"; 11 Nov, of f66r: "asi meni nastaveni po kazdym radku". Every reader so far fitted one table over all the
pages; if the wheel is turned at the start of a line or of a page, one table cannot read the text even when the
shape of the cipher is right.

Reader    the hidden chain of letters and the table [place or move][symbol] of move_reader.py (`letters`: a symbol
          stands for a letter; `one disc`: for the move from the letter before). Every label has a hidden turn of
          0 to 16 places: under the turn c the symbols of place (or move) x are those the table has at x + c.
          The turn is summed out in the fit (EM); the lines of a label share it.
Labels    `first`: the sign the line begins with; `page`: the page; `line`: every line its own.
Measured  the log2 likelihood of the text a symbol, and how much of it the turns give: the same reader with no
          turn (the fit of move_reader.py) on the same lines.
Mixed     the same fit with 17 dealt orders of the rows of the table for a label to choose from instead of the 17
          turns: lines of one label that only write other words gain as much from it, a turned wheel does not.
Nulls     `labels`: the labels dealt anew among the lines (as many lines a label; the turns keep their freedom,
          the real labelling loses its meaning); `words`: the words of every line in another order.
Control   held-out Latin written with a secret turn for every label of the text, in the lines and with the kinds
          of symbols of the text. The reader must give the letters back with the true labels and must not with
          the labels dealt anew. A text whose control does not come back in the same run is not judged.
Assumed   by the agent, not said by RemoteFox: a setting is a turn of the whole table by a number of places; the
          alphabet lies on the row in the order of box.plaintext.latin17.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/setting_reader.py run --labels first --scheme core > results/<dir>/setting_reader_first_core_run.txt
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
from analysis.kolo.knife_sieve import Text
from analysis.slovo import disc_reader
from analysis.slovo import move_reader as one_disc
from analysis.kolo import dial_quarters as quarters

PLACES = one_disc.PLACES
DIFFERENCE = one_disc.DIFFERENCE
FOLDED = one_disc.FOLDED
SCHEMES = ("core", "front", "core,ending", "front,ending")
LABELS = ("first", "page", "line")
READERS = ("letters", "one disc")
ROUNDS = 100
RESTARTS = 4
NULLS = 2
# [turn][place]: the row of the table a place reads under a turn.
TURNED = (np.arange(PLACES)[None, :] + np.arange(PLACES)[:, None]) % PLACES
Lines = one_disc.Lines


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    print(sources.banner(*[sources.page(name) for name in pages]))
    rows, names = labelled(pages, args.scheme, args.labels)
    lines, count, number = one_disc.numbered(rows)
    kinds = disc_reader.kinds_of(number, count)
    labels, label_names = as_numbers(names)
    print(f"the scheme `{args.scheme}`: {one_disc.symbols_in(lines)} symbols of {count} in {len(lines)} lines; the labels `{args.labels}`: {len(label_names)}")
    uni, transition = one_disc.language_chain(args.language)
    rng = streams.np_rng(SEED, "setting_reader", args.scheme, args.pages, args.labels)
    dice = streams.rng(SEED, "setting_reader", "nulls", args.scheme, args.pages, args.labels)
    for reader in args.readers.split(","):
        plant, letters, secret = planted(lines, kinds, labels, streams.np_rng(SEED, "setting_reader", "plant", reader, args.labels), reader)
        print(
            describe(f"the planted Latin ({reader}, a secret turn a label)", plant, kinds, labels, uni, transition, reader, args, rng, dice, letters),
            flush=True,
        )
        print(describe("the manuscript", lines, kinds, labels, uni, transition, reader, args, rng, dice, label_names=label_names), flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="the planted Latin and the text under a reader with a hidden turn a label")
    run.add_argument("--scheme", choices=SCHEMES, default="core")
    run.add_argument("--labels", choices=LABELS, default="first")
    run.add_argument("--readers", default=",".join(READERS))
    run.add_argument("--pages", default=one_disc.PAGES)
    run.add_argument("--language", default="latin")
    run.add_argument("--nulls", type=int, default=NULLS)
    run.add_argument("--restarts", type=int, default=RESTARTS)
    return parser.parse_args()


def labelled(pages: list[str], scheme: str, labels: str) -> tuple[list[list[tuple[one_disc.Symbol, ...]]], list[str]]:
    """
    The lines as words of symbols (move_reader.manuscript: a word that is not cut into units ends the row there)
    and the label of every row; a row that goes on after such a word keeps the label of its line.

    Raises:
        ValueError: An unknown kind of label.
    """
    if labels not in LABELS:
        raise ValueError(f"the labels are one of {', '.join(LABELS)}, not {labels!r}")

    text = Text.of(pages, benches=True)
    rows, names = [], []
    for name, line in zip(text.names, text.lines):
        spellings = [text.types[text.type_of[token]] for token in line]
        first = spellings[0][0][0] if spellings and spellings[0] else "?"
        label = {"first": first, "page": name.split(".")[0], "line": name}[labels]
        row: list[tuple[one_disc.Symbol, ...]] = []
        for found in spellings:
            units = [one_disc.units_of(word) for word in quarters.unbenched(found, one_disc.BENCH)]
            units = [one for one in units if one]
            if not units:
                if row:
                    rows.append(row)
                    names.append(label)
                row = []
                continue

            row.append(tuple(symbol for unit in min(units, key=len) for symbol in one_disc.symbols_of(unit, scheme)))
        if row:
            rows.append(row)
            names.append(label)
    return rows, names


def as_numbers(names: list[str]) -> tuple[np.ndarray, list[str]]:
    found: dict[str, int] = {}
    return np.array([found.setdefault(name, len(found)) for name in names]), list(found)


def describe(
    label: str,
    lines: Lines,
    kinds: np.ndarray,
    labels: np.ndarray,
    uni: np.ndarray,
    transition: np.ndarray,
    reader: str,
    args: argparse.Namespace,
    rng: np.random.Generator,
    dice: random.Random,
    letters: list[int] | None = None,
    label_names: list[str] | None = None,
) -> str:
    """A text under the reader with turns: against no turn, the labels dealt anew, and the words of a line shuffled."""
    started = time.time()
    out = [f"  {label}: {one_disc.symbols_in(lines)} symbols in {len(lines)} lines, read as {reader}"]
    own, table, turns = fitted(lines, kinds, labels, uni, transition, reader, rng, args.restarts)
    still, flat, _ = fitted(lines, kinds, np.zeros(len(lines), dtype=np.int64), uni, transition, reader, rng, args.restarts, turned=False)
    row = f"    with a turn a label {own:.3f} bits a symbol, with no turn {still:.3f}: the turns give {own - still:+.3f}"
    if letters is not None:
        row += f"; letters given back {given_back(lines, table, turns, labels, uni, transition, reader, letters):.3f}"
        row += f", with no turn {given_back(lines, flat, np.zeros((1, PLACES)), np.zeros(len(lines), dtype=np.int64), uni, transition, reader, letters):.3f}"
    out.append(row)
    dealt = []
    for _ in range(args.nulls):
        mixed = np.array(dice.sample(list(labels), len(labels)))
        value, null_table, null_turns = fitted(lines, kinds, mixed, uni, transition, reader, rng, args.restarts)
        dealt.append(value)
        if letters is not None:
            out.append(
                f"    the labels dealt anew: {value:.3f}, letters given back {given_back(lines, null_table, null_turns, mixed, uni, transition, reader, letters):.3f}"
            )
    out.append(f"    the labels dealt anew {np.mean(dealt):.3f} ({min(dealt):.3f} to {max(dealt):.3f}): the true labels above them {own - np.mean(dealt):+.3f}")
    value = fitted(lines, kinds, labels, uni, transition, reader, rng, args.restarts, rows=mixed_rows(rng))[0]
    out.append(f"    the rows of the table mixed for a label instead of turned {value:.3f}: the turns above the mixing {own - value:+.3f}")
    shuffled = [[dice.sample(line, len(line)) for line in lines]]
    value = fitted(shuffled[0], kinds, labels, uni, transition, reader, rng, args.restarts)[0]
    out.append(f"    the words of a line shuffled {value:.3f}: the text above it {own - value:+.3f}")
    if label_names is not None and len(label_names) <= 40:
        sizes = np.bincount(labels, minlength=len(label_names))
        shown = sorted(range(len(label_names)), key=lambda at: -sizes[at])
        out.append("    the turns: " + ", ".join(f"{label_names[at]} ({sizes[at]} lines) {int(turns[at].argmax())} ({turns[at].max():.2f})" for at in shown))
    out.append(f"    ({time.time() - started:.0f} s)")
    return "\n".join(out)


def mixed_rows(rng: np.random.Generator) -> np.ndarray:
    """As many orders of the rows of the table as there are turns, the first the table as it is, the others dealt."""
    return np.array([np.arange(PLACES), *[rng.permutation(PLACES) for _ in range(PLACES - 1)]])


def planted(lines: Lines, kinds: np.ndarray, labels: np.ndarray, rng: np.random.Generator, reader: str) -> tuple[Lines, list[int], np.ndarray]:
    """
    Held-out Latin written as the reader reads, with a secret turn for every label (module, Control). The lines,
    the letters and the turns.
    """
    letters = [x for word in decrypt.latin_words(one_disc.symbols_in(lines) + 400) for x in word]
    homophones = {int(kind): disc_reader.symbols_of_moves(np.flatnonzero(kinds == kind), rng) for kind in np.unique(kinds)}
    secret = rng.integers(PLACES, size=int(labels.max()) + 1)
    out, at = [], 0
    for line, label in zip(lines, labels):
        row, before = [], 0
        for word in line:
            symbols = []
            for symbol in word:
                value = letters[at] if reader == "letters" else (letters[at] - before) % PLACES
                symbols.append(int(rng.choice(homophones[int(kinds[symbol])][(value + secret[label]) % PLACES])))
                before = letters[at]
                at += 1
            row.append(tuple(symbols))
        out.append(row)
    return out, letters[:at], secret


def fitted(
    lines: Lines,
    kinds: np.ndarray,
    labels: np.ndarray,
    uni: np.ndarray,
    transition: np.ndarray,
    reader: str,
    rng: np.random.Generator,
    restarts: int = RESTARTS,
    turned: bool = True,
    rows: np.ndarray = TURNED,
) -> tuple[float, np.ndarray, np.ndarray]:
    """
    EM from random starts: the best log2 likelihood a symbol, its table [place or move][symbol] and the shares
    [label][turn] the fit gives the turns of the labels. With turned=False no label is turned. `rows` [turn][place]
    says which row of the table a place reads under a turn: the turns of the wheel, or (mixed_rows) as many
    orders of the rows that are no turns, to see whether a gain of the turns is a gain of turning.

    Raises:
        ValueError: An unknown reader.
    """
    if reader not in READERS:
        raise ValueError(f"a reader is one of {', '.join(READERS)}, not {reader!r}")

    symbols, there = one_disc.padded(lines)
    total = int(there.sum())
    count = len(kinds)
    groups = int(labels.max()) + 1
    allowed = np.arange(PLACES) if turned else np.array([0])
    best = (-np.inf, None, None)
    for _ in range(restarts):
        table = disc_reader.by_kind(rng.dirichlet(np.ones(count), PLACES), kinds)
        value = -np.inf
        shares = np.zeros((groups, PLACES))
        for _ in range(ROUNDS):
            logs = np.full((PLACES, len(lines)), -np.inf)
            seen = {}
            for turn in allowed:
                logs[turn], seen[int(turn)] = read(symbols, there, table[rows[turn]], uni, transition, reader)
            of_group = np.zeros((groups, PLACES))
            np.add.at(of_group, labels, logs.T)
            of_group = np.where(np.isfinite(of_group), of_group, -np.inf)
            top = of_group.max(1, keepdims=True)
            likelihood = float((top[:, 0] + np.log2(np.exp2(of_group - top).sum(1)) - np.log2(len(allowed))).sum())
            shares = np.exp2(of_group - top)
            shares /= shares.sum(1, keepdims=True)
            counts = np.full((PLACES, count), 1e-3)
            for turn, posterior in seen.items():
                weighted = posterior * shares[labels, turn][:, None, None]
                turned_counts = np.zeros((PLACES, count))
                np.add.at(turned_counts.T, symbols[there], weighted[there])
                np.add.at(counts, rows[turn], turned_counts)
            table = disc_reader.by_kind(counts, kinds)
            settled = likelihood - value < 1e-4 * total
            value = likelihood
            if settled:
                break
        if value > best[0]:
            best = (value, table, shares)
    return best[0] / total, best[1], best[2]


def read(symbols: np.ndarray, there: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str) -> tuple[np.ndarray, np.ndarray]:
    """
    Forward and backward over all the lines at once under one table: the log2 likelihood of every line, and for
    every symbol the shares [line][place in the line][place or move] of what it stands for.
    """
    lines, longest = symbols.shape
    moves = reader == "one disc"
    written = table[:, symbols].transpose(1, 2, 0)
    if moves:
        step = transition[None, None] * table[DIFFERENCE][:, :, symbols].transpose(2, 3, 0, 1)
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
    return np.log2(scale).sum(0), posterior


def given_back(
    lines: Lines, table: np.ndarray, turns: np.ndarray, labels: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str, letters: list[int]
) -> float:
    """The share of the true letters the best paths of the lines give back, every line under the likeliest turn of its label."""
    at = right = 0
    name = "letter" if reader == "letters" else "move"
    for line, label in zip(lines, labels):
        turned = np.roll(table, -int(turns[label].argmax()), axis=0)
        path = one_disc.best_path(one_disc.symbols_of_line(line), turned, uni, transition, name)
        right += sum(one == other for one, other in zip(path, letters[at : at + len(path)]))
        at += len(path)
    return right / at


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
