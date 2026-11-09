"""
The world of the geometric read-back (wave 1, geo_readback): the wheel as a table of 68 positions and 17 places
(WheelTable, PieceTable), pages of the manuscript in units (Page), the machines that write a plain text through the
wheel (Batch, Member, Machine; BATCHES, MEMBERS, MACHINES), the text they make with slips and foreign units
(make_text, forward, word_move), the reader that decodes a page back under every machine (Reader, decode, measure)
and its report (reading_report, top_table), the null draws (null_draw) and the language models the reader scores with.

Taken verbatim from geo_readback.py (wave 1) in phase 1b of the refactor; the wheel's discs by angle are box.wheel.
"""

from __future__ import annotations

import math
import time
import base64
import random
import functools
import itertools
import numpy as np
import self_citation
from dataclasses import field
from collections import Counter
from dataclasses import dataclass

from box import control
from box import sources
from box.sources import f66r
from box.plaintext.latin17 import fold
from box.report.legacy import Progress
from box.plaintext.latin17 import NPLACE
from box.plaintext.latin17 import LETTERS17
from box.sources import wheel as wheel_data
from box.plaintext.latin17 import LatinModel
from box.plaintext.latin17 import PLANT_TEXT
from box.plaintext.latin17 import letters_back
from box.score.search_result import SearchResult

NPOS = 68
CLICK = 360 / NPOS
ERR = 0.04
FOREIGN = 0.1
FOREIGN_SECOND = 0.5
SEED = 2610
FOREIGN_SPAN = 3
WRITABLE = frozenset("oldrkmfptyes")
UNIT_FLOOR = 1e-4
LANG_LETTERS = 300_000
LANG_MIN_LETTERS = 20_000
LANG_CHARACTERS = 3_000_000
LANG_TOP = 10
READ_TOP = 20
UNITS_IN = ("letter", "verbose")
READINGS = ("legacy", "all")
BENCH_SHARE = 0.5
BENCH_SIGNS = (frozenset("ktpf") if sources.CANON.bench == "split" else frozenset()) | (frozenset(sources.CANON.sh_letters) if sources.CANON.sh_bench else frozenset())
SHAPES = ("thread", "ruler", "beak")
PIECES = ("whole", "before", "after", "glyph")
STEPS = (
    "none",
    "one",
    "quarter",
    "running",
    "letter",
    "length",
    "wordlast",
    "cipherlast",
    "cipherclass",
)
WORD_STEPS = ("length", "wordlast", "cipherlast", "cipherclass")
AGENT_STEPS = ("letter", "length", "wordlast", "cipherlast", "cipherclass")
STEP_CLASS = frozenset("olrkt")
SETTINGS = ("line", "block")
RULES = ("place", "ring4", "order")
LONE = ("next", "reset")
DISCS = {"12|34": 1, "1|2|34": -1}
DIRECTIONS = (1, -1)
FAMILIES = ("signs", "wheel", "lines")
TEXTS = ("plant", "plantF5", "plant2", "timm", "manuscript")


def encode(values: np.ndarray) -> str:
    return base64.b64encode(values.astype(np.float32).tobytes()).decode()


def decode_array(text: str) -> np.ndarray:
    return np.frombuffer(base64.b64decode(text), dtype=np.float32).astype(np.float64)


@dataclass(frozen=True)
class Batch:
    """What decides the reading tables and the dynamic program: the machines of a batch differ in the key only."""

    unit: str
    shape: str
    piece: str
    step: str


@dataclass(frozen=True)
class Member:
    discs: str
    setting: str
    rule: str
    lone: str
    direction: int

    @property
    def sense(self) -> int:
        return DISCS[self.discs]


@dataclass(frozen=True)
class Machine:
    batch: Batch
    member: Member

    def describe(self) -> str:
        b, m = self.batch, self.member
        step = f"{b.step} (agent)" if b.step in AGENT_STEPS else b.step
        return f"{b.unit} {b.shape} {b.piece} step {step} | {m.setting} {m.rule} lone {m.lone} {m.discs} {'cw' if m.direction == 1 else 'ccw'}"


BATCHES = tuple(
    Batch(*values) for values in itertools.product(UNITS_IN, SHAPES, PIECES, STEPS)
)
MEMBERS = tuple(
    Member(*values)
    for values in itertools.product(DISCS, SETTINGS, RULES, LONE, DIRECTIONS)
)
HALF = len(MEMBERS) // 2
MACHINES = tuple(Machine(b, m) for b in BATCHES for m in MEMBERS)


@dataclass
class World:
    """What every search shares: the Latin model, the book's units, the real wheel, the book."""

    lm: LatinModel
    units: UnitModel
    real: WheelTable
    book: control.Book

    @classmethod
    def build(cls) -> World:
        rng = random.Random(SEED)
        book = control.Book.of(control.hands(which=("1", "2", "3")), rng)
        return cls(
            LatinModel.trained(PLANT_TEXT), UnitModel.of(book), WheelTable.real(), book
        )


@dataclass(frozen=True)
class Truth:
    machine: Machine
    plain: list[tuple[int, ...]]


def make_text(name: str, page: Page, world: World) -> tuple[Page, Truth | None]:
    """
    f66r, Timm on its lines and signs, or a plant in the manuscript's shape on its lines under its own column of
    signs: the plain text runs across the words, every cipher word is cut where it reaches the length in units
    of f66r's word in its place (the letter unit; verbose writes a word a letter anyway).

    Raises:
        ValueError: An unknown text.
    """
    if name == "manuscript":
        return page, None
    if name == "timm":
        return page.with_lines(timm_lines(page, random.Random(SEED + 101))), None
    if name not in ("plant", "plantF5", "plant2"):
        raise ValueError(f"unknown text {name!r}")

    rng = random.Random(SEED + TEXTS.index(name))
    if name == "plant2":
        machine = Machine(
            Batch("verbose", "thread", "after", "letter"),
            Member("1|2|34", "line", "ring4", "reset", -1),
        )
        plain = [(letter,) for letter in world.lm.letters_of(PLANT_TEXT, page.size)]
        lengths = None
    else:
        machine = Machine(
            Batch("letter", "thread", "after", "none"),
            Member("12|34", "line", "place", "next", 1),
        )
        plain = [(letter,) for letter in world.lm.letters_of(PLANT_TEXT, 8 * page.size)]
        lengths = [len(Page.canonical(word)) for word in page.words]
    column = page.with_signs([rng.choice(page.row_sign) for _ in page.row_sign])
    spec = control.PlantSpec(
        phi=0.0, errors=ERR, foreign=FOREIGN_SECOND if name == "plantF5" else FOREIGN
    )
    grouped: list[tuple[int, ...]] = []
    written = forward(
        column,
        world.real,
        machine,
        plain,
        lambda word: control.plant.scribe((), word, world.book, spec, rng),
        lengths=lengths,
        grouped=grouped,
    )
    return column.with_lines(laid_out(written, column)), Truth(machine, grouped)


def null_draw(
    family: str, page: Page, real: WheelTable, k: int
) -> tuple[Page, WheelTable]:
    """One draw of a null family (the same draws for every text)."""
    rng = random.Random(SEED + 1000 * (FAMILIES.index(family) + 1) + k)
    if family == "signs":
        return page.with_block_signs_dealt(rng), real
    if family == "wheel":
        return page, real.shuffled(rng, f"null{k}")
    lines = list(page.lines)
    rng.shuffle(lines)
    return page.with_lines(lines), real


def forward(
    page: Page,
    table: WheelTable,
    machine: Machine,
    plain: list[tuple[int, ...]],
    write=lambda word: word,
    pieces_log: list | None = None,
    lengths: list[int] | None = None,
    grouped: list | None = None,
) -> list[tuple[str, ...]]:
    """
    The machine writing plain words (tuples of letters): one cipher word per plain word, a piece per letter (the
    letter unit; verbose: the plain words are single letters). With `lengths` the plain text is one stream (the
    words of `plain` joined) and a cipher word takes letters while the next piece brings it nearer to lengths[t]
    units (the manuscript's shape); `grouped` gets the letters every cipher word took. The piece at the line's
    exact angle; the glyph of ring 4 in front only in verbose.
    """
    b, m = machine.batch, machine.member
    reset, turn, origin = page.events(table, m)
    stream = (
        [letter for word in plain for letter in word] if lengths is not None else []
    )
    at = 0
    out = []
    sigma = 0
    for t in range(len(lengths) if lengths is not None else len(plain)):
        if reset[t] >= 0:
            sigma = int(reset[t])
        sigma = (sigma + int(turn[t])) % NPOS
        word: tuple[int, ...] = ()
        written: tuple[str, ...] = ()
        cut: list[tuple[str, ...]] = []
        letters = iter(plain[t]) if lengths is None else None
        while True:
            letter = next(letters, None) if lengths is None else stream[at]
            if letter is None:
                break
            piece = letter_output(table, b, int(origin[t]), m.direction, letter, sigma)
            if (
                lengths is not None
                and written
                and len(written) + len(piece) - lengths[t] > lengths[t] - len(written)
            ):
                break
            if lengths is not None:
                at += 1
            word += (letter,)
            written += piece
            cut.append(piece)
            sigma = (
                table.run_move(sigma, m.sense)
                if b.step == "running"
                else (sigma + m.sense * step_size(b.step, letter)) % NPOS
            )
            if lengths is not None and len(written) >= lengths[t]:
                break
        out.append(write(written))
        if pieces_log is not None:
            pieces_log.append(cut)
        if grouped is not None:
            grouped.append(word)
        sigma = (
            sigma
            + m.sense
            * word_move(
                b.step,
                out[-1],
                (int(origin[t]) + m.direction * word[-1]) % NPLACE,
                table,
            )
        ) % NPOS
    return out


def letter_output(
    table: WheelTable,
    batch: Batch,
    origin: int,
    direction: int,
    letter: int,
    sigma: int,
) -> tuple[str, ...]:
    """What the scribe writes for one letter with the beak at sigma: the piece on the line (and the ring 4 glyph in verbose)."""
    offset = (origin + direction * letter - sigma) % NPLACE
    psi = float(table.lines(batch.shape)[0][sigma, offset])
    glyph = table.ring4_glyph(psi) if batch.unit == "verbose" else None
    return ((glyph,) if glyph else ()) + table.pieces(batch.piece).pick(psi)


def step_size(step: str, letter: int) -> int:
    """The beak's move after a letter (running: table.run_move); the steps of WORD_STEPS move after the word (word_move)."""
    return {
        "none": 0,
        "one": 1,
        "quarter": NPLACE,
        "running": 0,
        "letter": letter + 1,
    }.get(step, 0)


def word_move(
    step: str, written: tuple[str, ...], last_place: int, table: WheelTable
) -> int:
    """
    The beak's move after a word, driven by the text: length = the units written; wordlast = the place on the row
    of the plain word's last letter; cipherlast = the row place of the cipher word's last unit (0 off the row);
    cipherclass = one place when that unit is one of o l r k t (places 0 1 3 6 10).
    """
    if step == "length":
        return len(written)
    if step == "wordlast":
        return last_place
    if step == "cipherlast":
        return table.place_of(written[-1]) or 0 if written else 0
    if step == "cipherclass":
        return int(bool(written) and written[-1] in STEP_CLASS)
    return 0


@dataclass
class LanguageModels:
    """
    A bigram model over the 17 classes of the row for every period language of box.sources.corpora that keeps at
    least LANG_MIN_LETTERS letters after the fold (scripts without Latin letters fall out); Latin without the
    plants' text. Rows of unigram / bigram are the languages.
    """

    names: list[str]
    unigram: np.ndarray
    bigram: np.ndarray
    _powers: dict = field(default_factory=dict, repr=False)

    @classmethod
    def trained(cls) -> LanguageModels:
        names, unigrams, bigrams = [], [], []
        for language in sources.corpora.languages():
            counts = np.full((NPLACE, NPLACE), 0.5)
            single = np.full(NPLACE, 0.5)
            previous, taken, read = None, 0, 0
            for line in sources.corpora.words(
                language,
                tokenizer="model",
                held_out=PLANT_TEXT if language == "latin" else None,
            ):
                text = "".join(line)
                read += len(text)
                for letter in fold(text):
                    single[letter] += 1
                    if previous is not None:
                        counts[previous, letter] += 1
                    previous = letter
                    taken += 1
                if taken >= LANG_LETTERS or read >= LANG_CHARACTERS:
                    break
            if taken < LANG_MIN_LETTERS:
                continue
            names.append(language)
            unigrams.append(single / single.sum())
            bigrams.append(counts / counts.sum(1, keepdims=True))
        return cls(
            names,
            np.array(unigrams, dtype=np.float32),
            np.array(bigrams, dtype=np.float32),
        )

    def power(self, k: int) -> np.ndarray:
        if k not in self._powers:
            self._powers[k] = np.array(
                [np.linalg.matrix_power(b.astype(np.float64), k) for b in self.bigram],
                dtype=np.float32,
            )
        return self._powers[k]

    def one(self, name: str) -> SimpleModel:
        k = self.names.index(name)
        return SimpleModel(np.log2(self.unigram[k]), np.log2(self.bigram[k]))


@dataclass
class SimpleModel:
    """One language for decode(): log2 unigram and bigram over the 17 classes."""

    unigram: np.ndarray
    bigram: np.ndarray


def language_pass(
    page: Page,
    table: WheelTable,
    machine: Machine,
    models: LanguageModels,
    reader: Reader,
) -> np.ndarray:
    """log2 P(page | machine) / P(page | book units) of one machine under every language at once (rows = languages)."""
    b, m = machine.batch, machine.member
    spans = reader.span_table(page, table, b)
    reset, turn, origin = page.events(table, m)
    rows = len(models.names)
    alpha = np.zeros((rows, NPOS, NPLACE), dtype=np.float32)
    alpha[:, 0, :] = models.unigram
    total = np.zeros(rows)
    beaks = np.arange(NPOS)[:, None]
    lengths = ((1, 1.0),) if b.unit == "verbose" else reader.world.lm.slip_lengths
    for t in range(page.size):
        if reset[t] >= 0:
            mass = alpha.sum(1)
            alpha = np.zeros_like(alpha)
            alpha[:, reset[t]] = mass
        if turn[t]:
            alpha = np.roll(alpha, int(turn[t]), 1)
        places = (int(origin[t]) + m.direction * np.arange(NPLACE)) % NPLACE
        cells = (beaks * NPLACE + (places[None, :] - beaks) % NPLACE).reshape(-1)
        word = spans[page.type_of[t]]
        layers: list[np.ndarray | None] = [alpha] + [None] * (word.size - 1)
        for a in range(word.size):
            if layers[a] is None or a not in word.starts:
                continue
            before = layers[a] @ models.bigram
            for end, weights in word.starts[a]:
                moved = moved_rows(
                    before * weights.reshape(-1)[cells].reshape(NPOS, NPLACE),
                    b.step,
                    m.sense,
                    1,
                    table,
                )
                layers[end] = moved if layers[end] is None else layers[end] + moved
        parts = ended(layers, word.ends, alpha)
        found = parts[0] if len(parts) == 1 else sum(parts[1:], parts[0])
        slip = np.zeros_like(alpha)
        for k, share in lengths:
            letters = alpha @ models.power(k)
            if b.step == "letter" and k > 1:
                slip += share * np.broadcast_to(
                    letters.sum(1, keepdims=True) / NPOS, letters.shape
                )
            else:
                slip += share * moved_rows(letters, b.step, m.sense, k, table)
        mass = found + ERR * slip
        scale = mass.sum((1, 2), dtype=np.float64)
        total += np.log2(scale)
        alpha = (mass / scale[:, None, None]).astype(np.float32)
        if b.step in WORD_STEPS and b.step != "wordlast" and len(parts) > 1:
            alpha = sum(
                np.roll(
                    ((part + end.share * ERR * slip) / scale[:, None, None]).astype(
                        np.float32
                    ),
                    m.sense * word_move(b.step, end.reading, 0, table),
                    1,
                )
                for part, end in zip(parts, word.ends)
            )
        elif b.step in WORD_STEPS:
            written = word.ends[0].reading
            if b.step == "wordlast":
                alpha = np.take_along_axis(
                    alpha,
                    np.broadcast_to(
                        ((beaks - m.sense * places[None, :]) % NPOS)[None], alpha.shape
                    ),
                    1,
                )
            else:
                alpha = np.roll(
                    alpha, m.sense * word_move(b.step, written, 0, table), 1
                )
    return total


def moved_rows(
    mass: np.ndarray, step: str, sense: int, repeat: int, table: WheelTable
) -> np.ndarray:
    """language_pass(): the rows' mass after the beak moves by `repeat` letters of the step, one sense for all rows."""
    if step == "running":
        return (
            mass.transpose(0, 2, 1) @ table.running_matrix(sense, repeat).T
        ).transpose(0, 2, 1)
    move = (
        "letter"
        if step == "letter"
        else {"one": repeat, "quarter": NPLACE * repeat}.get(step, 0)
    )
    if move == 0:
        return mass
    flat = mass.reshape(len(mass), -1)
    return flat.take(source_index(move, sense), axis=1).reshape(mass.shape)


def language_top(
    page: Page,
    table: WheelTable,
    scores: np.ndarray,
    models: LanguageModels,
    reader: Reader,
) -> list[list]:
    """For the LANG_TOP machines with the highest score under Latin: [machine, best language, its score, Latin score]."""
    out = []
    for k in np.argsort(-scores)[:LANG_TOP]:
        values = language_pass(page, table, MACHINES[int(k)], models, reader)
        best = int(values.argmax())
        out.append(
            [
                int(k),
                models.names[best],
                round(float(values[best]), 2),
                round(float(scores[k]), 2),
            ]
        )
    return out


class Reader:
    """Reads pages back with every machine: the span tables per (wheel, shape, piece) and the batched forward pass."""

    def __init__(
        self,
        world: World,
        tol: float,
        progress: Progress,
        foreign: float = FOREIGN,
        readings: str = "legacy",
    ) -> None:
        self.world = world
        self.tol = tol
        self.foreign = foreign
        self.progress = progress
        self.readings = readings
        self._languages: LanguageModels | None = None
        self.ratio: dict[tuple, float] = {}

    @property
    def languages(self) -> LanguageModels:
        if self._languages is None:
            self._languages = LanguageModels.trained()
        return self._languages

    def search(self, page: Page, table: WheelTable, label: str) -> SearchResult:
        scores = np.empty(len(MACHINES))
        read = np.empty(len(MACHINES))
        started = time.time()
        for k, batch in enumerate(BATCHES):
            total, explained = self.run_batch(page, table, batch)
            scores[k * len(MEMBERS) : (k + 1) * len(MEMBERS)] = total
            read[k * len(MEMBERS) : (k + 1) * len(MEMBERS)] = explained.mean(1)
            self.progress.advance(1, label)
        languages = language_top(page, table, scores, self.languages, self)
        return SearchResult(table.name, scores, read, time.time() - started, languages)

    def run_batch(
        self, page: Page, table: WheelTable, batch: Batch
    ) -> tuple[np.ndarray, np.ndarray]:
        """The forward pass of the 48 machines of a batch: log2 likelihood ratio and the words explained."""
        lm = self.world.lm
        spans = self.span_table(page, table, batch)
        keys = KeyArrays.of(page, table)
        size = len(MEMBERS)
        alpha = np.zeros((size, NPOS, NPLACE), dtype=np.float32)
        alpha[:, 0, :] = lm.p_unigram
        total = np.zeros(size)
        explained = np.zeros((size, page.size), dtype=bool)
        for t in range(page.size):
            alpha = keys.apply(alpha, t)
            cells = keys.cells(t)
            word = spans[page.type_of[t]]
            layers: list[np.ndarray | None] = [alpha] + [None] * (word.size - 1)
            for a in range(word.size):
                if layers[a] is None or a not in word.starts:
                    continue
                before = layers[a] @ lm.p_bigram
                for b, weights in word.starts[a]:
                    moved = shifted(
                        before * weights.reshape(-1).take(cells),
                        batch.step,
                        keys.sense,
                        0,
                        table=table,
                    )
                    layers[b] = moved if layers[b] is None else layers[b] + moved
            parts = ended(layers, word.ends, alpha)
            found = parts[0] if len(parts) == 1 else sum(parts[1:], parts[0])
            slip = ERR * self.slip(alpha, batch, keys.sense, word.length, table)
            mass = found + slip
            scale = mass.sum((1, 2), dtype=np.float64)
            total += np.log2(scale)
            explained[:, t] = found.sum((1, 2)) > slip.sum((1, 2))
            if len(parts) == 1 or batch.step not in WORD_STEPS:
                alpha = word_shifted(
                    (mass / scale[:, None, None]).astype(np.float32),
                    batch.step,
                    keys,
                    t,
                    word.ends[0].reading,
                    table,
                )
                continue
            alpha = sum(
                word_shifted(
                    ((part + end.share * slip) / scale[:, None, None]).astype(
                        np.float32
                    ),
                    batch.step,
                    keys,
                    t,
                    end.reading,
                    table,
                )
                for part, end in zip(parts, word.ends)
            )
        return total, explained

    def slip(
        self,
        alpha: np.ndarray,
        batch: Batch,
        sense: np.ndarray,
        units: int,
        table: WheelTable,
    ) -> np.ndarray:
        """A word the scribe slipped on: its letters unknown (1 in verbose, by Latin word lengths else), the beak moved accordingly."""
        lm = self.world.lm
        lengths = ((1, 1.0),) if batch.unit == "verbose" else lm.slip_lengths
        out = np.zeros_like(alpha)
        for k, share in lengths:
            letters = alpha @ lm.power(k)
            if batch.step == "letter" and k > 1:
                out += share * np.broadcast_to(
                    letters.sum(1, keepdims=True) / NPOS, letters.shape
                )
                continue
            out += share * shifted(letters, batch.step, sense, 0, repeat=k, table=table)
        return out

    def span_table(
        self, page: Page, table: WheelTable, batch: Batch
    ) -> list[WordSpans]:
        """For every word type of the page: the spans of its units and, for each, the weight of every cell (beak, offset)."""
        key = (batch.unit, batch.shape, batch.piece, self.tol, self.foreign, self.readings)
        if key not in table.spans:
            table.spans.clear()
            self.ratio.clear()
        known = table.spans.setdefault(key, {})
        cells = table.cells(batch.shape, batch.piece, self.tol)
        for readings in page.types:
            if readings not in known:
                known[readings] = self.word_spans(readings, cells, batch.unit)
        return [known[readings] for readings in page.types]

    def word_spans(self, readings: frozenset, cells: Cells, unit: str) -> WordSpans:
        return word_spans(
            readings, cells, unit, self.readings, self.span_ratio, self.world.units
        )

    def span_ratio(self, span: tuple[str, ...], core: tuple[str, ...]) -> float:
        """P(span | the scribe wrote core with foreign units) / P(span | book units), cached."""
        key = (span, core)
        if key not in self.ratio:
            self.ratio[key] = with_foreign(span, core, self.foreign, self.world.units)
        return self.ratio[key]


def shifted(
    mass: np.ndarray,
    step: str,
    sense: np.ndarray,
    length: int,
    repeat: int = 1,
    table: WheelTable | None = None,
) -> np.ndarray:
    """
    The mass (members, beak, letter) after the beak moves: by the step of every letter in the sense of its discs.
    The members run 12|34 (sense +1) first, 1|2|34 (sense -1) second, half and half. The running key moves the
    beak by the units of the ring 1 item it points at (table.running), `repeat` times.
    """
    if step == "running":
        out = np.empty_like(mass)
        out[:HALF] = (
            mass[:HALF].transpose(0, 2, 1) @ table.running_matrix(1, repeat).T
        ).transpose(0, 2, 1)
        out[HALF:] = (
            mass[HALF:].transpose(0, 2, 1) @ table.running_matrix(-1, repeat).T
        ).transpose(0, 2, 1)
        return out
    move = (
        "letter"
        if step == "letter"
        else {"one": repeat, "quarter": NPLACE * repeat}.get(step, length * repeat)
    )
    if move == 0:
        return mass
    flat = mass.reshape(len(mass), -1)
    out = np.empty_like(flat)
    out[:HALF] = flat[:HALF].take(source_index(move, 1), axis=1)
    out[HALF:] = flat[HALF:].take(source_index(move, -1), axis=1)
    return out.reshape(mass.shape)


def word_shifted(
    mass: np.ndarray,
    step: str,
    keys: KeyArrays,
    t: int,
    written: tuple[str, ...],
    table: WheelTable,
) -> np.ndarray:
    """The mass after the move a word makes (WORD_STEPS); wordlast moves every column by the place of its letter."""
    if step not in WORD_STEPS:
        return mass
    if step != "wordlast":
        return shifted(mass, "uniform", keys.sense, word_move(step, written, 0, table))
    places = (
        keys.origin[:, t, None] + keys.direction[:, None] * np.arange(NPLACE)[None, :]
    ) % NPLACE
    source = (
        np.arange(NPOS)[None, :, None] - keys.sense[:, None, None] * places[:, None, :]
    ) % NPOS
    return np.take_along_axis(mass, source, 1)


@functools.cache
def source_index(move, sense: int) -> np.ndarray:
    """For a move of the beak (places, or "letter": by the order of the letter), where every (beak, letter) cell comes from, flat."""
    beaks = np.arange(NPOS)[:, None]
    letters = np.arange(NPLACE)[None, :]
    step = letters + 1 if move == "letter" else move
    return (((beaks - sense * step) % NPOS) * NPLACE + letters).reshape(-1)


def with_foreign(
    span: tuple[str, ...], core: tuple[str, ...], share: float, units: UnitModel
) -> float:
    """
    P(span | core written with a geometric run of foreign book units before every unit) / P(span | book units):
    a foreign unit costs share, a unit of the core (1 - share) / q(unit); nothing foreign after the last unit.
    """
    n, m = len(span), len(core)
    if m > n or span[-1] != core[-1]:
        return 0.0
    row = [1.0] + [0.0] * m
    for i in range(n):
        new = [0.0] * (m + 1)
        for k in range(m):
            x = row[k]
            if not x:
                continue
            new[k] += x * share
            if span[i] == core[k]:
                new[k + 1] += x * (1 - share) / units.p(span[i])
        row = new
    return row[m]


@dataclass(frozen=True)
class WordEnd:
    """
    One way a word ends: the lattice nodes where its readings of one end class stop, the reading the word steps
    take for them (every reading of the class moves the beak alike), the share of the book's mass of the word's
    readings the class holds (a slip's mass goes to the classes by it) and the factor that turns the mass the
    lattice brings to its nodes into log2 P(word | machine) / P(word | book units) terms (1 for one reading).
    """

    nodes: tuple[int, ...]
    reading: tuple[str, ...]
    share: float = 1.0
    scale: float = 1.0


@dataclass(frozen=True)
class Lattice:
    """
    The readings of a word as one automaton (T135; the canon: alternatives by occurrence, the word takes the
    reading the wheel composes): node 0 the start, the nodes in topological order, after[node] = {unit: node};
    readings that share a prefix or a suffix share its nodes, so a span read once serves every reading through it.
    Readings that end alike (end_key: what any word step reads off the word) end at the nodes of one WordEnd.
    legacy: the first canonical reading alone (the waves 1-3 as they ran); all: every reading of the word, each
    path weighted by its readings' book units (span_weight), so the forward pass sums P(reading | machine) over
    the readings against P(word | book units) = the sum of their book mass: the likelihood of what is written
    when the order inside a bench (and the sign of sh) is not seen.
    """

    first: tuple[str, ...]
    after: tuple[dict[str, int], ...]
    ends: tuple[WordEnd, ...]
    weighted: bool = False
    rho: float = 1.0

    @classmethod
    def of(cls, readings: frozenset, mode: str, units: UnitModel) -> Lattice:
        """
        Raises:
            ValueError: An unknown mode.
        """
        if mode not in READINGS:
            raise ValueError(f"readings are one of {READINGS}, not {mode!r}")
        first = Page.canonical(readings)
        chosen = (first,) if mode == "legacy" else tuple(sorted(readings, key=lambda r: (len(r), r)))
        classes = list(dict.fromkeys(end_key(r) for r in chosen))
        after, ends_at = minimal_automaton([(r, classes.index(end_key(r))) for r in chosen])
        if len(chosen) == 1:
            return cls(first, after, (WordEnd(tuple(n for n, c in ends_at.items() if c == 0), first),))
        mass = {r: math.prod(units.p(u) for u in r) for r in chosen}
        total = sum(mass.values())
        rho = total ** (1 / max(1, len(first)))
        ends = []
        for k, key in enumerate(classes):
            members = [r for r in chosen if end_key(r) == key]
            ends.append(WordEnd(tuple(n for n, c in ends_at.items() if c == k), members[0], sum(mass[r] for r in members) / total, rho ** len(members[0]) / total))
        return cls(first, after, tuple(ends), True, rho)

    @property
    def size(self) -> int:
        return len(self.after)

    def follow(self, node: int, units: tuple[str, ...]) -> int | None:
        """The node the units lead to from node, None where no reading goes on so."""
        for unit in units:
            node = self.after[node].get(unit)
            if node is None:
                return None
        return node

    def spans(self, node: int, longest: int) -> list[tuple[tuple[str, ...], int]]:
        """Every (span, node it ends at) of 1 to `longest` units from node, shorter first, then in order of the units."""
        out = []
        level = [((), node)]
        for _ in range(longest):
            level = [(span + (unit,), target) for span, at in level for unit, target in sorted(self.after[at].items())]
            if not level:
                break
            out += level
        return out

    def span_weight(self, span: tuple[str, ...], units: UnitModel) -> float:
        """The book mass of the span's units, scaled by rho a unit (1 for one reading: the legacy pass bit for bit)."""
        if not self.weighted:
            return 1.0
        return math.prod(units.p(u) / self.rho for u in span)


def end_key(reading: tuple[str, ...]) -> tuple:
    """
    What any word step reads off a reading (readback.word_move, geo_readback2's copied, geo_readback3's count turn):
    its length, last unit, q, number of e, a-family units. Readings with one key move the beak alike after the word.
    """
    return (len(reading), reading[-1] if reading else None, reading.count("q"), reading[:1] == ("q",), reading.count("e"), tuple(u for u in reading if u.startswith("a")))


def minimal_automaton(readings: list[tuple[tuple[str, ...], int]]) -> tuple[tuple[dict[str, int], ...], dict[int, int]]:
    """
    The smallest deterministic automaton of the readings (each with its end class): a trie folded where the rest of
    the readings and their end classes are the same, numbered from the start in topological order (a single reading
    is the chain 0 .. n). Returns after[node] = {unit: node} and {end node: its class}.
    """
    children: list[dict[str, int]] = [{}]
    ending: list[int | None] = [None]
    for reading, kind in readings:
        node = 0
        for unit in reading:
            if unit not in children[node]:
                children[node][unit] = len(children)
                children.append({})
                ending.append(None)
            node = children[node][unit]
        ending[node] = kind
    signature: dict[tuple, int] = {}
    merged: list[int] = [0] * len(children)

    def fold(node: int) -> int:
        key = (ending[node], tuple(sorted((unit, fold(child)) for unit, child in children[node].items())))
        merged[node] = signature.setdefault(key, len(signature))
        return merged[node]

    fold(0)
    edges: dict[int, dict[str, int]] = {}
    ends: dict[int, int] = {}
    for node, children_of in enumerate(children):
        edges.setdefault(merged[node], {unit: merged[child] for unit, child in children_of.items()})
        if ending[node] is not None:
            ends[merged[node]] = ending[node]
    order: list[int] = []
    seen: set[int] = set()

    def visit(node: int) -> None:
        seen.add(node)
        for unit in sorted(edges[node], reverse=True):
            if edges[node][unit] not in seen:
                visit(edges[node][unit])
        order.append(node)

    visit(merged[0])
    number = {node: k for k, node in enumerate(reversed(order))}
    after = tuple({unit: number[target] for unit, target in sorted(edges[node].items())} for node in reversed(order))
    return after, {number[node]: kind for node, kind in ends.items()}


@dataclass
class WordSpans:
    """
    A word's spans: starts[node] = [(node, weight of every cell)], the layers a pass needs (`size`), how the word
    ends (`ends`), the units a slip of it counts (`length`, its first canonical reading), its lattice (letter unit).
    """

    length: int
    starts: dict[int, list[tuple[int, np.ndarray]]]
    size: int
    ends: tuple[WordEnd, ...]
    lattice: Lattice | None = None


def word_spans(
    readings: frozenset,
    cells: Cells,
    unit: str,
    mode: str,
    ratio,
    units: UnitModel,
    allowed=lambda span: True,
) -> WordSpans:
    """
    For one word: the spans of its units the machine may write as one letter and the weight of every cell for each.
    The letter unit walks the word's lattice (Lattice: legacy the first canonical reading, all every reading);
    verbose writes the word as one letter: legacy the best of its readings in every cell (as the waves ran), all
    their mean weighted by the readings' book mass, one per end class. `allowed` drops spans (the q anchor).
    """
    lattice = Lattice.of(readings, mode, units)
    first = lattice.first
    if unit == "verbose":
        return verbose_spans(readings, cells, mode, ratio, units, first)
    starts: dict[int, list] = {}
    for a in range(lattice.size):
        for span, b in lattice.spans(a, cells.longest_span):
            if not allowed(span):
                continue
            vector = cells.weights(span, ratio)
            if vector.any():
                weight = lattice.span_weight(span, units)
                starts.setdefault(a, []).append(
                    (b, vector if weight == 1.0 else (vector * weight).astype(np.float32))
                )
    return WordSpans(len(first), starts, lattice.size, lattice.ends, lattice)


def verbose_spans(
    readings: frozenset,
    cells: Cells,
    mode: str,
    ratio,
    units: UnitModel,
    first: tuple[str, ...],
) -> WordSpans:
    """A verbose word (one letter): node 0 to an end node per end class (legacy: one, the best reading per cell)."""
    if mode == "legacy" or len(readings) == 1:
        vector = np.max([cells.weights(reading, ratio) for reading in readings], 0) if first else np.zeros(1)
        ends = (WordEnd((len(first),), first),)
        return WordSpans(len(first), {0: [(len(first), vector)]} if vector.any() else {}, len(first) + 1, ends)

    chosen = sorted(readings, key=lambda r: (len(r), r))
    mass = {r: math.prod(units.p(u) for u in r) for r in chosen}
    total = sum(mass.values())
    classes: dict[tuple, list] = {}
    for reading in chosen:
        classes.setdefault(end_key(reading), []).append(reading)
    starts, ends = [], []
    for k, members in enumerate(classes.values()):
        vector = sum(mass[r] / total * cells.weights(r, ratio).astype(np.float64) for r in members).astype(np.float32)
        if vector.any():
            starts.append((1 + k, vector))
        ends.append(WordEnd((1 + k,), members[0], sum(mass[r] for r in members) / total))
    return WordSpans(len(first), {0: starts} if starts else {}, 1 + len(classes), tuple(ends))


def ended(layers, ends: tuple[WordEnd, ...], like: np.ndarray) -> list[np.ndarray]:
    """The mass at every end class of a word (zeros where none arrived), scaled to P(word | machine) / P(word | book)."""
    out = []
    for end in ends:
        arrived = [layers[n] for n in end.nodes if layers[n] is not None]
        mass = sum(arrived[1:], arrived[0]) if arrived else np.zeros_like(like)
        out.append(mass if end.scale == 1.0 else (mass * end.scale).astype(np.float32))
    return out


class KeyArrays:
    """The key of the 48 members of a batch as arrays over (member, word): reset, turn, origin; sense, direction."""

    def __init__(self, page: Page, table: WheelTable) -> None:
        events = [page.events(table, member) for member in MEMBERS]
        self.reset = np.array([e[0] for e in events])
        self.turn = np.array([e[1] for e in events])
        self.origin = np.array([e[2] for e in events])
        self.sense = np.array([member.sense for member in MEMBERS])
        if not (self.sense[:HALF] == 1).all() or not (self.sense[HALF:] == -1).all():
            raise ValueError("the members must run sense +1 first, -1 second")
        self.direction = np.array([member.direction for member in MEMBERS])
        self.rows = np.arange(len(MEMBERS))

    @classmethod
    def of(cls, page: Page, table: WheelTable) -> KeyArrays:
        key = (id(page), table.name)
        if key not in table.keys:
            table.keys.clear()
            table.keys[key] = cls(page, table)
        return table.keys[key]

    def apply(self, alpha: np.ndarray, t: int) -> np.ndarray:
        reset = self.reset[:, t] >= 0
        if reset.any():
            alpha = alpha.copy()
            rows = self.rows[reset]
            mass = alpha[rows].sum(1)
            alpha[rows] = 0
            alpha[rows, self.reset[rows, t]] = mass
        turned = self.turn[:, t] != 0
        if turned.any():
            alpha = alpha.copy()
            rows = self.rows[turned]
            source = (np.arange(NPOS)[None, :] - self.turn[rows, t][:, None]) % NPOS
            alpha[rows] = alpha[rows[:, None], source]
        return alpha

    def cells(self, t: int) -> np.ndarray:
        """The flat cell (beak x 17 + offset) of letter l with the beak at sigma: (member, beak, letter)."""
        return np.arange(NPOS)[None, :, None] * NPLACE + self.offsets(t)

    def offsets(self, t: int) -> np.ndarray:
        """The offset of letter l's place from the beak sigma: (member, beak, letter)."""
        places = (
            self.origin[:, t, None]
            + self.direction[:, None] * np.arange(NPLACE)[None, :]
        ) % NPLACE
        return (places[:, None, :] - np.arange(NPOS)[None, :, None]) % NPLACE


@dataclass
class Page:
    """
    f66r as the search sees it: lines of words (each word the set of its readings), the paper row of every line,
    the sign of every row, the blocks (their rows), what the banner names.
    """

    lines: list[list[frozenset]]
    line_row: list[int]
    row_sign: list[str]
    blocks: list[list[int]]
    provenance: tuple = ()
    cache: dict = field(default_factory=dict, repr=False)

    @classmethod
    def of_f66r(cls) -> Page:
        """
        His reading of f66r and his pairing on paper of signs, words of the column and lines.

        Raises:
            ValueError: When the paper rows, the signs and the lines of his reading do not pair up.
        """
        words = f66r.lines()
        rows = f66r.paper_rows()
        line_row = [k for k, row in enumerate(rows) if row.text]
        if len(line_row) != len(words):
            raise ValueError(
                f"{len(line_row)} paper rows with text, {len(words)} lines in his reading"
            )
        signs = [s for s in f66r.column() if s.kind == "sign"]
        if len(signs) != len(rows):
            raise ValueError(f"{len(signs)} signs, {len(rows)} paper rows")
        blocks = f66r.blocks(by="paper")
        block_rows = [[sign.order - 1 for sign in block.signs] for block in blocks]
        lines = [[frozenset(word.readings()) for word in line] for line in words]
        return cls(
            lines,
            line_row,
            [mark_key(s.word.written) for s in signs],
            block_rows,
            (words[0][0], blocks[0], wheel_data.glyphs(1)),
        )

    def with_lines(self, lines: list[list[frozenset]]) -> Page:
        return Page(lines, self.line_row, self.row_sign, self.blocks, self.provenance)

    def with_signs(self, signs: list[str]) -> Page:
        return Page(
            self.lines, self.line_row, list(signs), self.blocks, self.provenance
        )

    def with_block_signs_dealt(self, rng: random.Random) -> Page:
        """The signs of every block dealt to another block with as many signs (null 1)."""
        signs = list(self.row_sign)
        for size in {len(rows) for rows in self.blocks}:
            same = [rows for rows in self.blocks if len(rows) == size]
            order = list(same)
            rng.shuffle(order)
            for target, source in zip(same, order):
                for r_target, r_source in zip(target, source):
                    signs[r_target] = self.row_sign[r_source]
        return self.with_signs(signs)

    @functools.cached_property
    def words(self) -> list[frozenset]:
        return [w for line in self.lines for w in line]

    @property
    def size(self) -> int:
        return len(self.words)

    @functools.cached_property
    def types(self) -> list[frozenset]:
        return list(dict.fromkeys(self.words))

    @functools.cached_property
    def type_of(self) -> np.ndarray:
        index = {w: k for k, w in enumerate(self.types)}
        return np.array([index[w] for w in self.words])

    @functools.cached_property
    def line_start(self) -> list[int]:
        return [
            int(x) for x in np.cumsum([0] + [len(line) for line in self.lines[:-1]])
        ]

    @staticmethod
    def canonical(readings: frozenset) -> tuple[str, ...]:
        """The first canonical reading: the shortest, then the first in order."""
        return min(readings, key=lambda r: (len(r), r))

    def events(
        self, table: WheelTable, member: Member
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """(reset, turn, origin) per word: where the signs set the beak, turn it on, and where the alphabet starts."""
        key = (table.name, member.setting, member.rule, member.lone, member.sense)
        if key in self.cache:
            return self.cache[key]
        steps: dict[int, list[tuple[str, int]]] = {}
        origin = np.zeros(self.size, dtype=np.int64)

        def at_row(row: int) -> int | None:
            later = [line for line, r in enumerate(self.line_row) if r >= row]
            return self.line_start[later[0]] if later else None

        def rule(row: int) -> None:
            found = table.key_event(self.row_sign[row], member.rule, member.sense)
            where = at_row(row)
            if found is not None and where is not None:
                steps.setdefault(where, []).append(found)

        for rows in self.blocks:
            texted = [r for r in rows if r in self.line_row]
            lone = [r for r in rows if r not in self.line_row]
            for row in lone:
                where = at_row(row)
                if member.lone == "reset" and where is not None:
                    steps.setdefault(where, []).append(("reset", 0))
            if member.setting == "line":
                for row in texted:
                    rule(row)
                continue
            rule(rows[0])
            if len(rows) > 2 and rows[2] in self.line_row:
                rule(rows[2])
            place = table.place_of(self.row_sign[rows[1]])
            first = self.line_start[self.line_row.index(texted[0])]
            if place is not None:
                origin[first:] = place
        reset = np.full(self.size, -1)
        turn = np.zeros(self.size, dtype=np.int64)
        for where, events in steps.items():
            for kind, value in events:
                if kind == "reset":
                    reset[where], turn[where] = value, 0
                else:
                    turn[where] += value
        self.cache[key] = (reset, turn, origin)
        return self.cache[key]


def mark_key(text: str) -> str:
    """The glyph of a mark or sign as the signs and the row compare: @NNN; for a numbered sign, f for f and p."""
    text = text.replace("'", "")
    if text.startswith("@"):
        return text[: text.index(";") + 1]
    return "f" if text == "p" else text


@dataclass(frozen=True)
class Unit3:
    readings: tuple[tuple[str, ...], ...]
    start: float
    end: float


@dataclass(frozen=True)
class RingItem:
    """An item of a ring: its text, its arc, its glyph key when it is a mark or sign, its units with their arcs."""

    text: str
    start: float
    end: float
    key: str | None
    units: tuple[Unit3, ...]

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360


def item_of(glyph_item) -> RingItem:
    units = tuple(
        Unit3(tuple(unit.readings), unit.start, unit.end) for unit in glyph_item.units
    )
    key = mark_key(glyph_item.text) if glyph_item.kind in ("mark", "sign") else None
    return RingItem(glyph_item.text, glyph_item.start, glyph_item.end, key, units)


def readings_of(units: tuple[Unit3, ...]) -> tuple[tuple[str, ...], ...]:
    return tuple(
        dict.fromkeys(
            tuple(itertools.chain.from_iterable(choice))
            for choice in itertools.product(*(unit.readings for unit in units))
        )
    )


class WheelTable:
    """
    The wheel as the search reads it: rings 1, 3, 4 as items with arcs (dealt anew in a null wheel), the row of
    ring 2 (never dealt), the beaks of rings 4, 3 and 1 (fixed, from the real wheel).
    """

    def __init__(
        self,
        name: str,
        rings: dict[int, list[RingItem]],
        row: list[RingItem],
        beaks: tuple[float, float, float],
    ) -> None:
        self.name = name
        self.rings = rings
        self.row = row
        self.beak4, self.beak3, self.beak1 = beaks
        self.rowmid = np.array([item.middle for item in row])
        self.rowkey = [item.key for item in row]
        self.spans: dict = {}
        self.keys: dict = {}
        self._cells: dict = {}
        self._pieces: dict = {}
        self._lines: dict = {}
        self._running: dict = {}

    @classmethod
    def real(cls) -> WheelTable:
        rings = {
            ring: [item_of(item) for item in wheel_data.glyphs(ring)]
            for ring in (1, 2, 3, 4)
        }
        beak4 = next(item.middle for item in rings[4] if item.text == "v")
        beak3 = next(item.middle for item in rings[3] if item.text == "v")
        beak1 = min(
            (item for item in rings[1] if item.text == "v"),
            key=lambda item: abs(item.start - 308.25),
        ).middle
        return cls(
            "real",
            {ring: rings[ring] for ring in (1, 3, 4)},
            rings[2],
            (beak4, beak3, beak1),
        )

    def shuffled(self, rng: random.Random, name: str) -> WheelTable:
        """The items of rings 1, 3 and 4 dealt anew among the slots of their ring, their units scaled into the slot."""
        rings = {}
        for ring, items in self.rings.items():
            order = list(items)
            rng.shuffle(order)
            rings[ring] = [moved(source, slot) for source, slot in zip(order, items)]
        return WheelTable(name, rings, self.row, (self.beak4, self.beak3, self.beak1))

    @functools.cached_property
    def running(self) -> np.ndarray:
        """The running key: for every beak position, the units of the ring 1 item it points at (covering, else nearest)."""
        out = np.zeros(NPOS, dtype=np.int64)
        for s in range(NPOS):
            here = self.rowmid[s]
            covering = [
                item
                for item in self.rings[1]
                if within(np.array(here), item.start, item.end)
            ]
            item = (
                covering[0]
                if covering
                else min(
                    self.rings[1],
                    key=lambda it: float(circular(np.array(it.middle - here))),
                )
            )
            out[s] = len(item.units)
        return out

    def running_matrix(self, sense: int, repeat: int) -> np.ndarray:
        """T[to, from] = 1 when the running key takes the beak from `from` to `to`, `repeat` times."""
        key = (sense, repeat)
        if key not in self._running:
            one = np.zeros((NPOS, NPOS), dtype=np.float32)
            one[(np.arange(NPOS) + sense * self.running) % NPOS, np.arange(NPOS)] = 1
            self._running[key] = np.linalg.matrix_power(one, repeat)
        return self._running[key]

    def run_move(self, sigma: int, sense: int) -> int:
        return (sigma + sense * int(self.running[sigma])) % NPOS

    def place_of(self, sign: str) -> int | None:
        return next((k for k in range(NPLACE) if self.rowkey[k] == sign), None)

    def key_event(self, sign: str, rule: str, sense: int) -> tuple[str, int] | None:
        """What a sign does to the beak under a rule, None when the rule does not know the sign."""
        if rule == "ring4":
            copies = sorted(
                (item for item in self.rings[4] if item.key == sign),
                key=lambda item: (item.middle - self.beak4) % 360,
            )
            if not copies:
                return None
            target = (self.beak4 + self.rowmid[0] - copies[0].middle) % 360
            return ("reset", int(np.argmin(circular(self.rowmid - target))))
        place = self.place_of(sign)
        if place is None:
            return None
        return ("reset", place) if rule == "place" else ("turn", sense * (place + 1))

    def pieces(self, piece: str) -> PieceTable:
        if piece not in self._pieces:
            self._pieces[piece] = PieceTable.of(self.rings[3], piece)
        return self._pieces[piece]

    def lines(self, shape: str) -> list[np.ndarray]:
        """Where the line meets ring 3 (inner frame) for every (beak sigma, offset of the place): one or two angles."""
        if shape not in self._lines:
            sigma = np.arange(NPOS)[:, None]
            place = (sigma + np.arange(NPLACE)[None, :]) % NPOS
            ray = (self.rowmid[place] - self.rowmid[sigma] + self.beak4) % 360
            if shape == "thread":
                self._lines[shape] = [ray]
            elif shape == "ruler":
                self._lines[shape] = [ray, (ray + 180) % 360]
            else:
                self._lines[shape] = [
                    (self.beak1 - (self.rowmid[place] - self.beak4) + 0 * sigma) % 360
                ]
        return self._lines[shape]

    def ring4_glyph(self, psi: float) -> str | None:
        for item in self.rings[4]:
            if item.key in WRITABLE and within(np.array(psi), item.start, item.end):
                return item.key
        return None

    def cells(self, shape: str, piece: str, tol: float) -> Cells:
        key = (shape, piece, tol)
        if key not in self._cells:
            self._cells[key] = Cells.of(self, shape, piece, tol)
        return self._cells[key]


def moved(source: RingItem, slot: RingItem) -> RingItem:
    """An item's text put into another item's slot, its units scaled into the slot's arc."""
    width = (source.end - source.start) % 360 or 360
    target = (slot.end - slot.start) % 360 or 360
    units = tuple(
        Unit3(
            unit.readings,
            (slot.start + (unit.start - source.start) % 360 / width * target) % 360,
            (slot.start + ((unit.end - source.start) % 360 or width) / width * target)
            % 360,
        )
        for unit in source.units
    )
    return RingItem(source.text, slot.start, slot.end, source.key, units)


def within(angles: np.ndarray, start: float, end: float) -> np.ndarray:
    return (angles - start) % 360 < (end - start) % 360


def circular(difference: np.ndarray) -> np.ndarray:
    d = np.asarray(difference) % 360
    return np.minimum(d, 360 - d)


@dataclass
class Cells:
    """For every cell (beak, offset of the place): the cores the machine may write there (index into `cores`)."""

    cores: list[tuple[str, ...]]
    index: np.ndarray
    by_last: dict[str, list[int]]

    @classmethod
    def of(cls, table: WheelTable, shape: str, piece: str, tol: float) -> Cells:
        pieces = table.pieces(piece)
        tolerance = tol * CLICK
        found: list[set[tuple[str, ...]]] = [set() for _ in range(NPOS * NPLACE)]
        for psi in table.lines(shape):
            near = (
                ((psi[..., None] - pieces.lo + tolerance) % 360)
                < ((pieces.hi - pieces.lo) % 360 + 2 * tolerance)
            ).reshape(NPOS * NPLACE, -1)
            for cell, angle in enumerate(psi.reshape(-1)):
                glyph = table.ring4_glyph(float(angle))
                for entry in {
                    *np.nonzero(near[cell])[0].tolist(),
                    pieces.pick_index(float(angle)),
                }:
                    for reading in pieces.readings[entry]:
                        found[cell].add(reading)
                        if glyph:
                            found[cell].add((glyph, *reading))
        cores = sorted(set().union(*found))
        position = {core: k for k, core in enumerate(cores)}
        width = max(len(cell) for cell in found)
        index = np.full((NPOS * NPLACE, width), len(cores))
        for cell, cell_cores in enumerate(found):
            index[cell, : len(cell_cores)] = [position[core] for core in cell_cores]
        by_last: dict[str, list[int]] = {}
        for k, core in enumerate(cores):
            by_last.setdefault(core[-1], []).append(k)
        return cls(cores, index, by_last)

    @property
    def longest_span(self) -> int:
        """A span holds a core and at most (FOREIGN_SPAN - 1) x its length + 2 foreign units (the rest is ~3 % at F 0.5)."""
        return FOREIGN_SPAN * max(len(core) for core in self.cores) + 2

    def weights(self, span: tuple[str, ...], ratio) -> np.ndarray:
        """The best P(span | a core of the cell) / P(span | book units) of every cell: (beak 68, offset 17)."""
        values = np.zeros(len(self.cores) + 1)
        for k in self.by_last.get(span[-1], ()):
            if len(self.cores[k]) <= len(span) <= FOREIGN_SPAN * len(self.cores[k]) + 2:
                values[k] = ratio(span, self.cores[k])
        return values[self.index].max(1).reshape(NPOS, NPLACE).astype(np.float32)


@dataclass
class PieceTable:
    """What a line cuts out of ring 3 for one kind of piece: arcs [lo, hi) with the piece's readings."""

    lo: np.ndarray
    hi: np.ndarray
    readings: list[tuple[tuple[str, ...], ...]]

    @classmethod
    def of(cls, items: list[RingItem], piece: str) -> PieceTable:
        entries = []
        for item in items:
            units = item.units
            if piece == "whole" or len(units) == 1:
                entries.append((item.start, item.end, readings_of(units)))
                continue
            if piece == "glyph":
                entries += [(unit.start, unit.end, unit.readings) for unit in units]
                continue
            middles = [
                (unit.start + (unit.end - unit.start) % 360 / 2) % 360 for unit in units
            ]
            bounds = [item.start, *middles, item.end]
            for b in range(len(units) + 1):
                part = units[:b] if piece == "before" else units[b:]
                entries.append((bounds[b], bounds[b + 1], readings_of(part or units)))
        return cls(
            np.array([e[0] for e in entries]),
            np.array([e[1] for e in entries]),
            [e[2] for e in entries],
        )

    def pick(self, psi: float) -> tuple[str, ...]:
        """The piece the line at psi cuts (the nearest one when it falls into a gap), in its first reading."""
        return self.readings[self.pick_index(psi)][0]

    def pick_index(self, psi: float) -> int:
        inside = within(np.array(psi), self.lo, self.hi)
        if inside.any():
            return int(np.argmax(inside))
        return int(
            np.minimum(circular(self.lo - psi), circular(self.hi - psi)).argmin()
        )


@dataclass
class UnitModel:
    """The book's units (box.control.Book, the hands pooled): the background a foreign unit is drawn from."""

    probability: dict[str, float]

    @classmethod
    def of(cls, book: control.Book) -> UnitModel:
        total = sum(book.weights)
        return cls(
            {unit: weight / total for unit, weight in zip(book.units, book.weights)}
        )

    def p(self, unit: str) -> float:
        return self.probability.get(unit, UNIT_FLOOR)


def laid_out(words: list[tuple[str, ...]], page: Page) -> list[list[frozenset]]:
    out, at = [], 0
    for line in page.lines:
        out.append([frozenset({w}) for w in words[at : at + len(line)]])
        at += len(line)
    return out


def drawn_lines(words: list[tuple[str, ...]], page: Page) -> list[list[frozenset]]:
    """
    laid_out as the manuscript would show the words (drawn: benches the scribe draws, read with every order), the
    draws seeded by the words themselves (the same text draws alike in every process and run).
    """
    rng = random.Random("drawn " + repr(words))
    lines = laid_out(words, page)
    return [[drawn(next(iter(word)), rng) for word in line] for line in lines]


def drawn(
    units: tuple[str, ...], rng: random.Random, share: float = BENCH_SHARE
) -> frozenset:
    """
    The readings of a word written as `units` as the manuscript shows it (T135, the agent's model of the scribe,
    the canon read backwards): wherever e + X + e stand together in some order, X a bench gallows (k t p f) when the
    canon reads a bench gallows as e X e (bench split), or a sign of sh (s r d y) when the canon reads sh as a bench
    (sh_bench), the scribe draws them as one bench (cXh, sh) with probability `share`, and a bench reads as the
    canon reads it, every order (sh: every one of its signs in every order); elsewhere a unit is itself. Since 7 Nov
    2026 (T139) sh and since 9 Nov a bench gallows is a sign of its own, so under the canon every unit is itself. On
    f66r about half of such runs are benches (his reading: 134 inside words with readings, 106 written out).
    """
    pieces: list[tuple[tuple[str, ...], ...]] = []
    i = 0
    while i < len(units):
        window = units[i : i + 3]
        letters = [u for u in window if u != "e"]
        if (
            len(window) == 3
            and len(letters) == 1
            and letters[0] in BENCH_SIGNS
            and rng.random() < share
        ):
            signs = sources.CANON.sh_letters if letters[0] in sources.CANON.sh_letters else letters
            pieces.append(
                tuple(
                    tuple(sign if c == "t" else "e" for c in order)
                    for sign in signs
                    for order in sources.CANON.orders
                )
            )
            i += 3
            continue
        pieces.append(((units[i],),))
        i += 1
    return frozenset(
        tuple(u for piece in combo for u in piece)
        for combo in itertools.product(*pieces)
    )


def timm_lines(
    page: Page, rng: random.Random, readings: str = "legacy"
) -> list[list[frozenset]]:
    """
    Timm's self-citation (self_citation.py) from f66r's first five words and its units, on f66r's lines; all:
    drawn as the manuscript shows a text (drawn_lines), as f66r's own words carry their readings.
    """
    canonical = [Page.canonical(w) for w in page.words]
    inventory = Counter(u for w in canonical for u in w)
    words = self_citation.self_citation_text(canonical[:5], inventory, page.size, rng)[
        : page.size
    ]
    return drawn_lines(words, page) if readings == "all" else laid_out(words, page)


def statistic(real: np.ndarray, nulls: np.ndarray) -> dict[str, float]:
    """
    Excess per machine over the mean of the draws (bits), G = max excess, the null G of every draw against the
    others (leave one out). Not z: a machine whose dealt wheels hardly move (sd ~ 0) would win any z, and the
    true machine of a plant, whose nulls move most, would lose it (smoke test, plant2: excess rank 3, z rank 1898).
    """
    excess = excesses(real, nulls)
    out = {"G": float(excess.max()), "best": int(excess.argmax())}
    if len(nulls) < 3:
        return out | {"null G max": math.nan, "margin": math.nan, "rank": math.nan}
    null_g = np.array(
        [excesses(nulls[i], np.delete(nulls, i, 0)).max() for i in range(len(nulls))]
    )
    return out | {
        "null G max": float(null_g.max()),
        "margin": float(out["G"] - null_g.max()),
        "rank": int((null_g >= out["G"]).sum()) + 1,
    }


def excesses(real: np.ndarray, nulls: np.ndarray) -> np.ndarray:
    return real - nulls.mean(0)


def measure(data, rng: random.Random) -> dict[str, object]:
    """
    Per null family the statistic; excess = the smallest margin over the families, rank the worst; the best
    machine (by its excess over the dealt wheels) and its read share; for a plant whether the best machine has
    its key, the rank of its machine and how much reads back.
    """
    found, page, truth, reader = data
    real = found["real"]
    out: dict[str, object] = {}
    margins, ranks = [], []
    for family in [f for f in FAMILIES if found.get(f)]:
        stats = statistic(real.scores, np.array([r.scores for r in found[family]]))
        out[f"G {family}"] = stats["G"]
        out[f"null G max {family}"] = stats["null G max"]
        margins.append(stats["margin"])
        ranks.append(stats["rank"])
    wheel = excesses(real.scores, np.array([r.scores for r in found["wheel"]]))
    best = int(wheel.argmax())
    out |= {
        "G": float(wheel.max()),
        "excess": float(min(margins)),
        "rank": max(ranks),
        "best": MACHINES[best].describe(),
        "read": float(real.read[best]),
    }
    if truth is not None:
        k = MACHINES.index(truth.machine)
        out["key first"] = int(MACHINES[best].member == truth.machine.member)
        out["true rank"] = int((wheel > wheel[k]).sum()) + 1
        out["true raw rank"] = int((real.scores > real.scores[k]).sum()) + 1
        out["true read"] = float(real.read[k])
        out["read back"] = letters_back(
            decode(page, reader, truth.machine), truth.plain
        )
    out["seconds"] = round(real.seconds, 1)
    return out


def decode(
    page: Page,
    reader: Reader,
    machine: Machine,
    table: WheelTable | None = None,
    lm=None,
) -> list:
    """
    The best path of one machine (max instead of sum in the forward pass): for every word its letters (verbose:
    one letter); a word read as a slip gives None (the beak moves on as for the most likely number of letters).
    """
    lm = lm or reader.world.lm
    table = table or reader.world.real
    b, m = machine.batch, machine.member
    spans = reader.span_table(page, table, b)
    reset, turn, origin = page.events(table, m)
    beaks = np.arange(NPOS)[:, None]
    score = np.full((NPOS, NPLACE), -np.inf)
    score[0] = lm.unigram
    out = []
    for t in range(page.size):
        if reset[t] >= 0:
            score = np.where(beaks == reset[t], score.max(0)[None, :], -np.inf)
        if turn[t]:
            score = np.roll(score, int(turn[t]), 0)
        places = (int(origin[t]) + m.direction * np.arange(NPLACE)) % NPLACE
        offsets = (places[None, :] - beaks) % NPLACE
        word = spans[page.type_of[t]]
        n = word.length
        size = word.size
        best = [score] + [np.full((NPOS, NPLACE), -np.inf) for _ in range(size - 1)]
        trail = [None] + [
            np.zeros((3, NPOS, NPLACE), dtype=np.int64) for _ in range(size - 1)
        ]
        for a in range(size):
            if a not in word.starts or not np.isfinite(best[a]).any():
                continue
            options = best[a][:, :, None] + lm.bigram[None]
            came, gain = options.argmax(1), options.max(1)
            for end, weights in word.starts[a]:
                with np.errstate(divide="ignore"):
                    value = gain + np.log2(weights[beaks, offsets])
                moved, source = moved_best(value, b.step, m.sense, table)
                better = moved > best[end]
                best[end] = np.where(better, moved, best[end])
                trail[end] = np.where(
                    better[None],
                    np.stack(
                        [
                            np.full_like(source, a),
                            source,
                            np.take_along_axis(came, source, 0),
                        ]
                    ),
                    trail[end],
                )
        gain = (score[:, :, None] + lm.bigram[None]).max(1)
        letters_lost = 1 if b.unit == "verbose" else max(1, round(n * (1 - FOREIGN)))
        if b.step == "letter" and b.unit == "verbose":
            moves = np.array(
                [m.sense * step_size(b.step, letter) for letter in range(NPLACE)]
            )
            slip = np.take_along_axis(gain, (beaks - moves[None, :]) % NPOS, 0)
        else:
            slip = np.roll(
                gain,
                m.sense
                * {"one": letters_lost, "quarter": NPLACE * letters_lost}.get(
                    b.step, 0
                ),
                0,
            )
        slip = slip + np.log2(ERR)
        candidates = [(node, end) for end in word.ends for node in end.nodes]
        values = [
            best[node] if end.scale == 1.0 else best[node] + np.log2(end.scale)
            for node, end in candidates
        ]
        top = max(range(len(candidates)), key=lambda k: values[k].max())
        if values[top].max() < slip.max():
            out.append(None)
            score = best_of(
                [
                    decoded_shift(
                        slip if end.share == 1.0 else slip + np.log2(end.share),
                        b.step,
                        m,
                        int(origin[t]),
                        end.reading,
                        table,
                    )
                    for end in word.ends
                ]
            )
            continue
        final = best_of(
            [
                decoded_shift(value, b.step, m, int(origin[t]), end.reading, table)
                for value, (_, end) in zip(values, candidates)
            ]
        )
        sigma, letter = np.unravel_index(int(values[top].argmax()), values[top].shape)
        letters, position = [], candidates[top][0]
        while position > 0:
            letters.append(int(letter))
            a, source, previous = trail[position][:, sigma, letter]
            sigma, letter, position = int(source), int(previous), int(a)
        out.append(letters[0] if b.unit == "verbose" else tuple(reversed(letters)))
        score = final
    return out


def best_of(scores: list[np.ndarray]) -> np.ndarray:
    """The best score of every (beak, letter) over the ends of a word (one end: itself)."""
    return scores[0] if len(scores) == 1 else np.maximum.reduce(scores)


def decoded_shift(
    score: np.ndarray,
    step: str,
    m: Member,
    origin: int,
    written: tuple[str, ...],
    table: WheelTable,
) -> np.ndarray:
    """decode(): the (beak, letter) scores after the move a word makes (WORD_STEPS)."""
    if step not in WORD_STEPS:
        return score
    if step != "wordlast":
        return np.roll(score, m.sense * word_move(step, written, 0, table), 0)
    places = (origin + m.direction * np.arange(NPLACE)) % NPLACE
    return np.take_along_axis(
        score, (np.arange(NPOS)[:, None] - m.sense * places[None, :]) % NPOS, 0
    )


def moved_best(
    value: np.ndarray, step: str, sense: int, table: WheelTable
) -> tuple[np.ndarray, np.ndarray]:
    """The best value at every (beak, letter) after the move of one letter, and the beak it came from."""
    if step != "running":
        moves = np.array([sense * step_size(step, letter) for letter in range(NPLACE)])
        source = (np.arange(NPOS)[:, None] - moves[None, :]) % NPOS
        return np.take_along_axis(value, source, 0), source
    moved = np.full_like(value, -np.inf)
    source = np.zeros(value.shape, dtype=np.int64)
    for sigma in range(NPOS):
        target = table.run_move(sigma, sense)
        better = value[sigma] > moved[target]
        moved[target] = np.where(better, value[sigma], moved[target])
        source[target] = np.where(better, sigma, source[target])
    return moved, source


def reading_report(found: dict, page: Page, reader: Reader, name: str) -> str:
    """
    For the eyes: the READ_TOP machines furthest above the dealt wheels, and the best machine of every null
    family's best draw, decoded line by line in their best language: sign | word in the wheel's letters = classes.
    """
    wheel = excesses(found["real"].scores, np.array([r.scores for r in found["wheel"]]))
    blocks = []
    for rank, k in enumerate(np.argsort(-wheel)[:READ_TOP], 1):
        blocks.append(
            read_out(
                page,
                reader.world.real,
                MACHINES[int(k)],
                reader,
                f"#{rank} excess {wheel[k]:.1f} bits",
            )
        )
    for family in [f for f in FAMILIES if found.get(f)]:
        draws = np.array([r.scores for r in found[family]])
        g_values = [
            (
                excesses(draws[i], np.delete(draws, i, 0)).max()
                if len(draws) > 1
                else draws[i].max()
            )
            for i in range(len(draws))
        ]
        i = int(np.argmax(g_values))
        k = int(
            np.argmax(
                excesses(draws[i], np.delete(draws, i, 0))
                if len(draws) > 1
                else draws[i]
            )
        )
        null_page, null_table = null_draw(family, page, reader.world.real, i + 1)
        blocks.append(
            read_out(
                null_page,
                null_table,
                MACHINES[k],
                reader,
                f"null {family} draw {i + 1} (its G {g_values[i]:.2f})",
            )
        )
    return (
        f"reading of {name} for the eyes (sign | word = classes read; ? a slip):\n"
        + "\n".join(blocks)
    )


def read_out(
    page: Page, table: WheelTable, machine: Machine, reader: Reader, label: str
) -> str:
    values = language_pass(page, table, machine, reader.languages, reader)
    language = reader.languages.names[int(values.argmax())]
    decoded = decode(page, reader, machine, table, reader.languages.one(language))
    out = [
        f"  {label}: {machine.describe()}; best language {language} ({values.max():.1f}, Latin {values[reader.languages.names.index('latin')]:.1f})"
    ]
    at = 0
    for line, row in zip(page.lines, page.line_row):
        words = []
        for word in line:
            read = decoded[at]
            shown = (
                "?"
                if read is None
                else "".join(
                    LETTERS17[x] for x in ((read,) if isinstance(read, int) else read)
                )
            )
            words.append(f"{''.join(Page.canonical(word))}={shown}")
            at += 1
        out.append(f"    {page.row_sign[row]:>5} | " + " ".join(words))
    return "\n".join(out)


def top_table(found: dict, page: Page, truth: Truth | None, reader: Reader) -> str:
    """The ten machines furthest above the dealt wheels, their z in every family, read share; the best one's reading."""
    real = found["real"]
    families = [f for f in FAMILIES if len(found.get(f, ())) >= 2]
    z = {
        family: excesses(real.scores, np.array([r.scores for r in found[family]]))
        for family in families
    }
    lines = [
        "  excess over the mean of the draws, bits:",
        "  "
        + " ".join(f"{family:>8}" for family in families)
        + f" {'read':>5} {'log2 LR':>9}  machine",
    ]
    order = list(np.argsort(-z["wheel"])[:10])
    if truth is not None and MACHINES.index(truth.machine) not in order:
        order.append(MACHINES.index(truth.machine))
    for k in order:
        mark = "  <- true" if truth is not None and MACHINES[k] == truth.machine else ""
        lines.append(
            "  "
            + " ".join(f"{z[family][k]:8.1f}" for family in families)
            + f" {real.read[k]:5.2f} {real.scores[k]:9.1f}  {MACHINES[k].describe()}{mark}"
        )
    best = MACHINES[int(z["wheel"].argmax())]
    decoded = decode(page, reader, best)
    shown = " ".join(
        (
            "?"
            if d is None
            else (
                LETTERS17[d] if isinstance(d, int) else "".join(LETTERS17[x] for x in d)
            )
        )
        for d in decoded[:40]
    )
    lines.append(f"  best reads: {shown}")
    return "\n".join(lines)
