"""
The autokey on the plain place before, read with the order of the alphabet on the row GIVEN. A hidden chain of
places (a language over the classes a hypothesis lays on the row of 17), a symbol of the text drawn from a table
[row][symbol] at

    row = place - k * place before (mod 17); the first symbol of a line at row = place,

the table learnt by EM over the exact forward and backward sums, from random starts, the best start kept. The inner
loop of autokey_orders.py, which proposes the orders.

RemoteFox, 10 Nov 2026: "co když prostě nastavíš něco (budu říkat zobáček …) na písmeno co chceš zašifrovat" and
"nastavím disk na poslední písmeno předchozího slova, nebo tak něco"; 19 Nov: "nevim proc proste neudelame
bruteforce pres vsechny stavy … pak bruteforce po autoklicich na X ruznych variant"; 20 Nov, the battery: "tohle
zapis do skillu jakoze se ma pouzivat pokazdy kdyz zkousime neco bruteforcovat".

Search    EM over the table, all the lines and all the starts of a batch at once (a line is a stretch of the chain).
          Searched from a random order the autokey is not found (the wheel agent's probes of 23 Nov,
          workbench/b0/2026-11-23_autokey/: six searches, 0 of about 50 starts); with the order given the starts fall
          into two levels apart, the level of the truth and one about 0.45 bits a symbol below it.
Starts    so many that one of them reaches the level of the truth with a chance of at least 0.95, from the share of
          starts that reach it on planted Latin of the size (`starts_for`, SHARE_OF_STARTS; measured with `rates`,
          data/results/2026-11-23_autokey_orders/rates_*_run.txt, the lower of the cuts core and front): four pages
          7 of 96 (40 starts), eight pages 13 of 48 (10), ZL A and B 20 of 22 (2). The cut `across` (68 symbols):
          no start of 24 on the eight pages reaches the truth, so it is not read.
Found     without the truth: the best start against the best of NULL_STARTS starts on the same text with the words
          of every line in another order (the chain broken at every word), at least MARGIN bits a symbol above it;
          beside it the best against the median of the starts, and how many starts reached the best level.
Battery   the places of the best start (the argmax of their posteriors) as a box.battery.decrypt.Reading, a section
          a line, through decrypt.measure with the null `words` (untwist.judged_by_battery): its tests against their
          nulls and the Latin its solver reads.
Assumed   by the agent: the chain starts afresh at every line (row = place for the first symbol); one table for the
          whole text; the language a bigram; the null and the margin.

Run from data/ (the control: Latin on the row in its order, written by the autokey, read back):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_reader.py control --text eight --cut core --k 5 --battery
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_reader.py rates --text four --cut core --seeds 6 --starts 32
"""

from __future__ import annotations

import sys
import math
import time
import argparse
import functools
from dataclasses import dataclass

import numpy as np

from box import sources
from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import disc_reader
from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc

PLACES = sweep.PLACES
ROUNDS = 150
TOLERANCE = 1e-5
SMOOTHING = 1e-3
NULL_STARTS = 2
MARGIN = 0.15
SAME_LEVEL = 0.02
SURE = 0.95
MEMORY = 300_000_000
TEXTS = ("four", "eight", "zl_a", "zl_b")
CUTS = ("core", "front", "across")
SHARE_OF_STARTS = {"four": 7 / 96, "eight": 13 / 48, "zl_a": 20 / 22, "zl_b": 20 / 22}
READ = 300


def main() -> None:
    args = parse_args()
    if args.command == "rates":
        for line in described_rates(args):
            print(line, flush=True)
        return
    print(describe_control(args))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    control = commands.add_parser(
        "control", help="Latin on the row in its order written by the autokey, read back with the order given"
    )
    rates = commands.add_parser("rates", help="the share of starts reaching the level of the truth on planted Latin")
    for command in (control, rates):
        command.add_argument("--text", default="eight", choices=TEXTS)
        command.add_argument("--cut", default="core", choices=CUTS)
        command.add_argument("--k", type=int, default=5)
    control.add_argument("--starts", type=int, default=0, help="0: as many as starts_for gives")
    control.add_argument("--battery", action="store_true")
    rates.add_argument("--seeds", type=int, default=4)
    rates.add_argument("--starts", type=int, default=32)
    return parser.parse_args()


def describe_control(args: argparse.Namespace) -> str:
    lines, kinds = text_of(args.text, args.cut)
    rng = streams.np_rng(SEED, "autokey_reader", "control", args.text, args.cut, args.k)
    places = latin17_places(sum(len(word) for line in lines for word in line))
    plant = planted(lines, kinds, places, args.k, rng)
    uni, chain = latin17_language()
    started = time.time()
    found = judged(
        plant, len(kinds), args.k, uni, chain, args.starts or starts_for(args.text), rng, battery=args.battery
    )
    back = float((np.concatenate(flat(found.places, plant)) == places).mean())
    out = [
        sources.banner(*[sources.page(name) for name in pages_of(args.text)]),
        f"{args.text} {args.cut}, k {args.k}: {found.symbols} symbols of {len(kinds)}; Latin on the row in its order (latin17)",
        (
            f"  starts {found.starts}; best {found.best:.4f}, the null {found.null:.4f}; above the null {found.above_null:+.4f}, "
            f"above the median start {found.above_starts:+.4f}, at the best level {found.at_best}; found {found.found}; "
            f"letters back {back:.3f}; {time.time() - started:.0f} s"
        ),
    ]
    if found.battery is not None:
        out.append(f"  the battery: {found.battery['battery']}")
        out.append(f"  it reads: {found.battery['latin'][:160]}")
    return "\n".join(out)


def described_rates(args: argparse.Namespace):
    """Per planted seed: how many starts reach the level of the true table (within SAME_LEVEL bits a symbol of it, or above)."""
    lines, kinds = text_of(args.text, args.cut)
    uni, chain = latin17_language()
    size = sum(len(word) for line in lines for word in line)
    yield f"{args.text} {args.cut}, k {args.k}: {size} symbols of {len(kinds)}; {args.starts} starts a seed"
    reached = 0
    for seed in range(args.seeds):
        rng = streams.np_rng(SEED, "autokey_reader", "rates", args.text, args.cut, args.k, seed)
        places = latin17_places(size)
        plant = planted(lines, kinds, places, args.k, rng)
        text = Text.of(plant)
        truth = true_table(plant, places, len(kinds), args.k)
        level = forward_backward(text, truth[None], rows_of(args.k), uni, chain)[0][0] / size
        started = time.time()
        values = learnt(text, len(kinds), rows_of(args.k), uni, chain, args.starts, rng).values
        hits = int((values >= level - SAME_LEVEL).sum())
        reached += hits
        yield f"  seed {seed}: the true table {level:.4f}; {hits} of {args.starts} starts at its level; best {values.max():.4f}, median {np.median(values):.4f}; {time.time() - started:.0f} s"
    share = reached / (args.seeds * args.starts)
    yield f"share {reached}/{args.seeds * args.starts} = {share:.3f}: {starts_needed(share)} starts for a chance of {SURE}"


def starts_for(text: str) -> int:
    return starts_needed(SHARE_OF_STARTS[text])


def starts_needed(share: float, sure: float = SURE) -> int:
    """
    The starts that reach a level at least once with the chance `sure`, when a start reaches it with `share`.

    Raises:
        ValueError: No start reaches it.
    """
    if share <= 0.0:
        raise ValueError("no start reached the level of the truth: no number of starts is enough")
    if share >= 1.0:
        return 1
    return math.ceil(math.log(1 - sure) / math.log(1 - share))


@functools.cache
def text_of(name: str, cut: str) -> tuple[one_disc.Lines, np.ndarray]:
    """
    A text of the family as lines of words of numbered symbols, and the kind of every symbol. `eight`: the eight
    pages of state_sweep (his readings where he read the page, ZL elsewhere); `four`: of them his four pages
    (sources.read_pages); `zl_a`, `zl_b`: the pages ZL gives the language A or B, read by move_reader.manuscript.

    Raises:
        ValueError: The cut `across` on a text other than the eight pages or the four.
    """
    if name in ("eight", "four"):
        words = sweep.written(cut)
        if name == "four":
            words = [line for line in words if line[0].page in sources.read_pages()]
        return sweep.numbered(words)
    if cut == one_disc.ACROSS:
        raise ValueError(f"the cut {cut!r} is built on the eight pages only (its rare symbols merged there)")

    lines = [line for line in one_disc.manuscript(pages_of(name), cut) if len(line) > 1]
    numbered, count, number = one_disc.numbered(lines)
    return numbered, disc_reader.kinds_of(number, count)


def pages_of(name: str) -> list[str]:
    if name == "eight":
        return list(sweep.PAGES)
    if name == "four":
        return list(sources.read_pages())
    return [page.name for page in sources.pages(reading="zl", language=name[-1].upper())]


def latin17_places(count: int) -> np.ndarray:
    """Held-out Latin (untwist.letters_of) in the 17 classes of latin17, a class on the place of its number."""
    return untwist.letters_of("latin", count)


@functools.cache
def latin17_language() -> tuple[np.ndarray, np.ndarray]:
    """The battery's Latin over the 17 classes of latin17, a class on the place of its number: the first place of a line, a place after a place."""
    language = untwist.language_of("latin")
    return places_language(np.exp2(language.uni), np.exp2(language.pairs), np.arange(PLACES))


def places_language(uni: np.ndarray, pairs: np.ndarray, places: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    A language over classes laid on the row: class c at place places[c]. The probability of the first place of a
    line [17] and of a place after a place [17, 17]; a place no class lies on has none (its row of the chain uniform,
    never reached).
    """
    first = np.zeros(PLACES)
    first[places] = uni / uni.sum()
    chain = np.full((PLACES, PLACES), 0.0)
    chain[np.ix_(places, places)] = pairs / pairs.sum(1, keepdims=True)
    empty = np.setdiff1d(np.arange(PLACES), places)
    chain[np.ix_(empty, places)] = 1.0 / len(places)
    return first, chain


def rows_of(k: int) -> np.ndarray:
    """[place before][place] the row of the table a symbol is drawn from."""
    return (np.arange(PLACES)[None, :] - k * np.arange(PLACES)[:, None]) % PLACES


def planted(
    lines: one_disc.Lines, kinds: np.ndarray, places: np.ndarray, k: int, rng: np.random.Generator
) -> one_disc.Lines:
    """
    A plain text written by the autokey in the shape of the text: `places` (the place of every plain letter, as
    many as the text has symbols) at row = place - k * place before (the first of a line at row = place), at every
    symbol of the text a symbol of the same kind standing on that row (its kind's symbols dealt to the rows,
    disc_reader.symbols_of_moves). No filler, no slips.
    """
    homophones = {
        int(kind): disc_reader.symbols_of_moves(np.flatnonzero(kinds == kind), rng) for kind in np.unique(kinds)
    }
    out, at = [], 0
    for line in lines:
        row, before = [], 0
        for word in line:
            written = []
            for symbol in word:
                place = int(places[at])
                written.append(int(rng.choice(homophones[int(kinds[symbol])][(place - k * before) % PLACES])))
                before = place
                at += 1
            row.append(tuple(written))
        out.append(row)
    return out


def true_table(lines: one_disc.Lines, places: np.ndarray, count: int, k: int) -> np.ndarray:
    """The table a planted text was written with, read off it: [row][symbol] the share of the symbol's places on that row."""
    table = np.full((PLACES, count), 1e-6)
    before = np.roll(places, 1)
    starts = np.concatenate([[0], np.cumsum([sum(len(word) for word in line) for line in lines])[:-1]])
    before[starts] = 0
    np.add.at(table, ((places - k * before) % PLACES, np.concatenate(flat_symbols(lines))), 1.0)
    return table / table.sum(1, keepdims=True)


def flat_symbols(lines: one_disc.Lines) -> list[np.ndarray]:
    return [np.array([symbol for word in line for symbol in word], dtype=np.int64) for line in lines]


def shuffled(lines: one_disc.Lines, rng: np.random.Generator) -> one_disc.Lines:
    """The words of every line in another order."""
    return [[line[one] for one in rng.permutation(len(line))] for line in lines]


def judged(
    lines: one_disc.Lines,
    count: int,
    k: int,
    uni: np.ndarray,
    chain: np.ndarray,
    starts: int,
    rng: np.random.Generator,
    battery: bool = False,
) -> Judged:
    """A text read with the order given (module, Search, Found); `battery`: its places through the battery of tests."""
    text = Text.of(lines)
    rows = rows_of(k)
    own = learnt(text, count, rows, uni, chain, starts, rng)
    null = learnt(Text.of(shuffled(lines, rng)), count, rows, uni, chain, NULL_STARTS, rng)
    best, held = float(own.values.max()), float(null.values.max())
    places = own.places
    out = Judged(
        symbols=text.size,
        starts=starts,
        best=best,
        null=held,
        values=own.values,
        above_null=best - held,
        above_starts=best - float(np.median(own.values)),
        at_best=int((own.values >= best - SAME_LEVEL).sum()),
        places=places,
        battery=None,
    )
    if battery:
        out.battery = untwist.judged_by_battery(sections_of(places, lines), seed=0)
    return out


def sections_of(places: np.ndarray, lines: one_disc.Lines) -> untwist.Sections:
    """Places [line][position] as the battery takes them: a section a line, a word the places of its symbols."""
    out = []
    for at, line in enumerate(lines):
        read = iter(places[at].tolist())
        out.append([tuple(next(read) for _ in word) for word in line])
    return out


def flat(places: np.ndarray, lines: one_disc.Lines) -> list[np.ndarray]:
    """Places [line][position] as one array a line, without the padding."""
    return [places[at, : sum(len(word) for word in line)] for at, line in enumerate(lines)]


def learnt(
    text: Text, count: int, rows: np.ndarray, uni: np.ndarray, chain: np.ndarray, starts: int, rng: np.random.Generator
) -> Learnt:
    """EM from `starts` random tables, in batches the memory allows: the log2 likelihood a symbol of every start, the best table, the places it reads."""
    batch = max(1, min(starts, MEMORY // (3 * 8 * text.symbols.size * PLACES)))
    values, best, best_value = [], None, -np.inf
    for first in range(0, starts, batch):
        tables = rng.dirichlet(np.ones(count), (min(batch, starts - first), PLACES))
        tables, value = em(text, tables, rows, uni, chain)
        values += (value / text.size).tolist()
        if value.max() > best_value:
            best_value, best = float(value.max()), tables[int(value.argmax())]
    posterior = forward_backward(text, best[None], rows, uni, chain, posterior=True)[2][0]
    return Learnt(np.array(values), best, posterior.argmax(-1))


def em(
    text: Text, tables: np.ndarray, rows: np.ndarray, uni: np.ndarray, chain: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Rounds of EM on a batch of tables [start][row][symbol], a start left once it rises by less than TOLERANCE bits a symbol; the tables and their log2 likelihoods."""
    tables = tables.copy()
    values = np.full(len(tables), -np.inf)
    going = np.arange(len(tables))
    for _ in range(ROUNDS):
        value, counts, _ = forward_backward(text, tables[going], rows, uni, chain)
        risen = value - values[going]
        values[going] = value
        tables[going] = (counts + SMOOTHING) / (counts + SMOOTHING).sum(2, keepdims=True)
        going = going[risen >= TOLERANCE * text.size]
        if not len(going):
            break
    return tables, values


def forward_backward(
    text: Text, tables: np.ndarray, rows: np.ndarray, uni: np.ndarray, chain: np.ndarray, posterior: bool = False
) -> tuple[np.ndarray, np.ndarray, np.ndarray | None]:
    """
    The scaled forward and backward sums over a batch of tables [start][row][symbol], all lines at once. Per start
    the log2 likelihood, the expected counts [start][row][symbol], and with `posterior` the posteriors of the places
    [start][line][position][place].
    """
    batch = len(tables)
    lines, length = text.symbols.shape
    by_symbol = np.ascontiguousarray(tables.transpose(0, 2, 1), dtype=np.float32)
    chain = chain.astype(np.float32)
    to_row = np.eye(PLACES, dtype=np.float32)[rows.ravel()]
    alpha = np.zeros((batch, lines, length, PLACES), dtype=np.float32)
    scale = np.ones((batch, lines, length))
    first = uni.astype(np.float32)[None, None, :] * by_symbol[:, text.symbols[:, 0]]
    scale[:, :, 0] = first.sum(2)
    alpha[:, :, 0] = first / scale[:, :, 0, None]
    for at in range(1, length):
        step = steps(by_symbol, rows, chain, text.symbols[:, at])
        here = (alpha[:, :, at - 1, None, :] @ step)[:, :, 0]
        on = text.mask[:, at]
        sums = np.where(on[None, :], here.sum(2), 1.0)
        scale[:, :, at] = sums
        alpha[:, :, at] = np.where(on[None, :, None], here / sums[:, :, None], alpha[:, :, at - 1])

    by_row = np.zeros((batch, lines, length, PLACES), dtype=np.float32)
    after = np.ones((batch, lines, PLACES), dtype=np.float32)
    posteriors = np.zeros_like(alpha) if posterior else None
    for at in range(length - 1, 0, -1):
        on = text.mask[:, at]
        if posterior:
            posteriors[:, :, at] = alpha[:, :, at] * after
        step = steps(by_symbol, rows, chain, text.symbols[:, at])
        scaled = (after / scale[:, :, at, None]).astype(np.float32)
        pairs = alpha[:, :, at - 1, :, None] * step * scaled[:, :, None, :]
        by_row[:, :, at] = (pairs.reshape(batch, lines, PLACES * PLACES) @ to_row) * on[None, :, None]
        after = np.where(on[None, :, None], (step @ scaled[..., None])[..., 0], np.float32(1.0))
    by_row[:, :, 0] = alpha[:, :, 0] * after
    if posterior:
        posteriors[:, :, 0] = by_row[:, :, 0]

    counts = np.zeros(tables.shape)
    gathered = np.add.reduceat(by_row[:, text.mask][:, text.order].astype(np.float64), text.bounds, axis=1)
    counts[:, :, text.present] = np.moveaxis(gathered, 1, 2)
    return np.log2(scale).sum((1, 2)), counts, posteriors


def steps(by_symbol: np.ndarray, rows: np.ndarray, chain: np.ndarray, symbols: np.ndarray) -> np.ndarray:
    """[start][line][place before][place] the chance of the place after the place before, times the symbol's under its row."""
    return by_symbol[:, symbols][:, :, rows] * chain


@dataclass(frozen=True, eq=False)
class Text:
    """A text as the reader takes it: [line][position] its symbols (padded with 0) and where they stand, grouped by symbol for the counts."""

    symbols: np.ndarray
    mask: np.ndarray

    @classmethod
    def of(cls, lines: one_disc.Lines) -> Text:
        rows = flat_symbols(lines)
        length = max(len(row) for row in rows)
        symbols = np.zeros((len(rows), length), dtype=np.int64)
        mask = np.zeros((len(rows), length), dtype=bool)
        for at, row in enumerate(rows):
            symbols[at, : len(row)] = row
            mask[at, : len(row)] = True
        return cls(symbols, mask)

    @functools.cached_property
    def size(self) -> int:
        return int(self.mask.sum())

    @functools.cached_property
    def order(self) -> np.ndarray:
        return np.argsort(self.symbols[self.mask], kind="stable")

    @functools.cached_property
    def present(self) -> np.ndarray:
        return np.unique(self.symbols[self.mask])

    @functools.cached_property
    def bounds(self) -> np.ndarray:
        ordered = self.symbols[self.mask][self.order]
        return np.flatnonzero(np.concatenate([[True], ordered[1:] != ordered[:-1]]))


@dataclass(frozen=True, eq=False)
class Learnt:
    """What EM found: the log2 likelihood a symbol of every start, the best table, the places it reads [line][position]."""

    values: np.ndarray
    table: np.ndarray
    places: np.ndarray


@dataclass(eq=False)
class Judged:
    """A text read with the order given (module, Found): bits a symbol, the null, the gaps, the places, the battery."""

    symbols: int
    starts: int
    best: float
    null: float
    values: np.ndarray
    above_null: float
    above_starts: float
    at_best: int
    places: np.ndarray
    battery: dict | None

    @property
    def found(self) -> bool:
        return self.above_null >= MARGIN


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
