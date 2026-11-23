"""
Is a word a move of the wheel? A reader for a cipher with a state, tried on the text.

RemoteFox, of the wheel: "otoč kolo po každém znaku co zapíšeš ... znak by mi řekl o kolik". If what is written says
by how much the wheel is turned, a symbol of the text does not stand for a letter but for a MOVE along the row, and
the plain letter is the place reached: the moves summed from the start of the line. Such a text has no letter
frequencies and its neighbouring words do not follow one another, and a solver of a substitution cannot read it.

Units     a word is cut into the fewest units of the shape prefix (`q`, `o`, `y`), core (a bench, a gallows or
          `d` / `s` in its place, a second bench), a count of `e`, ending (`a` / `o`, up to three `i`, `d`, a closing
          sign, `y`); FAKTA A13, A16. A unit is written as symbols by a scheme: `core` (the core with its count of
          e), `front` (prefix and core), `unit` (core with count, and ending), `core,ending` and `front,ending`;
          `start` and `start,end` take a leading `q` and a final `dy` for marks that are no part of a symbol
          (the start is the high place with its `o` or `y`, the end the count of e with the ending); `high`
          and `high,end` take the `o` or `y` before the high place for a mark as well
          (two symbols a unit). A symbol in fewer than RARE places goes to a class `rest` of its kind.
Across    `across` cuts over the space (the agent of the wheel, 23 Nov 2026: the seam, a bench at the start of a
          word and `q` all answer to the end of the word before, so the start of a word may belong to the step
          before): a word is its front piece (prefix, bench, gallows, second bench), its core (the count of e,
          `a` / `o` and the strokes, and whatever lies between in a word of several units) and its ending (`d`,
          a closing sign, `y`); the symbols of a line are the front of its first word marked `^`, then per word
          its core and the ending of that word joined to the front of the NEXT word, the ending of the last word
          marked `$`. Two kinds of symbols: `seam` and `core` (`across`).
Seam      `front|seam` and `core|seam`: the first symbol of a word carries the standing the word before left, by
          its last sign (`Y` after `y` or `d`, `N` after `n r l s o m`, `S` at the start of a line, `O` else): the
          seam read as a switch of two positions (the night of 17 Nov 2026), so that the same front piece may
          stand for another letter or move in another position. The symbols inside a word carry none.
          With these schemes a third reader, `seam`: RemoteFox 18 Nov 2026, of the seam: "neco rika spis o
          kvadrantech kde z kola se to bere ne? nebo o postupu? to co popisujes zni jako rotace kol". Read as
          the procedure (the agent's reading): after a word that ends in `y` or `d`, and at the start of a
          line, the wheel is set anew, and the symbol stands for a place of the row; after any other end it
          goes on from where it stands, and the symbol stands for a move. Its control is Latin written so,
          the positions of the switch taken from the text.
Reader    a hidden chain of letters, the 17 classes of box.plaintext.latin17 lying on the row in their order, with
          the bigram of a language (box.battery.models) as its transitions. Two readers, both fitted by EM from
          random starts:
            move    a symbol depends on the difference of the new letter and the one before (a table
                    [move][symbol]); the first symbol of a line moves from place 0 of the row;
            letter  a symbol depends on the letter alone (a homophonic substitution, no state).
          Measured: the log2 likelihood of the text a symbol.
Null      the words of every line in another order (the same symbols, other sums), fitted anew by the same code.
Control   held-out Latin written as moves: its letters as places of the row, their differences as moves, a move
          written by one of its symbols (as many symbols as the text has, a move's symbols by its share), the lines
          and words as long as the text's. The reader of moves must stand above its null and give the letters
          back; the reader of letters must not. And the same Latin written with no state, a letter by one of
          its symbols: there the reader of letters must give the letters back. About half the random starts of the fit find a planted table
          and the rest find nothing (nothing lies between), so the best of RESTARTS starts is taken; a text
          whose control does not come back in the same run is not judged.
Chain     `chain`: what the readers make of a text with nothing in it but the first-order ties of the text's own
          symbols: texts drawn from the text's chain (a symbol by the one before it, the first of a line by the
          firsts of lines; the lines and words as long as the text's). A gain of the text that such a text
          has too is the seam and its like seen through the reader, not a cipher of moves.
Text      his readings where he read the page (box.sources), ZL elsewhere: of the eight pages four are his.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py run --scheme core --pages f66r,f58r,f49v,f85r1,f111r,f76r,f80r,f85r2 > results/<dir>/move_reader_core_eight_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py languages --scheme core > results/<dir>/move_reader_languages_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py chain --scheme core > results/<dir>/move_reader_chain_run.txt
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import collections

import numpy as np

from box import sources
from box.battery import models
from box.battery import decrypt
from box.control import streams
from box.plaintext import latin17
from analysis.kolo.line_ways import SEED
from analysis.kolo.knife_sieve import Text
from analysis.kolo import dial_quarters as quarters

PAGES = "f66r,f58r,f49v,f85r1,f111r,f76r,f80r,f85r2"
SCHEMES = ("core", "front", "unit", "core,ending", "front,ending", "start", "start,end", "high", "high,end", "front|seam", "core|seam", "across")
ACROSS = "across"
READERS = ("move", "letter")
SET_ANEW = ("Y", "S")
UNIT = re.compile(r"^((?:q )?(?:[oy] )?)((?:[cs]h )?)((?:[ktpfds] )?)((?:[cs]h )?)((?:e ){0,3})((?:[oa] )?)((?:i ){0,3})((?:d )?)((?:[nrlms] )?)((?:y )?)$")
BENCH = "gallows"
SEAM = {"y": "Y", "d": "Y", "n": "N", "r": "N", "l": "N", "s": "N", "o": "N", "m": "N"}
PLACES = latin17.NPLACE
RARE = 5
ROUNDS = 150
RESTARTS = 8
NULLS = 6
SHOWN = 8
CHAINS = 3
DIFFERENCE = (np.arange(PLACES)[None, :] - np.arange(PLACES)[:, None]) % PLACES
# [letter before * 17 + letter][move]: 1 where the pair is that move.
FOLDED = np.eye(PLACES)[DIFFERENCE.ravel()]
Unit = tuple[str, ...]
Symbol = tuple[str, str]
Lines = list[list[tuple[int, ...]]]


def main() -> None:
    args = parse_args()
    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    print(sources.banner(*[sources.page(name) for name in pages]))
    lines, count, number = numbered(manuscript(pages, args.scheme))
    print(f"the scheme `{args.scheme}`: {symbols_in(lines)} symbols of {count} in {len(lines)} lines")
    if args.command == "languages":
        print(describe_languages(lines, count, args))
        return
    if args.command == "chain":
        print(describe_chain(lines, count, args))
        return

    uni, transition = language_chain(args.language)
    rng = streams.np_rng(SEED, "move_reader", args.scheme, args.pages, args.language)
    dice = streams.rng(SEED, "move_reader", "nulls", args.scheme, args.pages)
    plant, plant_count, letters = planted(lines, count, streams.np_rng(SEED, "move_reader", "plant", args.scheme, args.pages))
    print(f"the language {args.language}")
    print(describe("the planted Latin (written as moves)", plant, plant_count, uni, transition, args.nulls, rng, dice, letters)[0])
    plain, plain_count, letters = planted(lines, count, streams.np_rng(SEED, "move_reader", "plant of letters", args.scheme, args.pages), moves=False)
    print(describe("the planted Latin (written as letters)", plain, plain_count, uni, transition, args.nulls, rng, dice, letters)[0])
    anew = set_anew(number, count) if args.scheme.endswith("|seam") else None
    if anew is not None:
        by_seam, seam_count, letters, planted_anew = planted_by_seam(
            lines, anew, count, streams.np_rng(SEED, "move_reader", "plant by the seam", args.scheme, args.pages)
        )
        print(describe("the planted Latin (written by the seam)", by_seam, seam_count, uni, transition, args.nulls, rng, dice, letters, planted_anew)[0])
    text, tables = describe("the manuscript", lines, count, uni, transition, args.nulls, rng, dice, anew=anew)
    print(text)
    print(describe_table(lines, tables["move"], number, uni, transition))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="the planted Latin and the text read as moves and as letters, each against its lines shuffled")
    run.add_argument("--language", default="latin", help="the language of the hidden chain (a name of box.battery.models.languages17)")
    languages = commands.add_parser("languages", help="the text read as moves and as letters under every language of the battery")
    chain = commands.add_parser("chain", help="the text and texts drawn from its own chain of symbols under both readers")
    chain.add_argument("--language", default="latin")
    chain.add_argument("--draws", type=int, default=CHAINS)
    for command in (run, languages, chain):
        command.add_argument("--scheme", choices=SCHEMES, default="core")
        command.add_argument("--pages", default=PAGES)
        command.add_argument("--nulls", type=int, default=NULLS)
    return parser.parse_args()


def manuscript(pages: list[str], scheme: str) -> list[list[tuple[Symbol, ...]]]:
    """The lines as words of symbols; a word that is not cut into units ends the line there."""
    text = Text.of(pages, benches=True)
    out = []
    for line in text.lines:
        row: list[tuple[Symbol, ...]] = []
        before = "S"
        for token in line:
            found = [units_of(word) for word in quarters.unbenched(text.types[text.type_of[token]], BENCH)]
            found = [units for units in found if units]
            if not found:
                if row:
                    out.append(row)
                row, before = [], "O"
                continue

            symbols = [symbol for unit in min(found, key=len) for symbol in symbols_of(unit, scheme.split("|")[0])]
            if scheme.endswith("|seam"):
                symbols[0] = (symbols[0][0], f"{before}:{symbols[0][1]}")
            row.append(tuple(symbols))
            before = SEAM.get("".join(min(found, key=len)[-1])[-1:], "O")
        if row:
            out.append(row)
    return [across(row) for row in out] if scheme == ACROSS else out


def units_of(word: tuple[str, ...]) -> list[Unit] | None:
    """The fewest units a word is cut into, the first as long as it can be; None when some sign fits no unit."""
    best: dict[int, list[Unit]] = {len(word): []}
    for start in range(len(word) - 1, -1, -1):
        for end in range(len(word), start, -1):
            unit = parts_of(word[start:end])
            if unit and end in best and (start not in best or len(best[end]) + 1 < len(best[start])):
                best[start] = [unit, *best[end]]
    return best.get(0)


def parts_of(signs: tuple[str, ...]) -> Unit | None:
    """The ten places of a unit (module, Units), None when the signs are not one unit."""
    found = UNIT.match("".join(sign + " " for sign in signs))
    return tuple("".join(part.split()) for part in found.groups()) if found and signs else None


def symbols_of(unit: Unit, scheme: str) -> list[Symbol]:
    """
    A unit as the symbols of a scheme.

    Raises:
        ValueError: An unknown scheme.
    """
    prefix, bench, tall, bench_2, count, vowel, strokes, d, closing, y = unit
    front = prefix + bench + tall + bench_2
    core = bench + tall + bench_2 + count
    ending = vowel + strokes + d + closing + y
    if scheme == "core":
        return [("core", core)]
    if scheme == "front":
        return [("front", front)]
    if scheme == "unit":
        return [("unit", core + "." + ending)]
    if scheme == "core,ending":
        return [("core", core), ("ending", ending)]
    if scheme == "front,ending":
        return [("front", front), ("ending", count + ending)]

    start = prefix.removeprefix("q") + bench + tall + bench_2
    end = count + vowel + strokes + ("" if d and y and not closing else d + closing + y)
    if scheme == "start":
        return [("start", start)]
    if scheme == "start,end":
        return [("start", start), ("end", end)]
    if scheme == "high":
        return [("high", bench + tall + bench_2)]
    if scheme == "high,end":
        return [("high", bench + tall + bench_2), ("end", end)]
    if scheme == ACROSS:
        return [("front", front), ("core", count + vowel + strokes), ("end", d + closing + y)]
    raise ValueError(f"a scheme is one of {', '.join(SCHEMES)}, not {scheme!r}")


def across(line: list[tuple[Symbol, ...]]) -> list[tuple[Symbol, ...]]:
    """
    A line of words, each the pieces symbols_of gives its units under `across`, cut over the spaces (module,
    Across): the first word `^` + its front and its core, every later word the ending before + its front and its
    core, the last word also its ending + `$`.
    """
    out = []
    ending = "^"
    for pieces in line:
        core = "|".join(name for _, name in pieces[1:-1] if name)
        out.append((("seam", f"{ending}+{pieces[0][1]}"), ("core", core)))
        ending = pieces[-1][1]
    out[-1] = (*out[-1], ("seam", f"{ending}+$"))
    return out


def numbered(lines: list[list[tuple[Symbol, ...]]]) -> tuple[Lines, int, dict[Symbol, int]]:
    """The symbols as numbers, the commonest first, a symbol in fewer than RARE places as the `rest` of its kind."""
    seen = collections.Counter(symbol for line in lines for word in line for symbol in word)
    of_class: dict[Symbol, int] = {}
    number = {}
    for symbol, count in seen.most_common():
        standing = symbol[1].split(":")[0] + ":" if ":" in symbol[1] else ""
        number[symbol] = of_class.setdefault(symbol if count >= RARE else (symbol[0], standing + "rest"), len(of_class))
    return [[tuple(number[symbol] for symbol in word) for word in line] for line in lines], len(of_class), number


def symbols_in(lines: Lines) -> int:
    return sum(len(word) for line in lines for word in line)


def language_chain(language: str) -> tuple[np.ndarray, np.ndarray]:
    """The unigram [17] and the transitions [letter before][letter] of a language of the battery, in the 17 classes."""
    lang = models.languages17()
    at = lang.index(language)
    uni = 2 ** (lang.d_uni[at] + lang.pooled_uni)
    transition = 2 ** (lang.d_bi[at] + lang.pooled_bi.reshape(-1)).reshape(PLACES, PLACES)
    return uni / uni.sum(), transition / transition.sum(1, keepdims=True)


def planted(lines: Lines, count: int, rng: np.random.Generator, moves: bool = True) -> tuple[Lines, int, list[int]]:
    """
    Held-out Latin as the text is cut (module, Control): written as moves, or with no state (a letter by one of its
    symbols). The lines, the number of its symbols, and its letters.
    """
    letters = [x for word in decrypt.latin_words(symbols_in(lines) + 400) for x in word]
    written = [(letters[at] - (letters[at - 1] if at else 0)) % PLACES for at in range(len(letters))] if moves else letters
    owned = np.maximum(1, np.round(np.bincount(written, minlength=PLACES) / len(written) * count).astype(int))
    first = np.concatenate([[0], np.cumsum(owned)])
    out, at = [], 0
    for line in lines:
        row, before = [], 0
        for word in line:
            symbols = []
            for _ in word:
                value = (letters[at] - before) % PLACES if moves else letters[at]
                symbols.append(int(first[value] + rng.integers(owned[value])))
                before = letters[at]
                at += 1
            row.append(tuple(symbols))
        out.append(row)
    return out, int(first[-1]), letters[:at]


def set_anew(number: dict[Symbol, int], count: int) -> np.ndarray:
    """[symbol] whether it stands where the wheel is set anew: after an end of SET_ANEW (module, Seam)."""
    out = np.zeros(count, dtype=bool)
    for symbol, at in number.items():
        out[at] = ":" in symbol[1] and symbol[1].split(":")[0] in SET_ANEW
    return out


def planted_by_seam(lines: Lines, anew: np.ndarray, count: int, rng: np.random.Generator) -> tuple[Lines, int, list[int], np.ndarray]:
    """
    Held-out Latin written as the seam reader reads: where the text has a symbol that sets the wheel anew, the
    letter by one of its symbols, elsewhere the move by one of its symbols. The lines, the number of symbols, the
    letters, and which symbols set the wheel anew.
    """
    letters = [x for word in decrypt.latin_words(symbols_in(lines) + 400) for x in word]
    each = max(1, count // (2 * PLACES))
    half = each * PLACES
    out, at = [], 0
    for line in lines:
        row, before = [], 0
        for word in line:
            symbols = []
            for symbol in word:
                value = letters[at] if anew[symbol] else (letters[at] - before) % PLACES
                symbols.append(value * each + int(rng.integers(each)) + (0 if anew[symbol] else half))
                before = letters[at]
                at += 1
            row.append(tuple(symbols))
        out.append(row)
    return out, 2 * half, letters[:at], np.arange(2 * half) < half


def describe(
    label: str,
    lines: Lines,
    count: int,
    uni: np.ndarray,
    transition: np.ndarray,
    nulls: int,
    rng: np.random.Generator,
    dice: random.Random,
    letters: list[int] | None = None,
    anew: np.ndarray | None = None,
) -> tuple[str, dict[str, np.ndarray]]:
    """A text under both readers against its lines shuffled; with the true letters, the share the best path gives back."""
    out = [f"  {label}: {symbols_in(lines)} symbols of {count} in {len(lines)} lines"]
    mixed = [[dice.sample(line, len(line)) for line in lines] for _ in range(nulls)]
    tables = {}
    for reader in READERS + (("seam",) if anew is not None else ()):
        own, table = fitted(lines, count, uni, transition, reader, rng, anew)
        null = [fitted(one, count, uni, transition, reader, rng, anew)[0] for one in mixed]
        tables[reader] = table
        row = (
            f"    read as a {reader}: {own:.3f} bits a symbol, the words of a line shuffled {np.mean(null):.3f} ({min(null):.3f} to {max(null):.3f}), "
            f"above {own - np.mean(null):+.3f} (z {(own - np.mean(null)) / (np.std(null) + 1e-9):+.1f})"
        )
        if letters is not None:
            row += f"; letters given back {given_back(lines, table, uni, transition, reader, letters, anew):.3f}"
        out.append(row)
    return "\n".join(out), tables


def describe_languages(lines: Lines, count: int, args: argparse.Namespace) -> str:
    """The text under every language of the battery: per reader the gain above the lines shuffled."""
    rng = streams.np_rng(SEED, "move_reader", "languages", args.scheme, args.pages)
    dice = streams.rng(SEED, "move_reader", "languages", "nulls", args.scheme, args.pages)
    mixed = [[dice.sample(line, len(line)) for line in lines] for _ in range(args.nulls)]
    out = []
    for language in models.languages17().names:
        uni, transition = language_chain(language)
        row = f"  {language:14}"
        for reader in READERS:
            own = fitted(lines, count, uni, transition, reader, rng)[0]
            null = [fitted(one, count, uni, transition, reader, rng)[0] for one in mixed]
            row += f" as a {reader}: {own:.3f}, shuffled {np.mean(null):.3f}, above {own - np.mean(null):+.3f};"
        out.append(row)
    return "\n".join(out)


def describe_chain(lines: Lines, count: int, args: argparse.Namespace) -> str:
    """The text beside texts drawn from its own chain of symbols, each under both readers against its lines shuffled (module, Chain)."""
    uni, transition = language_chain(args.language)
    rng = streams.np_rng(SEED, "move_reader", "chain", args.scheme, args.pages, args.language)
    dice = streams.rng(SEED, "move_reader", "chain", "draws", args.scheme, args.pages)
    out = [describe("the manuscript", lines, count, uni, transition, args.nulls, rng, dice)[0]]
    for draw in range(args.draws):
        out.append(
            describe(
                f"a text drawn from the manuscript's chain of symbols, draw {draw}",
                drawn_from_chain(lines, dice),
                count,
                uni,
                transition,
                args.nulls,
                rng,
                dice,
            )[0]
        )
    return "\n".join(out)


def drawn_from_chain(lines: Lines, dice: random.Random) -> Lines:
    """A text with the first-order ties of the symbols of `lines` and nothing else: every symbol drawn by the one before it."""
    firsts = [line[0][0] for line in lines]
    after = collections.defaultdict(list)
    for line in lines:
        row = [symbol for word in line for symbol in word]
        for one, other in zip(row, row[1:]):
            after[one].append(other)
    out = []
    for line in lines:
        row, before = [], None
        for word in line:
            symbols = []
            for _ in word:
                before = dice.choice(firsts) if before is None else dice.choice(after[before] or firsts)
                symbols.append(before)
            row.append(tuple(symbols))
        out.append(row)
    return out


def describe_table(lines: Lines, table: np.ndarray, number: dict[Symbol, int], uni: np.ndarray, transition: np.ndarray) -> str:
    """The likeliest move of the commonest symbols, and the first lines under the reader of moves (a look, not a reading)."""
    names = collections.defaultdict(list)
    for symbol, at in number.items():
        names[at].append(symbol[1] or "-")
    moves = "  ".join(
        f"{'/'.join(names[at][:2])}>{int(table[:, at].argmax())} ({table[:, at].max() / table[:, at].sum():.2f})" for at in range(min(table.shape[1], 30))
    )
    shown = ["".join(latin17.LETTERS17[place] for place in best_path(symbols_of_line(line), table, uni, transition, "move")) for line in lines[:SHOWN]]
    return f"      the likeliest move of a symbol (its share): {moves}\n      the first lines under the reader of moves: " + " | ".join(shown)


def fitted(
    lines: Lines, count: int, uni: np.ndarray, transition: np.ndarray, reader: str, rng: np.random.Generator, anew: np.ndarray | None = None
) -> tuple[float, np.ndarray]:
    """EM from RESTARTS random starts: the best log2 likelihood a symbol, and its table [move or letter][symbol]."""
    symbols, there = padded(lines)
    absolute = as_letter(reader, count, anew)
    total = int(there.sum())
    best_value, best_table = -np.inf, None
    for _ in range(RESTARTS):
        table = by_kind(rng.dirichlet(np.ones(count), PLACES), absolute)
        value = -np.inf
        for _ in range(ROUNDS):
            counts = np.full((PLACES, count), 1e-3)
            likelihood = expected(symbols, there, table, uni, transition, absolute, counts)
            table = by_kind(counts, absolute)
            settled = likelihood - value < 1e-4 * total
            value = likelihood
            if settled:
                break
        if value > best_value:
            best_value, best_table = value, table
    return best_value / total, best_table


def by_kind(counts: np.ndarray, absolute: np.ndarray) -> np.ndarray:
    """
    The table of a reader from counts [move or letter][symbol]: a place of the row writes one of the symbols read as
    letters, a move one of the symbols read as moves, each kind with its own shares (which kind stands where is seen).
    """
    out = np.array(counts, dtype=float)
    for kind in (absolute, ~absolute):
        if kind.any():
            out[:, kind] /= out[:, kind].sum(1, keepdims=True)
    return out


def padded(lines: Lines) -> tuple[np.ndarray, np.ndarray]:
    """The lines as one table of symbols [line][place in the line] and where a symbol stands in it."""
    rows = [symbols_of_line(line) for line in lines]
    symbols = np.zeros((len(rows), max(len(row) for row in rows)), dtype=np.int64)
    there = np.zeros(symbols.shape, dtype=bool)
    for at, row in enumerate(rows):
        symbols[at, : len(row)] = row
        there[at, : len(row)] = True
    return symbols, there


def as_letter(reader: str, count: int, anew: np.ndarray | None) -> np.ndarray:
    """
    [symbol] whether the reader takes it for a letter (a place of the row) and not for a move.

    Raises:
        ValueError: An unknown reader, or the reader `seam` without the symbols that set the wheel anew.
    """
    if reader == "move":
        return np.zeros(count, dtype=bool)
    if reader == "letter":
        return np.ones(count, dtype=bool)
    if reader != "seam" or anew is None:
        raise ValueError(f"a reader is move, letter, or seam with a scheme of the seam, not {reader!r}")
    return anew


def expected(
    symbols: np.ndarray, there: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, absolute: np.ndarray, counts: np.ndarray
) -> float:
    """Forward and backward over all the lines at once: adds the expected counts [move or letter][symbol], returns the log2 likelihood."""
    longest = symbols.shape[1]
    as_move = table[DIFFERENCE][:, :, symbols].transpose(2, 3, 0, 1)
    as_place = table[:, symbols].transpose(1, 2, 0)[:, :, None, :]
    lettered = absolute[symbols]
    step = transition[None, None] * np.where(lettered[:, :, None, None], as_place, as_move)
    step = np.where(there[:, :, None, None], step, np.eye(PLACES)[None, None])
    # The first symbol of a line moves from place 0 of the row, so its move is its letter: one table for every reader.
    first = uni[None, :] * table[:, symbols[:, 0]].T
    forward = np.empty((longest, len(symbols), PLACES))
    scale = np.empty((longest, len(symbols)))
    scale[0] = first.sum(1)
    forward[0] = first / scale[0][:, None]
    for at in range(1, longest):
        now = np.einsum("la,lab->lb", forward[at - 1], step[:, at])
        scale[at] = now.sum(1)
        forward[at] = now / scale[at][:, None]
    backward = np.ones((longest, len(symbols), PLACES))
    for at in range(longest - 2, -1, -1):
        now = np.einsum("lab,lb->la", step[:, at + 1], backward[at + 1])
        backward[at] = now / now.sum(1, keepdims=True)
    posterior = forward[0] * backward[0]
    np.add.at(counts.T, symbols[:, 0], posterior / posterior.sum(1, keepdims=True))
    for at in range(1, longest):
        joint = forward[at - 1][:, :, None] * step[:, at] * backward[at][:, None, :]
        joint /= joint.sum((1, 2), keepdims=True)
        seen = np.where(lettered[:, at][:, None], joint.sum(1), joint.reshape(len(symbols), -1) @ FOLDED)
        np.add.at(counts.T, symbols[there[:, at], at], seen[there[:, at]])
    return float(np.log2(scale).sum())


def symbols_of_line(line: list[tuple[int, ...]]) -> np.ndarray:
    return np.array([symbol for word in line for symbol in word])


def steps_of(row: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, absolute: np.ndarray) -> tuple[list[np.ndarray], np.ndarray]:
    """Per symbol of a line its step [letter before][letter], and the first symbol's letters: it moves from place 0 of the row."""
    steps = [transition * (table[:, symbol][None, :] if absolute[symbol] else table[DIFFERENCE, symbol]) for symbol in row]
    return steps, uni * table[:, row[0]]


def best_path(row: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str, anew: np.ndarray | None = None) -> list[int]:
    """The likeliest letters of a line under a fitted table."""
    matrices, first = steps_of(row, table, uni, transition, as_letter(reader, table.shape[1], anew))
    score = np.log2(first + 1e-300)
    back = []
    for matrix in matrices[1:]:
        through = score[:, None] + np.log2(matrix + 1e-300)
        back.append(through.argmax(0))
        score = through.max(0)
    path = [int(score.argmax())]
    for pointer in reversed(back):
        path.insert(0, int(pointer[path[0]]))
    return path


def given_back(
    lines: Lines, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, reader: str, letters: list[int], anew: np.ndarray | None = None
) -> float:
    """The share of the true letters the best paths of the lines give back."""
    at = right = 0
    for line in lines:
        path = best_path(symbols_of_line(line), table, uni, transition, reader, anew)
        right += sum(one == other for one, other in zip(path, letters[at : at + len(path)]))
        at += len(path)
    return right / at


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
