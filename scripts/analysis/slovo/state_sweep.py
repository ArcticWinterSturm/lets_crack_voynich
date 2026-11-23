"""
Every simple way a wheel can keep its state, tried on the text by brute force (a family for the pool).

RemoteFox, 19 Nov 2026: "nevim proc proste neudelame bruteforce pres vsechny stavy. jakoze jeden krok, dva kroky,
n kroku. pak bruteforce po autoklicich na X ruznych variant, posledni pismeno, jen nektery znaky skacou a tak".
Every reader of this folder is one computation: a hidden chain of letters, a table [place][symbol], and the table
turned for every symbol by a number. Here the number is given by a rule and the rules are enumerated.

A rule     the table is turned for a symbol by
               hidden * (the letter before) + times * (what the words before it say)      (places of the row of 17)
           hidden   0 to 16: 0 no autokey on the plain letter; 16 the move from the letter before (one disc); the
                    others a wheel moved by a multiple of the letter before.
           what the words before say: a number read off every word (FEATURES: 1, its count of e, of i, of signs, of
                    benches, whether it has a gallows, the place of its gallows / its last sign / its first sign
                    in the row, whether it ends in y or d, starts with q, has an a, repeats the word before), taken
                    from the word just before (`last`: an autokey on what is written) or summed over all the words
                    before in the stretch (`sum`: a wheel that is turned and stays; with 1 it is a fixed step a
                    word, with a feature "only some words make it jump").
           times    1 to 16; a stretch is a line or a page.
A piece    one scheme of symbols under one rule: the table fitted to the text (EM), the log2 likelihood a symbol;
           and held-out Latin written by the same rule in the lines of the text with the text's own turns (the
           letters given back): a rule whose Latin does not come back is not judged.
Read       `summary`: a rule that turns a wheel has ONE number of times that reads, its neighbours do not (the
           planted step 5 against 4 and 6). A rule that only sorts the words by what stands before them (the
           seam) gains under every number of times alike. So per (scheme, hidden, feature, mode, stretch) the best
           number of times against the other fifteen, and the best rules by the likelihood above no rule.
Confirm    `confirm`: for named pieces the words of every line in another order (the rule read off the shuffled
           words), and the rows of the table dealt for a turn instead of turned.
Assumed    by the agent, not said by RemoteFox: a state is a turn of the whole table by places of the row of 17;
           the features; the cut of a word into units of ten places; the alphabet on the row in the order of
           box.plaintext.latin17; Latin; the same rule for the whole text.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/state_sweep.py run --part 0 --parts 4000 --limit 3 --checkpoint results/<dir>/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/state_sweep.py jobs --parts 1201 > state_sweep_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/state_sweep.py summary checkpoints/state_sweep_*.json > results/<dir>/state_sweep_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import functools
import collections
from pathlib import Path
from dataclasses import replace
from dataclasses import dataclass

import numpy as np

from box import job
from box import report
from box import sources
from box.battery import decrypt
from box.control import streams
from box.wheel import windows
from analysis.kolo.line_ways import SEED
from analysis.kolo.knife_sieve import Text
from analysis.slovo import disc_reader
from analysis.slovo import move_reader as one_disc
from analysis.kolo import dial_quarters as quarters

JOB = "state_sweep"
FORMAT = "state_sweep/1"
PAGES = one_disc.PAGES.split(",")
PLACES = one_disc.PLACES
SCHEMES = ("core", "front")
PIECE = "piece"
# under `across` a symbol in fewer places goes to the `rest` of its kind: the seams are many (an ending times a
# front piece); with move_reader.RARE the cut has 167 symbols, with 8 places 113 and planted Latin does not come
# back through untwist (0.03 to 0.09 of its letters), with 20 places 68 and it comes back whole by triples (0.999)
ACROSS_RARE = 20
MODES = ("last", "sum")
STRETCHES = ("line", "page")
NO_RULE = "none"
ROW_PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "s": 12, "y": 15, "e": 16}
ROUNDS = 100
RESTARTS = 4
BACK = 0.9
SHOWN = 40
Unit = one_disc.Unit


def main() -> None:
    args = parse_args()
    if args.command == "jobs":
        for part in range(args.parts):
            print(f"{JOB}: run --part {part} --parts {args.parts} --job {JOB}_{part:04d}")
        return
    if args.command == "summary":
        print(describe_summary([Path(name) for name in args.files]))
        return
    if args.command == "confirm":
        for name in args.pieces:
            print(describe_confirmed(name, args.draws), flush=True)
        return
    run_part(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="the pieces of a part: a scheme under a rule, the text and planted Latin")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first pieces of the part (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    jobs = commands.add_parser("jobs", help="the lines of the job file")
    jobs.add_argument("--parts", type=int, required=True)
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: the rules whose one number of times stands out, and the best rules")
    summary.add_argument("files", nargs="+")
    confirm = commands.add_parser("confirm", help="named pieces against the words of a line shuffled and against dealt rows of the table")
    confirm.add_argument("pieces", nargs="+", help='keys as the summary prints them, e.g. "core 0 e.sum.line.5"')
    confirm.add_argument("--draws", type=int, default=3)
    return parser.parse_args()


def run_part(args: argparse.Namespace) -> None:
    reg = registration()
    everything = pieces()
    mine = everything[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    print(f"{JOB} {FORMAT} registration {reg[:16]}; part {args.part}/{args.parts}: {len(mine)} of {len(everything)} pieces", flush=True)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {"registration": reg, "format": FORMAT, "part": args.part, "parts": args.parts, "pieces": {}, "finished": False}

    def checkpoint() -> None:
        if path is None:
            return

        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        if args.job is not None:
            job.push_checkpoint_bytes(report.job_name(path), data, force=True)

    progress = report.Progress(
        report.job_name(path) if path else report.job_name(), total=len(mine), part="pieces", unit="piece", done=len(record["pieces"]), checkpoint=checkpoint
    )
    for piece in mine:
        if piece.key in record["pieces"]:
            continue

        record["pieces"][piece.key] = judged(piece)
        progress.advance(1, piece.key)
        print(f"{piece.key}: {json.dumps(record['pieces'][piece.key])}", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


def judged(piece: Piece) -> dict:
    """One scheme under one rule (module, A piece)."""
    started = time.time()
    words = written(piece.scheme)
    uni, transition = one_disc.language_chain("latin")
    rng = streams.np_rng(SEED, JOB, piece.key)
    lines, kinds = numbered(words)
    symbols, there = one_disc.padded(lines)
    turns = turns_of(words, piece.rule)
    value, _ = fitted(symbols, there, turns, kinds, uni, transition, pair_of(piece.hidden), rng)
    plant, letters = planted(lines, kinds, turns, pair_of(piece.hidden), streams.np_rng(SEED, JOB, "plant", piece.key))
    planted_symbols, _ = one_disc.padded(plant)
    planted_value, table = fitted(planted_symbols, there, turns, kinds, uni, transition, pair_of(piece.hidden), rng)
    back = given_back(plant, turns, table, uni, transition, pair_of(piece.hidden), letters)
    return {
        "text": round(value, 4),
        "planted": round(planted_value, 4),
        "back": round(back, 4),
        "symbols": int(there.sum()),
        "seconds": round(time.time() - started),
    }


@functools.cache
def pieces() -> list[Piece]:
    """Every scheme under every rule: no rule and every (feature, mode, stretch, times), each with every hidden multiplier."""
    rules = [NO_RULE] + [f"{feature}.{mode}.{stretch}.{times}" for feature in FEATURES for mode in MODES for stretch in STRETCHES for times in range(1, PLACES)]
    return [Piece(scheme, hidden, rule) for scheme in SCHEMES for rule in rules for hidden in range(PLACES)]


def turns_of(words: list[list[Word]], rule: str) -> np.ndarray:
    """
    [line][place in the line] by how many places the table is turned for the symbol there by what the words before
    it say (module, A rule).

    Raises:
        ValueError: A rule that is not `none` or feature.mode.stretch.times.
    """
    longest = max(sum(len(word.symbols) for word in line) for line in words)
    out = np.zeros((len(words), longest), dtype=np.int64)
    if rule == NO_RULE:
        return out

    feature, mode, stretch, times = rule.split(".")
    if feature not in FEATURES or mode not in MODES or stretch not in STRETCHES:
        raise ValueError(f"a rule is {NO_RULE} or feature.mode.stretch.times, not {rule!r}")

    said = FEATURES[feature]
    page, total, before = None, 0, None
    for at, line in enumerate(words):
        if stretch == "line" or line[0].page != page:
            page, total, before = line[0].page, 0, None
        place = 0
        for word in line:
            value = 0 if before is None else (total if mode == "sum" else said(before[0], before[1]))
            out[at, place : place + len(word.symbols)] = (int(times) * value) % PLACES
            place += len(word.symbols)
            total += said(word, before[0] if before else None)
            before = (word, before[0] if before else None)
    return out


def pair_of(hidden: int, only: tuple[int, ...] | None = None) -> np.ndarray:
    """
    [letter before][letter] the row of the table the pair reads before any turn: the letter plus hidden times the
    letter before; with `only`, the letter before counts only when it is one of those letters.
    """
    places = np.arange(PLACES)
    counted = places if only is None else np.where(np.isin(places, only), places, 0)
    return (places[None, :] + hidden * counted[:, None]) % PLACES


def said_place(sign: str) -> int:
    return ROW_PLACE.get(sign, 0)


def first_sign(word: Word) -> str:
    prefix, bench, tall = word.units[0][:3]
    if prefix:
        return prefix[0]
    return "" if bench else tall[:1]


FEATURES = {
    "one": lambda word, before: 1,
    "e": lambda word, before: sum(len(unit[4]) for unit in word.units),
    "i": lambda word, before: sum(len(unit[6]) for unit in word.units),
    "signs": lambda word, before: len(word.signs),
    "bench": lambda word, before: sum(bool(unit[1]) + bool(unit[3]) for unit in word.units),
    "gallows": lambda word, before: int(any(unit[2] in tuple("ktpf") for unit in word.units)),
    "gallows_place": lambda word, before: next((said_place(unit[2]) for unit in word.units if unit[2] in tuple("ktpf")), 0),
    "last_place": lambda word, before: said_place(word.signs[-1]),
    "first_place": lambda word, before: said_place(first_sign(word)),
    "ends_y": lambda word, before: int(word.signs[-1] in ("y", "d")),
    "q": lambda word, before: int(word.signs[0] == "q"),
    "a": lambda word, before: int(any(unit[5] == "a" for unit in word.units)),
    "same": lambda word, before: int(before is not None and before.signs == word.signs),
}


def numbered(words: list[list[Word]]) -> tuple[one_disc.Lines, np.ndarray]:
    lines, count, number = one_disc.numbered([[word.symbols for word in line] for line in words])
    return lines, disc_reader.kinds_of(number, count)


@functools.cache
def written(scheme: str) -> list[list[Word]]:
    """
    The rows of the pages as words: the symbols of the scheme, the units and signs the features read, the page. A
    word that is not cut into units ends the row there (move_reader.manuscript); rows of fewer than two symbols are
    left out. Under `across` the words of the cut `unit` cut again over the spaces (move_reader, Across), the
    symbols in fewer than ACROSS_RARE places as the `rest` of their kind.
    """
    if scheme == one_disc.ACROSS:
        rows = [across(row) for row in written("unit")]
        seen = collections.Counter(symbol for row in rows for word in row for symbol in word.symbols)
        kept = {symbol: symbol if times >= ACROSS_RARE else (symbol[0], "rest") for symbol, times in seen.items()}
        return [[replace(word, symbols=tuple(kept[symbol] for symbol in word.symbols)) for word in row] for row in rows]

    text = Text.of(PAGES, benches=True)
    paragraphs = paragraph_numbers()
    if len(paragraphs) != len(text.lines):
        raise ValueError(f"{len(text.lines)} lines of the text, {len(paragraphs)} lines of its paragraphs")

    out = []
    for name, line, paragraph in zip(text.names, text.lines, paragraphs):
        row: list[Word] = []
        for token in line:
            read = [(one_disc.units_of(word), word) for word in quarters.unbenched(text.types[text.type_of[token]], one_disc.BENCH)]
            read = [one for one in read if one[0]]
            units = [one[0] for one in read]
            if not units:
                if len(row) > 1:
                    out.append(row)
                row = []
                continue

            best = min(units, key=len)
            if scheme == PIECE:
                signs = next(tuple(word) for found, word in read if found is best)
                symbols = tuple((PIECE, "".join(piece)) for piece in windows.fewest(signs))
            else:
                symbols = tuple(symbol for unit in best for symbol in one_disc.symbols_of(unit, scheme))
            row.append(Word(symbols, tuple(best), "".join(part for unit in best for part in unit), name.split(".")[0], paragraph))
        if len(row) > 1:
            out.append(row)
    return out


def across(row: list[Word]) -> list[Word]:
    """A row of words cut over the spaces (move_reader, Across)."""
    pieces = [[piece for unit in word.units for piece in one_disc.symbols_of(unit, one_disc.ACROSS)] for word in row]
    return [replace(word, symbols=symbols) for word, symbols in zip(row, one_disc.across(pieces))]


def paragraph_numbers() -> list[int]:
    """For every line of the pages, in their order, the number of its paragraph (counted through all the pages)."""
    out = []
    number = 0
    for name in PAGES:
        for page in sources.page(name):
            for paragraph in page.paragraphs:
                out += [number] * len(paragraph)
                number += 1
    return out


def planted(lines: one_disc.Lines, kinds: np.ndarray, turns: np.ndarray, pair: np.ndarray, rng: np.random.Generator) -> tuple[one_disc.Lines, list[int]]:
    """Held-out Latin written by the rule: the turns of the text at every place, the row a letter reads after the letter before it (pair_of). The lines and the letters."""
    letters = [x for word in decrypt.latin_words(one_disc.symbols_in(lines) + 400) for x in word]
    homophones = {int(kind): disc_reader.symbols_of_moves(np.flatnonzero(kinds == kind), rng) for kind in np.unique(kinds)}
    out, at = [], 0
    for number, line in enumerate(lines):
        row, before, place = [], 0, 0
        for word in line:
            symbols = []
            for symbol in word:
                read = (pair[before, letters[at]] + turns[number, place]) % PLACES
                symbols.append(int(rng.choice(homophones[int(kinds[symbol])][read])))
                before = letters[at]
                at += 1
                place += 1
            row.append(tuple(symbols))
        out.append(row)
    return out, letters[:at]


def fitted(
    symbols: np.ndarray,
    there: np.ndarray,
    turns: np.ndarray,
    kinds: np.ndarray,
    uni: np.ndarray,
    transition: np.ndarray,
    pair: np.ndarray,
    rng: np.random.Generator,
    restarts: int = RESTARTS,
    rows: np.ndarray | None = None,
) -> tuple[float, np.ndarray]:
    """
    EM from random starts under given turns: the best log2 likelihood a symbol and its table [place][symbol].
    `rows` [turn][place] says which row of the table a place reads under a turn (none: the turns of the wheel).
    """
    total = int(there.sum())
    count = len(kinds)
    rows = (np.arange(PLACES)[None, :] + np.arange(PLACES)[:, None]) % PLACES if rows is None else rows
    best_value, best_table = -np.inf, None
    for _ in range(restarts):
        table = disc_reader.by_kind(rng.dirichlet(np.ones(count), PLACES), kinds)
        value = -np.inf
        for _ in range(ROUNDS):
            likelihood, posterior = read(symbols, there, turns, table, uni, transition, pair, rows)
            counts = np.full((PLACES, count), 1e-3)
            np.add.at(counts, (rows[turns[there]], symbols[there][:, None]), posterior[there])
            table = disc_reader.by_kind(counts, kinds)
            settled = likelihood - value < 1e-4 * total
            value = likelihood
            if settled:
                break
        if value > best_value:
            best_value, best_table = value, table
    return best_value / total, best_table


def read(
    symbols: np.ndarray, there: np.ndarray, turns: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, pair: np.ndarray, rows: np.ndarray
) -> tuple[float, np.ndarray]:
    """
    Forward and backward over all the lines at once: the log2 likelihood, and for every symbol the shares
    [line][place in the line][place] of the row it reads before its turn (`pair` [letter before][letter], pair_of;
    the first letter of a line has none before it and reads its own row).
    """
    lines, longest = symbols.shape
    autokey = bool((pair != pair[0]).any())
    alone = table[rows[turns][:, :, :], symbols[:, :, None]]
    first = uni[None, :] * alone[:, 0]
    scale = np.ones((longest, lines))
    forward = np.empty((longest, lines, PLACES))
    scale[0] = first.sum(1)
    forward[0] = first / scale[0][:, None]
    if autokey:
        step = transition[None, None] * table[rows[turns][:, :, pair], symbols[:, :, None, None]]
    else:
        step = transition[None, None] * alone[:, :, None, :]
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
    folded = np.eye(PLACES)[pair.ravel()]
    start = forward[0] * backward[0]
    posterior[:, 0] = start / start.sum(1, keepdims=True)
    for at in range(1, longest):
        if autokey:
            joint = forward[at - 1][:, :, None] * step[:, at] * backward[at][:, None, :]
            joint /= joint.sum((1, 2), keepdims=True)
            posterior[:, at] = joint.reshape(lines, -1) @ folded
        else:
            here = forward[at] * backward[at]
            posterior[:, at] = here / here.sum(1, keepdims=True)
    return float(np.log2(scale).sum()), posterior


def given_back(
    lines: one_disc.Lines, turns: np.ndarray, table: np.ndarray, uni: np.ndarray, transition: np.ndarray, pair: np.ndarray, letters: list[int]
) -> float:
    """The share of the true letters the best paths of the lines give back under the rule."""
    at = right = 0
    tiny = 1e-300
    places = np.arange(PLACES)
    for number, line in enumerate(lines):
        row = one_disc.symbols_of_line(line)
        score = np.log2(uni * table[(places + turns[number, 0]) % PLACES, row[0]] + tiny)
        back = []
        for place, symbol in enumerate(row[1:], 1):
            through = score[:, None] + np.log2(transition * table[(pair + turns[number, place]) % PLACES, symbol] + tiny)
            back.append(through.argmax(0))
            score = through.max(0)
        path = [int(score.argmax())]
        for pointer in reversed(back):
            path.insert(0, int(pointer[path[0]]))
        right += sum(one == other for one, other in zip(path, letters[at : at + len(path)]))
        at += len(path)
    return right / at


def describe_confirmed(name: str, draws: int) -> str:
    """A piece against the words of every line in another order and against dealt rows of the table (module, Confirm)."""
    scheme, hidden, rule = name.split(" ")
    piece = Piece(scheme, int(hidden), rule)
    words = written(scheme)
    uni, transition = one_disc.language_chain("latin")
    rng = streams.np_rng(SEED, JOB, "confirm", piece.key)
    dice = streams.rng(SEED, JOB, "confirm", piece.key)
    lines, kinds = numbered(words)
    symbols, there = one_disc.padded(lines)
    turns = turns_of(words, rule)
    own = fitted(symbols, there, turns, kinds, uni, transition, pair_of(piece.hidden), rng)[0]
    still = fitted(symbols, there, np.zeros_like(turns), kinds, uni, transition, pair_of(piece.hidden), rng)[0]
    shuffled, dealt = [], []
    for _ in range(draws):
        mixed = [dice.sample(line, len(line)) for line in words]
        mixed_lines, _ = numbered(mixed)
        shuffled.append(fitted(one_disc.padded(mixed_lines)[0], there, turns_of(mixed, rule), kinds, uni, transition, pair_of(piece.hidden), rng)[0])
        rows = np.array([np.arange(PLACES), *[rng.permutation(PLACES) for _ in range(PLACES - 1)]])
        dealt.append(fitted(symbols, there, turns, kinds, uni, transition, pair_of(piece.hidden), rng, rows=rows)[0])
    return (
        f"{name}: {own:.4f} bits a symbol; no turn {still:.4f} ({own - still:+.4f}); the words of a line shuffled {np.mean(shuffled):.4f} "
        f"({own - np.mean(shuffled):+.4f}); the rows dealt for a turn {np.mean(dealt):.4f} ({own - np.mean(dealt):+.4f})"
    )


def describe_summary(files: list[Path]) -> str:
    """
    The pieces of finished jobs (module, Read).

    Raises:
        ValueError: The checkpoints are of more than one registration.
    """
    found: dict[str, dict] = {}
    registrations = set()
    unfinished = 0
    for path in files:
        record = json.loads(path.read_bytes())
        registrations.add(record["registration"])
        unfinished += not record["finished"]
        found.update(record["pieces"])
    if len(registrations) > 1:
        raise ValueError(f"checkpoints of {len(registrations)} registrations")

    judged_pieces = {name: piece for name, piece in found.items() if piece["back"] >= BACK}
    out = [
        f"{JOB} {FORMAT}: {len(found)} pieces of {len(pieces())} in {len(files)} checkpoints, {unfinished} unfinished; the planted Latin came back (>= {BACK}) in {len(judged_pieces)}"
    ]
    families: dict[tuple[str, str, str], dict[int, float]] = collections.defaultdict(dict)
    plain: dict[tuple[str, str], float] = {}
    for name, piece in judged_pieces.items():
        scheme, hidden, rule = name.split(" ")
        if rule == NO_RULE:
            plain[(scheme, hidden)] = piece["text"]
            continue

        head, _, times = rule.rpartition(".")
        families[(scheme, hidden, head)][int(times)] = piece["text"]

    peaks = []
    for (scheme, hidden, head), values in families.items():
        if len(values) < 4:
            continue

        best = max(values, key=values.get)
        others = np.array([value for times, value in values.items() if times != best])
        spread = float(np.median(np.abs(others - np.median(others)))) * 1.4826 + 1e-4
        base = plain.get((scheme, hidden))
        above = values[best] - base if base is not None else float("nan")
        peaks.append(
            (
                (values[best] - float(np.median(others))) / spread,
                values[best] - float(np.median(others)),
                above,
                f"{scheme} {hidden} {head}.{best}",
                len(values),
            )
        )

    out.append("\none number of times against the others of its rule (a turned wheel: a sharp peak; sorting: none)")
    out.append("  piece                                    peak    in spreads   above no rule   of")
    for spreads, peak, above, name, count in sorted(peaks, key=lambda row: -row[1])[:SHOWN]:
        out.append(f"  {name:38s} {peak:+.4f}   {spreads:+7.1f}      {above:+.4f}       {count}")
    out.append("\nthe rules by their likelihood above no rule of the same scheme and hidden multiplier")
    gains = []
    for name, piece in judged_pieces.items():
        scheme, hidden, rule = name.split(" ")
        if rule != NO_RULE and (scheme, hidden) in plain:
            gains.append((piece["text"] - plain[(scheme, hidden)], name, piece["back"]))
    for gain, name, back in sorted(gains, reverse=True)[:SHOWN]:
        out.append(f"  {name:38s} {gain:+.4f}   back {back:.3f}")
    return "\n".join(out)


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (one_disc, disc_reader)) + Path(__file__).read_bytes()
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


def load(path: Path | None, reg: str, name: str | None) -> dict | None:
    if path is not None and name is not None:
        job.pull_checkpoint(path)
    if path is None or not path.exists():
        return None

    record = json.loads(path.read_bytes())
    if record.get("registration") != reg:
        print(f"{path}: registration {str(record.get('registration'))[:12]}, not {reg[:12]}: starts afresh", file=sys.stderr, flush=True)
        return None
    return record


@dataclass(frozen=True)
class Piece:
    """A scheme of symbols, the hidden multiplier on the letter before, and the rule of the turns."""

    scheme: str
    hidden: int
    rule: str

    @property
    def key(self) -> str:
        return f"{self.scheme} {self.hidden} {self.rule}"


@dataclass(frozen=True)
class Word:
    """A word of the text: its symbols under the scheme, its units of ten places, its signs in a row, its page, the number of its paragraph."""

    symbols: tuple[one_disc.Symbol, ...] | tuple[int, ...]
    units: tuple[Unit, ...]
    signs: str
    page: str
    paragraph: int = 0


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
