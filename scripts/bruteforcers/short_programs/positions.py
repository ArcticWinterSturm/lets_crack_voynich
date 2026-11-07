"""
Step 2 of peeling the last step (item 10 of the wheel thread, the plan of six steps; RemoteFox 7 Nov 2026: "matchujeme
ciphertext na mista kola a hledame v tom pattern, posledni krok algoritmu"; "nepůjde jednou o 32° a podruhé o 84°.
půjde po čtvrtkách a půlkách, nebo po znacích nadtím a podtím"; "to kolo bylo nastaveno takhle a takhle a opisovalo to
kusy tohohle a tohohle, nit odřízne tohle slovo doleva, písař opíše"): a section read at once by VM2 (core.sections,
"best"), and out of the best path the sequence of positions: per letter of every word the place of the row, the
quarter (copy), the point of the thread in the sign, the output ring and cut, the piece, the setting of the discs.
Do the positions follow a rule over the paragraph (the same position kept, steps in units a man sees), or does the
reading take whatever fits?

Families  read one at a time, each option apart (with every freedom at once f66r line 4 falls apart into one glyph a
          letter, I291). Input `any` (the letter's sign on the row in any quarter), the point among start, middle, end.
            R1   code book any+threadK+{item, before, after}, K = 1, 3, 4, 0 (the arcs of the centre), and
                 any+ray0+item (the rays of the centre read from the centre out): one output ring a program.
            R2   the blocks of R1 side by side, the block (ring and cut) per piece by a fixed rule, each rule apart:
                 `word` one block a word, `section` one a section, `first_rest` the first piece of a word from block
                 A and the rest from block Z, A and Z held by the section (I290: qok from ring 1 before the thread,
                 eeody from ring 4 after it).
            R3   the piece between two threads, any+threadK+arc_item: K = 1, 3, 4 one ring (rule `one`) and the ring
                 per piece by the rules `word` and `section`.
            NEG  negative control any+threadK+sign, K = 1, 3, 4: one glyph a letter, a substitution with homophones;
                 its positions are expected to show no human structure.
          Options of every family: the point a choice per letter or a state of the word, the quarter (the copy of the
          row) a choice per letter or a state of the word: 4 options. A state of the word holds through the word and is
          chosen again at the next word: whether it holds longer is what (a) to (c) measure.
Reading   reading.blocks_reader (R1, R2, NEG), spans.ring_copies_reader (R3). Per section the settings are
          preselected by the ceiling coverage (every choice free): the K_BOOK best (code books), K_SPAN best (span
          books: a span reader costs about 50 ms a word and a setting); among them VM2 chooses (CHOOSE T). Sections:
          f58r by paragraph, f66r by line and by paragraph. His reading (box.sources), the wheel's units (vm2.lattices,
          profile wheel), the flat model (reading.py): a reading is decided by the words the program writes and by the
          fewest pieces, never by a language.
Ties      the VM takes the first of equal paths. Every word read is relabelled: among the paths with the same letters
          and the same pieces under the same setting and the same section state (rules and scopes kept), one is drawn by
          a seeded lottery (TIE_SEED; the null the same way). A letter whose position differs among them is a position
          decided by a tie; their share is listed.

Statistics, written before the run (the brief's (a) to (d)). A thread = (place of the row 0..67, point).
  (a) shared position: of the pairs of neighbouring words of a section both read, the share that have a thread in
      common (I290: four words of f66r line 4 from one position); beside it `chance`, the same share when every
      letter's quarter and point are drawn at random (uniform over 4 x 3) for the same letters, 20 draws.
  (b) steps in human units: per step between consecutive letters of a word (`letter`) and from the last letter of a
      word to the first of the next one read (`word`), the class (quarter step 0, +1, +2, +3 of the row; point step
      -2 .. 2; ring and cut the same or another): the entropy of the classes in bits (low = steps by rule) and the
      share of the most frequent class; against it the step in degrees (the angle between the two threads in bins of
      one place, 360 / 68 degrees): its entropy, for scale.
  (c) constancy of choices: the entropy of the point, of the quarter and of the block (ring and cut) over a section's
      letters, the mean over sections weighted by letters (low = kept).
  (d) necessary conditions: coverage without filler (the share of words read, a slip is no word), the reader's readings
      of a word read under its setting with every choice free (median, share with exactly one; an upper bound for
      the options with states), the share of positions decided by a tie.
Nulls     counted by the same code, the settings chosen by it again:
            dealt   the items of rings 1, 3, 4 dealt among their arcs (box.wheel.angle_rings.dealt; the centre and the
                    row stay), DRAWS draws, for (a) to (d);
            shuffled the words shuffled inside every section, SHUFFLES draws, for (a) and (b).
          Structure counts only above both: the manuscript beyond the null's range (rank p = (1 + null draws at least
          as structured) / (1 + draws)). The families are measured in every option; the null runs for the family's
          representative per text: the program and option with the highest coverage (d), not the most structured.
Control   (predictions written before the run; the plant in the shape of f58r: 3 paragraphs, its glyph lengths, Latin of
          17 classes, PLANT_ERRORS of the words with one local slip, no filler) per family one configuration fixed
          beforehand (CONTROL), two plants by the same book:
            held    the quarter, the point and the block kept for HOLD_WORDS words, then the quarter one further
                    (a quarter turn); a letter the kept position cannot write takes another one at random.
            random  every letter's quarter, point and block at random among those that write it.
          Prediction: held over random and over the nulls of the held plant in (a), (b) entropy lower and (c) lower;
          random at the level of its nulls. The ties dilute held: what survives them is the power of the measure.
          Result (7 Nov 2026, control_run.txt): not passed in any family. The free reading leaves 52 to 81 % of the
          positions to a tie and 249 to 266 of 273 settings write a whole paragraph of the plant; held and random read
          back alike, at the level of the nulls. The free reading does not determine the positions, so the manuscript
          is not measured this way.

Rules     (the agent of the wheel, 7 Nov 2026, on the control: the rule given to the reader as a program, not looked for
          by a statistic.) The scribe lays the thread of letter x on the place (x + O) mod 68 of the row (O = 17 q is
          the copy q of the free reading; +1 the neighbouring sign), the point P held through the section; O is held
          for k words, then moved by a step: k = 1..8 or a line (RULE_KS), step +1, -1 (a sign), +17, -17 (a quarter),
          +34 (across) (RULE_STEPS), and `static` (never moved): 46 rules. O, P and the setting are the section's start,
          free (CHOOSE). The VM readers: reading.offset_reader (code books), spans.offset_span_reader (span books), the
          step a hole, its moments WORD0's input. The families apart (RULE_CONFIGS): R1 one block each, among them
          the I290 block (one thread, ring 1 up to it and ring 4 from it, one piece); R2 the blocks by `word`,
          `section`, `first_rest`, and `first_rest` over the I290 pair alone (ring 1 before the thread, ring 4 after);
          R3 the spans, one ring or the ring by `word`, `section`.
Measure   coverage under the rule (the words written, the best start per section; Coverage.written over the offset
          tables, the same as the VM's reading: checked), the family's best (configuration, rule); then the VM's
          reading of it: the reader's readings per word, the ties (another block writes the same piece), the starts
          tied per section. Against the free reading (the same configuration with every choice per letter): the
          readings per word and the ties must fall.
Nulls     the family's best coverage (over its configurations and the 46 rules, chosen again) on the dealt wheel,
          RULE_DRAWS draws, and on the words shuffled inside every section, RULE_SHUFFLES draws (a rule depends on
          the order); p = (1 + draws at least as high) / (1 + draws).
Control   (written before the run) the plants of the shape of f58r through RULE_CONTROL (the I290 block, the I290 pair
          by first_rest, the spans by word): held = TRUE_RULE (k = 4, step +17, the point kept, the block kept), the
          count of words starting again every paragraph; random = no rule. Prediction: held: TRUE_RULE first within
          its configuration and the family's best above both nulls; random: the best rule within the nulls' range.
          If not, the manuscript is not read and the instrument is mended.
Merges    the wheel's units (sh, ch signs of the wheel; the a family by glyphs); r and s apart, k and t apart.

Run from data/ (cost: R3 and R2 first_rest about 15 s a configuration and text, the nulls of a representative about
20 s a draw):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/positions.py control > results/2026-11-07_positions/control_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/positions.py measure --text f58r:paragraph --positions results/2026-11-07_positions/positions_f58r_paragraph.jsonl > results/2026-11-07_positions/measure_f58r_paragraph.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/positions.py null --text f58r:paragraph --config '<representative>' > ...
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/positions.py demo --config '<representative>' > ...
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/positions.py rules-control > results/2026-11-07_positions/rules_control_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/positions.py rules --text f58r:paragraph --family R2 > results/2026-11-07_positions/rules_f58r_paragraph_R2.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/positions.py rules-demo --config '<best>' --rule '<best rule>' > ...
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import itertools
import collections
import dataclasses
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from vm2 import core
from box import sources
from vm2 import lattices
from box.wheel import envelope
from box.wheel import angle_rings
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import sieves as sv
from bruteforcers.short_programs import reading as rd

TEXTS = ("f58r:paragraph", "f66r:line", "f66r:paragraph")
QUARTERS = st.QUARTERS
POINTS = st.POINTS
K_BOOK = 3
K_SPAN = 1
DRAWS = 20
SHUFFLES = 10
CHANCE_DRAWS = 20
NULL_SEED = 7100
SHUFFLE_SEED = 7200
TIE_SEED = 7300
PLANT_SEED = 7400
HOLD_WORDS = 4
PLANT_ERRORS = 0.04
CONTROL_DRAWS = 5
OPTIONS = (
    ("letter", "letter"),
    ("word", "letter"),
    ("letter", "word"),
    ("word", "word"),
)
BOOK_BLOCKS = tuple(
    (f"thread{k}", out) for k in (1, 3, 4, 0) for out in ("item", "before", "after")
) + (("ray0", "item"),)
SPAN_BLOCKS = tuple((f"thread{k}", "arc_item") for k in (1, 3, 4))
COMPOUND_BLOCKS = (("thread1&thread4", "before&after"),)
I290_BLOCK = COMPOUND_BLOCKS[0]
I290_PAIR = (("thread1", "before"), ("thread4", "after"))
I290_SETTINGS = (63, 64, 129, 130, 173, 174)
EXAMPLE = (
    "qokeeody",
    "qokeody",
    "qokeody",
    "qokar",
    "sheky",
    "qokeeody",
    "okedy",
    "kodary",
)
DEMO_PARAGRAPHS = 2


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser(
        "control", help="the plants held and random, read back, against their nulls"
    )
    measure = commands.add_parser(
        "measure", help="every family and option on a text of the manuscript"
    )
    measure.add_argument("--text", choices=TEXTS, required=True)
    measure.add_argument("--families", default="R1,R2,R3,NEG")
    measure.add_argument("--positions", help="JSONL of the representatives' positions")
    null = commands.add_parser(
        "null", help="the dealt wheel and the shuffled words for one configuration"
    )
    null.add_argument("--text", choices=TEXTS, required=True)
    null.add_argument("--config", required=True)
    null.add_argument("--draws", type=int, default=DRAWS)
    null.add_argument("--shuffles", type=int, default=SHUFFLES)
    demo = commands.add_parser(
        "demo", help="f66r line 4 and the first paragraphs of f58r word by word"
    )
    demo.add_argument("--config", required=True)
    demo.add_argument("--i290", action="store_true", help="only the settings of I290")
    commands.add_parser(
        "i290",
        help="the families that write I290, under its settings: (a), (b) against the nulls",
    )
    rules_control_parser = commands.add_parser(
        "rules-control", help="the rules on the plants held and random"
    )
    rules_control_parser.add_argument("--family", choices=tuple(RULE_CONFIGS))
    rules = commands.add_parser("rules", help="the rules of a family on a text")
    rules.add_argument("--text", choices=TEXTS, required=True)
    rules.add_argument("--family", choices=tuple(RULE_CONFIGS), required=True)
    rules.add_argument("--draws", type=int, default=RULE_DRAWS)
    rules.add_argument("--shuffles", type=int, default=RULE_SHUFFLES)
    rules_read = commands.add_parser(
        "rules-read", help="a text under a rule against the free reading, positions"
    )
    rules_read.add_argument("--text", choices=TEXTS, required=True)
    rules_read.add_argument("--config", required=True)
    rules_read.add_argument("--rule", required=True, help="static, or k,step")
    rules_read.add_argument("--positions", help="JSONL of the positions")
    rules_greedy_parser = commands.add_parser(
        "rules-greedy", help="first and second rule of a family, 50 draws"
    )
    rules_greedy_parser.add_argument("--text", choices=TEXTS, required=True)
    rules_greedy_parser.add_argument(
        "--family", choices=tuple(RULE_CONFIGS), required=True
    )
    rules_greedy_parser.add_argument("--draws", type=int, default=GREEDY_DRAWS)
    rules_uncovered_parser = commands.add_parser(
        "rules-uncovered", help="what the rules leave, by the envelope"
    )
    rules_uncovered_parser.add_argument("--text", choices=TEXTS, required=True)
    rules_uncovered_parser.add_argument(
        "--family", choices=tuple(RULE_CONFIGS), required=True
    )
    rules_demo = commands.add_parser(
        "rules-demo", help="a text read under a rule, word by word"
    )
    rules_demo.add_argument("--config", required=True)
    rules_demo.add_argument(
        "--rule", required=True, help="static, or k,step (k a number or line)"
    )
    args = parser.parse_args()
    if args.command == "control":
        control()
        return
    if args.command == "i290":
        i290_rows()
        return
    if args.command == "rules-control":
        rules_control(args.family)
        return
    if args.command == "rules":
        rules_measure(args.text, args.family, args.draws, args.shuffles)
        return
    if args.command == "rules-read":
        rules_read_rows(
            args.text, config_named(args.config), rule_named(args.rule), args.positions
        )
        return
    if args.command == "rules-greedy":
        rules_greedy(args.text, args.family, args.draws, args.draws)
        return
    if args.command == "rules-uncovered":
        rules_uncovered(args.text, args.family)
        return
    if args.command == "rules-demo":
        rules_demo_rows(config_named(args.config), rule_named(args.rule))
        return
    if args.command == "measure":
        measure_text(args.text, args.families.split(","), args.positions)
        return
    if args.command == "null":
        null_rows(args.text, config_named(args.config), args.draws, args.shuffles)
        return
    demo_rows(config_named(args.config), I290_SETTINGS if args.i290 else None)


@dataclass(frozen=True)
class Config:
    """A family's reader: its blocks (step, output), the rule of the block, the scopes of the quarter and the point."""

    family: str
    blocks: tuple[tuple[str, str], ...]
    rule: str
    quarter: str
    point: str

    @property
    def kind(self) -> str:
        return "span" if self.family == "R3" else "book"

    @property
    def name(self) -> str:
        blocks = "|".join(f"{step}+{out}" for step, out in self.blocks)
        return f"{self.family}/{blocks}/{self.rule}/q:{self.quarter}/p:{self.point}"

    def programs(self) -> tuple[st.Program, ...]:
        return tuple(st.Program("any", (step,), out) for step, out in self.blocks)


def config_named(name: str) -> Config:
    family, blocks, rule, quarter, point = name.split("/")
    pairs = tuple(tuple(b.split("+")) for b in blocks.split("|"))
    return Config(family, pairs, rule, quarter.split(":")[1], point.split(":")[1])


def configs(family: str) -> list[Config]:
    """Every configuration of a family (the module, Families)."""
    out = []
    for quarter, point in OPTIONS:
        if family == "R1":
            out += [
                Config("R1", (block,), "one", quarter, point) for block in BOOK_BLOCKS
            ]
        elif family == "R2":
            out += [
                Config("R2", BOOK_BLOCKS, rule, quarter, point)
                for rule in ("word", "section", "first_rest")
            ]
        elif family == "R3":
            out += [
                Config("R3", (block,), "one", quarter, point) for block in SPAN_BLOCKS
            ]
            out += [
                Config("R3", SPAN_BLOCKS, rule, quarter, point)
                for rule in ("word", "section")
            ]
        elif family == "NEG":
            out += [
                Config("NEG", ((f"thread{k}", "sign"),), "one", quarter, point)
                for k in (1, 3, 4)
            ]
        else:
            raise ValueError(f"family one of R1 R2 R3 NEG, not {family!r}")
    return out


CONTROL = (
    Config("R1", (("thread4", "item"),), "one", "letter", "letter"),
    Config("R2", BOOK_BLOCKS, "first_rest", "letter", "letter"),
    Config("R3", SPAN_BLOCKS, "word", "letter", "letter"),
    Config("NEG", (("thread4", "sign"),), "one", "letter", "letter"),
)


@dataclass
class Text:
    """Words to read: per section the words as chains of the wheel's units, their lines, the words as written."""

    name: str
    sections: list[list[list[lattices.Chain]]]
    lines: list[list[int]]
    written: list[list[str]]
    words: list[list] | None = None


def manuscript_text(name: str) -> Text:
    """A page of his reading by paragraph, or by line (every line its own section)."""
    page, by = name.split(":")
    sections = rd.manuscript_sections(page)
    lines = rd.manuscript_lines(page)
    found = rd.manuscript_words(page)
    written = [[w.written for w in paragraph] for paragraph in found]
    if by == "paragraph":
        return Text(name, sections, lines, written, found)
    out_sections, out_lines, out_written, out_words = [], [], [], []
    for words, numbers, strings, sources_words in zip(sections, lines, written, found):
        for line in sorted(set(numbers)):
            keep = [k for k, n in enumerate(numbers) if n == line]
            out_sections.append([words[k] for k in keep])
            out_lines.append([0] * len(keep))
            out_written.append([strings[k] for k in keep])
            out_words.append([sources_words[k] for k in keep])
    return Text(name, out_sections, out_lines, out_written, out_words)


class Lab:
    """The wheel (drawn or dealt) with the three points and the centre, its books, pages and coverage."""

    def __init__(self, rings: dict | None = None) -> None:
        self.wheel = st.Wheel(fixed_cuts=True, points=POINTS, rings=rings, centre=True)
        self.wheel.add_spans()
        self.composer = st.Composer(self.wheel)
        self.books: dict[tuple, np.ndarray] = {}
        for block in COMPOUND_BLOCKS:
            self.books[("compound", block)] = self.compound(block)
        self.universe = rd.Universe.of(self.wheel)
        self.pages: dict[tuple, rd.Page] = {}

    def book(self, config: Config) -> np.ndarray:
        """[settings, 17, blocks x 12] (code books side by side) or [settings, R, rings x (R + 1)] (ring_span_book)."""
        key = (config.kind, config.blocks)
        if key in self.books:
            return self.books[key]
        if config.kind == "book":
            built = np.concatenate(
                [self.block_book(block) for block in config.blocks], axis=2
            )
        else:
            whole = self.span_rings()
            width = whole.shape[1] + 1
            index = [SPAN_BLOCKS.index(b) for b in config.blocks]
            built = np.concatenate(
                [whole[:, :, r * width : (r + 1) * width] for r in index], axis=2
            )
        self.books[key] = built
        return built

    def block_book(self, block: tuple[str, str]) -> np.ndarray:
        if block in COMPOUND_BLOCKS:
            return self.books[("compound", block)]
        return self.composer.codebook(st.Program("any", (block[0],), block[1]), "none")

    def compound(self, block: tuple[str, str]) -> np.ndarray:
        """
        One thread, two pieces written one after the other (I290: f66r line 4 from one position, qok from ring 1 up to
        the thread and eeody from ring 4 from it on): [settings, 17, 12] the joined piece, -1 where either part is.
        """
        books = [
            self.composer.codebook(st.Program("any", (step,), out), "none")
            for step, out in zip(block[0].split("&"), block[1].split("&"))
        ]
        names = {v: k for k, v in self.wheel.universe.items()}
        out = np.full(books[0].shape, -1, dtype=np.int64)
        alive = np.all([b >= 0 for b in books], axis=0)
        for at in zip(*np.nonzero(alive)):
            out[at] = self.wheel.piece(
                tuple(u for b in books for u in names[int(b[at])])
            )
        return out

    def span_rings(self) -> np.ndarray:
        key = ("span", SPAN_BLOCKS)
        if key not in self.books:
            programs = tuple(
                st.Program("any", (step,), out) for step, out in SPAN_BLOCKS
            )
            self.books[key] = self.composer.ring_span_book(programs, "none")
        return self.books[key]

    def page(self, text: Text, section: int | None = None) -> rd.Page:
        """The whole text (section None, for the coverage) or one section of it."""
        key = (text.name, id(text), section)
        if key not in self.pages:
            if section is None:
                self.pages[key] = rd.page_of(
                    self.universe, text.sections, lines=text.lines
                )
            else:
                self.pages[key] = rd.page_of(
                    self.universe, [text.sections[section]], lines=[text.lines[section]]
                )
        return self.pages[key]


@dataclass(frozen=True)
class Letter:
    """One letter of a word read: the sign of the row, its quarter and point, the block, the piece, a tie."""

    letter: int
    quarter: int
    point: int
    block: int
    piece: int
    tie: bool

    @property
    def place(self) -> int:
        return self.letter + st.QUARTER * self.quarter

    @property
    def thread(self) -> tuple[int, int]:
        return self.place, self.point


@dataclass
class Read:
    """A text read by a configuration: per section its setting (global index) and per word its letters (None a slip)."""

    config: Config
    text: Text
    settings: list[int]
    words: list[list[list[Letter] | None]]
    readings: list[int] = field(default_factory=list)


def read_text(
    lab: Lab,
    config: Config,
    text: Text,
    seed: int = TIE_SEED,
    readings: bool = True,
    only: tuple[int, ...] | None = None,
) -> Read:
    """
    Every section of the text read by the configuration's VM2 reader, the ties drawn by the seeded lottery. only: the
    settings the reader may take (I290_SETTINGS), the best of them by coverage as for all.
    """
    book = lab.book(config)
    rings = len(config.blocks)
    full = lab.page(text)
    coverage = rd.Coverage(lab.universe, full)
    if config.kind == "book":
        written = coverage.per_setting(book)
        k = K_BOOK
    else:
        paths = sp.chain_paths(coverage, book, rings, "free")
        by_word = paths[:, coverage.word_type] > 0
        written = np.stack(
            [
                by_word[:, a:b].sum(1)
                for a, b in zip(coverage.bounds, coverage.bounds[1:])
            ],
            axis=1,
        )
        k = K_SPAN
    rng = random.Random(seed)
    settings, words, counts = [], [], []
    for section in range(len(text.sections)):
        top = top_settings(written[:, section], k, only)
        sub = book[top]
        page = lab.page(text, section)
        machine = core.Machine(reader_of(config, len(top)), lab.universe.world(sub))
        got = core.sections(machine, page.built.lattice, page.text, "best")
        chosen = -1
        row = []
        for t in range(len(got.letters)):
            if got.letters[t] is None or got.way[t] == -2:
                row.append(None)
                continue
            state = machine.compiled.decode_state(got.path[t][0][0])
            chosen = top[state["T"]]
            row.append(
                relabel(
                    config,
                    machine.compiled,
                    sub[state["T"]],
                    got.letters[t],
                    got.path[t],
                    rng,
                )
            )
            if readings:
                ty = int(coverage.word_type[coverage.bounds[section] + t])
                counts.append(reader_readings(config, coverage, book[chosen], ty))
        settings.append(chosen)
        words.append(row)
    return Read(config, text, settings, words, counts)


def top_settings(
    written: np.ndarray, k: int, only: tuple[int, ...] | None = None
) -> list[int]:
    """The k settings that write most words of a section (among `only` when given), the first on a tie."""
    allowed = np.arange(len(written)) if only is None else np.array(only)
    order = np.argsort(-written[allowed], kind="stable")[:k]
    return [int(allowed[i]) for i in order]


def reader_of(config: Config, n_settings: int):
    if config.kind == "book":
        return rd.blocks_reader(
            n_settings,
            len(config.blocks),
            QUARTERS,
            len(POINTS),
            config.rule,
            config.quarter,
            config.point,
        )
    return sp.ring_copies_reader(
        n_settings,
        QUARTERS,
        len(POINTS),
        len(config.blocks),
        config.rule,
        config.quarter,
        config.point,
    )


def reader_readings(
    config: Config, coverage: rd.Coverage, table: np.ndarray, ty: int
) -> int:
    """The reader's letter sequences of a word type under the setting, every choice free (an upper bound)."""
    if config.kind == "book":
        return coverage.readings(table, ty)
    rule = {"one": "free", "free": "free", "word": "word", "section": "free"}[
        config.rule
    ]
    return sp.chain_readings(
        coverage, table, ty, QUARTERS * len(POINTS), len(config.blocks), rule
    )


def relabel(
    config: Config, compiled, table: np.ndarray, letters, path, rng: random.Random
) -> list[Letter]:
    """The VM's path of a word as letters with positions, one of the equal paths drawn by the lottery (module, Ties)."""
    states = [compiled.decode_state(step[0]) for step in path]
    if config.kind == "book":
        return relabel_book(config, table, letters, path, states, rng)
    return relabel_span(config, table, letters, path, states, rng)


def relabel_book(
    config: Config, table: np.ndarray, letters, path, states, rng: random.Random
) -> list[Letter]:
    nb, nq, npt = len(config.blocks), QUARTERS, len(POINTS)
    pieces, masks = [], []
    for i, (x, step, state) in enumerate(zip(letters, path, states)):
        ch = step[4]
        q = state["Q"] if config.quarter == "word" else ch % nq
        ch = ch // nq if config.quarter == "letter" else ch
        p = state["P"] if config.point == "word" else ch % npt
        ch = ch // npt if config.point == "letter" else ch
        b = vm_block(config, state, ch)
        piece = int(table[x, (b * nq + q) * npt + p])
        allowed = (table[x].reshape(nb, nq, npt) == piece).copy()
        if config.rule == "one":
            allowed[1:] = False
        elif config.rule == "section":
            allowed[np.arange(nb) != state["B"]] = False
        elif config.rule == "first_rest":
            allowed[np.arange(nb) != (state["A"] if i == 0 else state["Z"])] = False
        if not allowed[b, q, p]:
            raise ValueError(
                f"{config.name}: the VM's own position ({b}, {q}, {p}) does not write its piece"
            )
        pieces.append(piece)
        masks.append(allowed)
    held = (config.rule == "word", config.quarter == "word", config.point == "word")
    count = np.ones(tuple(n if h else 1 for n, h in zip((nb, nq, npt), held)))
    for m in masks:
        count = count * m.sum(
            axis=tuple(d for d in range(3) if not held[d]), keepdims=True
        )
    flat = count.reshape(-1)
    pick = rng.choices(range(len(flat)), weights=flat.tolist())[0]
    keep = np.zeros(count.shape, dtype=bool)
    keep.reshape(-1)[pick] = True
    valid = count > 0
    out = []
    for x, piece, m in zip(letters, pieces, masks):
        mine = np.argwhere(m & keep)
        b, q, p = (int(v) for v in mine[rng.randrange(len(mine))])
        tie = int((m & valid).sum()) > 1
        out.append(Letter(int(x), q, p, b, piece, tie))
    return out


def vm_block(config: Config, state: dict, rest: int) -> int:
    if config.rule == "one":
        return 0
    if config.rule == "free":
        return rest
    if config.rule in ("word", "section"):
        return state["B"]
    return state["A"] if state["F"] == 1 else state["Z"]


def relabel_span(
    config: Config, table: np.ndarray, letters, path, states, rng: random.Random
) -> list[Letter]:
    copies = QUARTERS * len(POINTS)
    rows = st.NP * copies
    width = rows + 1
    rings = len(config.blocks)
    n = len(letters)
    pieces, own = [], []
    for step, state in zip(path, states):
        m, b = step[4] % width, step[4] // width
        b = {"one": 0, "free": b}.get(config.rule, state.get("B", 0))
        row = state["N"]
        pieces.append(int(table[row, b * width + m]))
        own.append((row % copies, b))
    edges = []
    for i in range(n):
        here = table[np.arange(copies) + letters[i] * copies].reshape(
            copies, rings, width
        )
        if i + 1 < n:
            nxt = np.arange(copies) + letters[i + 1] * copies
            edges.append(here[:, :, nxt] == pieces[i])
        else:
            edges.append(here[:, :, rows] == pieces[i])
    quarter_of = np.arange(copies) // len(POINTS)
    point_of = np.arange(copies) % len(POINTS)
    held_values = itertools.product(
        range(QUARTERS) if config.quarter == "word" else [None],
        range(len(POINTS)) if config.point == "word" else [None],
        range(rings) if config.rule == "word" else [None],
    )
    options = []
    for hq, hp, hb in held_values:
        copy_ok = np.ones(copies, dtype=bool)
        if hq is not None:
            copy_ok &= quarter_of == hq
        if hp is not None:
            copy_ok &= point_of == hp
        ring_ok = np.ones(rings, dtype=bool)
        if config.rule == "one":
            ring_ok[1:] = False
        elif config.rule == "section":
            ring_ok[:] = np.arange(rings) == states[0]["B"]
        elif hb is not None:
            ring_ok[:] = np.arange(rings) == hb
        node_ok = copy_ok[:, None] & ring_ok[None, :]
        forward = [node_ok.astype(float)]
        for i in range(n - 1):
            moved = np.einsum("cb,cbd->d", forward[i], edges[i].astype(float))
            forward.append(moved[:, None] * node_ok)
        last = forward[-1] * edges[-1]
        total = float(last.sum())
        if total > 0:
            options.append((total, node_ok, forward))
    if not options:
        raise ValueError(f"{config.name}: no path writes the VM's own pieces")
    total, node_ok, forward = rng.choices(options, weights=[o[0] for o in options])[0]
    chosen = [None] * n
    weights = forward[-1] * edges[-1]
    for i in range(n - 1, -1, -1):
        flat = weights.reshape(-1)
        k = rng.choices(range(len(flat)), weights=flat.tolist())[0]
        chosen[i] = divmod(k, rings)
        if i:
            c_next = chosen[i][0]
            weights = forward[i - 1] * edges[i - 1][:, :, c_next]
    own_ok = (
        all(edges[i][own[i][0], own[i][1], own[i + 1][0]] for i in range(n - 1))
        and edges[-1][own[-1]]
    )
    if not own_ok:
        raise ValueError(f"{config.name}: the VM's own path does not write its pieces")
    ties = span_ties(options, edges, n, rings)
    return [
        Letter(
            int(x),
            int(c // len(POINTS)),
            int(c % len(POINTS)),
            int(b),
            pieces[i],
            ties[i],
        )
        for i, (x, (c, b)) in enumerate(zip(letters, chosen))
    ]


def span_ties(options, edges, n: int, rings: int) -> list[bool]:
    """Per letter whether more than one (copy, ring) lies on some path that writes the word's pieces."""
    seen = [np.zeros_like(options[0][1], dtype=bool) for _ in range(n)]
    for _, node_ok, forward in options:
        backward = [None] * n
        backward[n - 1] = edges[n - 1].astype(float)
        for i in range(n - 2, -1, -1):
            onward = (backward[i + 1] * node_ok).sum(axis=1)
            backward[i] = np.einsum("cbd,d->cb", edges[i].astype(float), onward)
        for i in range(n):
            seen[i] |= (forward[i] * backward[i]) > 0
    return [int(s.sum()) > 1 for s in seen]


def statistics(read: Read, wheel: st.Wheel, rng: random.Random | None = None) -> dict:
    """(a) to (d) of the module over a reading."""
    rng = rng or random.Random(0)
    pairs = shared = 0
    letter_steps, word_steps, letter_degrees, word_degrees = [], [], [], []
    point_h, quarter_h, block_h, weights = [], [], [], []
    for section in read.words:
        for a, b in itertools.pairwise(section):
            if a is None or b is None:
                continue
            pairs += 1
            shared += bool({x.thread for x in a} & {x.thread for x in b})
        for word in section:
            if word is None:
                continue
            for x, y in itertools.pairwise(word):
                letter_steps.append(step_class(x, y))
                letter_degrees.append(degree_bin(wheel, x, y))
        read_words = [w for w in section if w is not None]
        for a, b in itertools.pairwise(read_words):
            word_steps.append(step_class(a[-1], b[0]))
            word_degrees.append(degree_bin(wheel, a[-1], b[0]))
        letters = [x for w in read_words for x in w]
        if letters:
            weights.append(len(letters))
            point_h.append(entropy(collections.Counter(x.point for x in letters)))
            quarter_h.append(entropy(collections.Counter(x.quarter for x in letters)))
            block_h.append(entropy(collections.Counter(x.block for x in letters)))
    words = sum(len(s) for s in read.words)
    read_count = sum(w is not None for s in read.words for w in s)
    letters = [x for s in read.words for w in s if w is not None for x in w]
    mean = lambda values: (
        round(float(np.average(values, weights=weights)), 3) if weights else None
    )
    return {
        "a_shared": round(shared / pairs, 3) if pairs else None,
        "a_pairs": pairs,
        "a_chance": chance_shared(read, rng),
        "b_letter_entropy": entropy(collections.Counter(letter_steps)),
        "b_letter_mode": mode_share(letter_steps),
        "b_letter_degrees_entropy": entropy(collections.Counter(letter_degrees)),
        "b_word_entropy": entropy(collections.Counter(word_steps)),
        "b_word_mode": mode_share(word_steps),
        "b_word_degrees_entropy": entropy(collections.Counter(word_degrees)),
        "c_point_entropy": mean(point_h),
        "c_quarter_entropy": mean(quarter_h),
        "c_block_entropy": mean(block_h),
        "d_coverage": round(read_count / max(1, words), 3),
        "d_readings_median": float(np.median(read.readings)) if read.readings else None,
        "d_readings_one": (
            round(sum(r == 1 for r in read.readings) / len(read.readings), 3)
            if read.readings
            else None
        ),
        "d_ties": (
            round(sum(x.tie for x in letters) / len(letters), 3) if letters else None
        ),
        "words": words,
        "letters": len(letters),
    }


def step_class(x: Letter, y: Letter) -> tuple[int, int, bool]:
    return (y.quarter - x.quarter) % QUARTERS, y.point - x.point, x.block == y.block


def degree_bin(wheel: st.Wheel, x: Letter, y: Letter) -> int:
    cells = wheel.point_cells
    delta = (cells[y.point, y.place] - cells[x.point, x.place]) % angle_rings.CELLS
    return round(delta * st.PLACES / angle_rings.CELLS) % st.PLACES


def entropy(counts: collections.Counter) -> float | None:
    total = sum(counts.values())
    if not total:
        return None
    return round(sum(n / total * math.log2(total / n) for n in counts.values()), 3)


def mode_share(values: list) -> float | None:
    if not values:
        return None
    return round(collections.Counter(values).most_common(1)[0][1] / len(values), 3)


def chance_shared(read: Read, rng: random.Random) -> float | None:
    """(a) when every letter's quarter and point are drawn at random for the same letters (module)."""
    got = []
    for _ in range(CHANCE_DRAWS):
        pairs = shared = 0
        for section in read.words:
            drawn = [
                (
                    None
                    if w is None
                    else {
                        (
                            x.letter + st.QUARTER * rng.randrange(QUARTERS),
                            rng.randrange(len(POINTS)),
                        )
                        for x in w
                    }
                )
                for w in section
            ]
            for a, b in itertools.pairwise(drawn):
                if a is None or b is None:
                    continue
                pairs += 1
                shared += bool(a & b)
        if pairs:
            got.append(shared / pairs)
    return round(float(np.mean(got)), 3) if got else None


STRUCTURED_HIGH = ("a_shared", "b_letter_mode", "b_word_mode")
STRUCTURED_LOW = (
    "b_letter_entropy",
    "b_word_entropy",
    "c_point_entropy",
    "c_quarter_entropy",
    "c_block_entropy",
)


def against(observed: dict, draws: list[dict], keys: tuple[str, ...]) -> dict:
    """Per statistic the null's mean, sd, range and the rank p of the observed value (module, Nulls)."""
    out = {}
    for key in keys:
        x = observed.get(key)
        values = [d[key] for d in draws if d.get(key) is not None]
        if x is None or not values:
            continue
        if key in STRUCTURED_LOW:
            beyond = sum(v <= x for v in values)
        else:
            beyond = sum(v >= x for v in values)
        out[key] = {
            "observed": x,
            "null_mean": round(float(np.mean(values)), 3),
            "null_sd": round(float(np.std(values)), 3),
            "null_range": [round(min(values), 3), round(max(values), 3)],
            "p": round((1 + beyond) / (1 + len(values)), 3),
        }
    return out


NULL_KEYS = STRUCTURED_HIGH + STRUCTURED_LOW + ("d_coverage", "d_ties")
SHUFFLE_KEYS = ("a_shared", "b_word_entropy", "b_word_mode")


def measure_text(name: str, families: list[str], positions_path: str | None) -> None:
    """Every configuration of the families on the text; the representative of each family last, with its positions."""
    text = manuscript_text(name)
    lab = Lab()
    for family in families:
        best: tuple[float, Read, dict] | None = None
        for config in configs(family):
            got = read_text(lab, config, text)
            stats = statistics(got, lab.wheel)
            emit({"text": name, "config": config.name, **stats})
            if best is None or stats["d_coverage"] > best[0]:
                best = (stats["d_coverage"], got, stats)
        emit(
            {
                "text": name,
                "family": family,
                "representative": best[1].config.name,
                "d_coverage": best[0],
            }
        )
        if positions_path:
            with open(positions_path, "a") as out:
                out.writelines(
                    json.dumps(row) + "\n" for row in position_rows(lab, best[1])
                )


def position_rows(lab: Lab, read: Read) -> list[dict]:
    """The positions of a reading as data, one row per letter (the brief: the sequence of positions)."""
    out = []
    for k, (setting, words) in enumerate(zip(read.settings, read.words)):
        described = lab.wheel.settings[setting].describe() if setting >= 0 else None
        for w, (word, written) in enumerate(zip(words, read.text.written[k])):
            if word is None:
                out.append(
                    {
                        "text": read.text.name,
                        "config": read.config.name,
                        "section": k,
                        "word": w,
                        "written": written,
                        "read": False,
                    }
                )
                continue
            for i, x in enumerate(word):
                step, output = read.config.blocks[x.block]
                out.append(
                    {
                        "text": read.text.name,
                        "config": read.config.name,
                        "section": k,
                        "word": w,
                        "written": written,
                        "read": True,
                        "letter_index": i,
                        "setting": setting,
                        "setting_text": described,
                        "row_sign": lab.wheel.row[x.letter],
                        "place": x.place,
                        "quarter": x.quarter + 1,
                        "point": POINTS[x.point],
                        "ring": ring_name(step),
                        "output": output,
                        "piece": "".join(lab.universe.pieces[x.piece]),
                        "tie": x.tie,
                    }
                )
    return out


def ring_name(step: str) -> str:
    names = {"thread0": "centre arcs", "ray0": "centre rays"}
    return " and ".join(names.get(part, f"ring {part[-1]}") for part in step.split("&"))


def null_rows(name: str, config: Config, draws: int, shuffles: int) -> None:
    """The configuration on the text against the dealt wheel (a)-(d) and the shuffled words (a), (b)."""
    text = manuscript_text(name)
    lab = Lab()
    observed = statistics(read_text(lab, config, text), lab.wheel)
    emit({"text": name, "config": config.name, "observed": observed})
    dealt = []
    for draw in range(draws):
        null_lab = Lab(angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        dealt.append(
            statistics(
                read_text(null_lab, config, text, readings=False), null_lab.wheel
            )
        )
        print(
            json.dumps({"dealt draw": draw, "done": True}), file=sys.stderr, flush=True
        )
    emit(
        {
            "text": name,
            "config": config.name,
            "null": "dealt wheel",
            "draws": len(dealt),
            "against": against(observed, dealt, NULL_KEYS),
        }
    )
    shuffled = []
    for draw in range(shuffles):
        mixed = shuffled_text(text, random.Random(SHUFFLE_SEED + draw))
        shuffled.append(
            statistics(read_text(lab, config, mixed, readings=False), lab.wheel)
        )
    emit(
        {
            "text": name,
            "config": config.name,
            "null": "shuffled words",
            "draws": len(shuffled),
            "against": against(observed, shuffled, SHUFFLE_KEYS),
        }
    )


def shuffled_text(text: Text, rng: random.Random) -> Text:
    """The words of every section in another order (their lines with them)."""
    sections, lines, written = [], [], []
    for words, numbers, strings in zip(text.sections, text.lines, text.written):
        order = list(range(len(words)))
        rng.shuffle(order)
        sections.append([words[k] for k in order])
        lines.append([0] * len(order))
        written.append([strings[k] for k in order])
    return Text(text.name + ":shuffled", sections, lines, written)


def control() -> None:
    """The plants held and random of every CONTROL configuration (module, Control), read back against their nulls."""
    lab = Lab()
    lengths = sv.page_lengths("f58r")
    plain = sv.latin()
    for config in CONTROL:
        for policy in ("held", "random"):
            plant = write_plant(lab, config, lengths, plain, policy, PLANT_SEED)
            got = read_text(lab, config, plant.text)
            observed = statistics(got, lab.wheel)
            truth = statistics(plant.truth, lab.wheel)
            emit(
                {
                    "control": config.name,
                    "policy": policy,
                    "left_out": plant.left_out,
                    "truth": truth,
                    "read": observed,
                }
            )
            dealt = []
            for draw in range(CONTROL_DRAWS):
                null_lab = Lab(angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
                dealt.append(
                    statistics(
                        read_text(null_lab, config, plant.text, readings=False),
                        null_lab.wheel,
                    )
                )
            shuffled = [
                statistics(
                    read_text(
                        lab,
                        config,
                        shuffled_text(plant.text, random.Random(SHUFFLE_SEED + d)),
                        readings=False,
                    ),
                    lab.wheel,
                )
                for d in range(SHUFFLES)
            ]
            emit(
                {
                    "control": config.name,
                    "policy": policy,
                    "null": "dealt wheel",
                    "draws": CONTROL_DRAWS,
                    "against": against(observed, dealt, NULL_KEYS),
                }
            )
            emit(
                {
                    "control": config.name,
                    "policy": policy,
                    "null": "shuffled words",
                    "draws": SHUFFLES,
                    "against": against(observed, shuffled, SHUFFLE_KEYS),
                }
            )


@dataclass
class Plant:
    """A plant: the text as written, the positions the scribe took (a Read of the truth), the letters left out."""

    text: Text
    truth: Read
    left_out: float


def write_plant(
    lab: Lab,
    config: Config,
    lengths: list[list[int]],
    plain: list[int],
    policy: str,
    seed: int,
) -> Plant:
    """
    Latin (17 classes, through a random permutation onto the row's signs) written through the configuration's book,
    one random setting per paragraph that writes every letter, the words shaped by the glyph lengths: the scribe's
    position by the policy (module, Control); PLANT_ERRORS of the words with one local slip (a unit replaced by another
    of the page's units, or dropped). The rules and scopes of the configuration hold for the scribe too.

    Raises:
        ValueError: An unknown policy, or a book without a setting that writes every letter.
    """
    if policy not in ("held", "random"):
        raise ValueError(f"policy held or random, not {policy!r}")

    rng = random.Random(seed)
    permutation = np.random.default_rng(seed).permutation(st.NP)
    book = lab.book(config)
    alive = writes_every_letter(config, book)
    if not alive:
        raise ValueError(f"{config.name}: no setting writes every letter")
    scribe = Scribe(config, rng, policy, [int(permutation[x]) for x in plain])
    sections, truth_words, settings, written = [], [], [], []
    left = done = 0
    for paragraph in lengths:
        setting = rng.choice(alive)
        settings.append(setting)
        scribe.start_section()
        words, truth, strings = [], [], []
        for length in paragraph:
            units, letters, lost = scribe.word(book[setting], length, lab.universe)
            left += lost
            done += len(letters)
            if rng.random() < PLANT_ERRORS:
                units = miswritten(units, rng)
            words.append([lattices.chain_of_units(tuple(units))])
            truth.append(letters or None)
            strings.append("".join(units))
        sections.append(words)
        truth_words.append(truth)
        written.append(strings)
    text = Text(
        f"plant:{config.name}:{policy}",
        sections,
        [[0] * len(s) for s in sections],
        written,
    )
    return Plant(
        text,
        Read(config, text, settings, truth_words),
        round(left / max(1, left + done), 3),
    )


def writes_every_letter(config: Config, book: np.ndarray) -> list[int]:
    if config.kind == "book":
        return [int(s) for s in np.flatnonzero((book >= 0).any(2).all(1))]
    copies = QUARTERS * len(POINTS)
    letters = (book >= 0).any(2).reshape(book.shape[0], st.NP, copies).any(2)
    return [int(s) for s in np.flatnonzero(letters.all(1))]


def miswritten(units: list[str], rng: random.Random) -> list[str]:
    """One local slip of the scribe: a unit replaced by another unit of the word, or dropped (voynich-dev, plants)."""
    k = rng.randrange(len(units))
    if rng.random() < 0.5 and len(units) > 1:
        return units[:k] + units[k + 1 :]
    return units[:k] + [rng.choice(units)] + units[k + 1 :]


class Scribe:
    """
    The plant's scribe: the position he keeps (policy held) or draws (policy random), within the rules and scopes. He
    reads the plain letters one ahead (a span runs to the next letter's thread); a letter he cannot write is left out.
    """

    def __init__(
        self, config: Config, rng: random.Random, policy: str, plain: list[int]
    ) -> None:
        self.config = config
        self.rng = rng
        self.policy = policy
        self.plain = plain
        self.at = 0
        self.blocks = len(config.blocks)
        self.kept = (
            rng.randrange(QUARTERS),
            rng.randrange(len(POINTS)),
            rng.randrange(self.blocks),
        )
        self.count = 0
        self.section: dict[str, int] = {}

    def take(self) -> int:
        """
        The next plain letter.

        Raises:
            ValueError: The plain text ran out.
        """
        if self.at >= len(self.plain):
            raise ValueError(f"the plain text ran out after {self.at} letters")
        self.at += 1
        return self.plain[self.at - 1]

    def peek(self) -> int:
        if self.at >= len(self.plain):
            raise ValueError(f"the plain text ran out after {self.at} letters")
        return self.plain[self.at]

    def start_section(self) -> None:
        self.count = 0
        self.section = {key: self.rng.randrange(self.blocks) for key in ("B", "A", "Z")}
        if self.policy == "held":
            self.section["B"] = self.section["A"] = self.kept[2]

    def word_values(self) -> tuple[int, int, int]:
        """The quarter, point and block of the word: kept and moved a quarter every HOLD_WORDS words, or drawn."""
        self.count += 1
        if self.policy == "random":
            return (
                self.rng.randrange(QUARTERS),
                self.rng.randrange(len(POINTS)),
                self.rng.randrange(self.blocks),
            )
        if self.count > 1 and (self.count - 1) % HOLD_WORDS == 0:
            self.kept = ((self.kept[0] + 1) % QUARTERS, self.kept[1], self.kept[2])
        return self.kept

    def allowed_blocks(self, index: int, word_block: int) -> list[int]:
        rule = self.config.rule
        if rule == "one":
            return [0]
        if rule == "section":
            return [self.section["B"]]
        if rule == "first_rest":
            return [self.section["A"] if index == 0 else self.section["Z"]]
        if rule == "word":
            return [word_block]
        return list(range(self.blocks))

    def copies_of(self, values: tuple[int, int, int]) -> list[tuple[int, int]]:
        """The (quarter, point) a letter of the word may take: the word's own where a scope is the word."""
        quarters = (
            [values[0]] if self.config.quarter == "word" else list(range(QUARTERS))
        )
        points = (
            [values[1]] if self.config.point == "word" else list(range(len(POINTS)))
        )
        return [(q, p) for q in quarters for p in points]

    def pick(self, candidates: list, kept):
        if not candidates:
            return None
        if self.policy == "held" and kept in candidates:
            return kept
        return self.rng.choice(candidates)

    def word(
        self, table: np.ndarray, length: int, universe: rd.Universe
    ) -> tuple[list[str], list[Letter], int]:
        values = self.word_values()
        if self.config.kind == "book":
            return self.book_word(table, length, universe, values)
        return self.span_word(table, length, universe, values)

    def book_word(
        self, table, length, universe, values
    ) -> tuple[list[str], list[Letter], int]:
        nq, npt = QUARTERS, len(POINTS)
        units: list[str] = []
        letters: list[Letter] = []
        lost = 0
        while len(units) < length:
            x = self.take()
            candidates = [
                (b, q, p)
                for b in self.allowed_blocks(len(letters), values[2])
                for q, p in self.copies_of(values)
                if table[x, (b * nq + q) * npt + p] >= 0
            ]
            chosen = self.pick(candidates, (values[2], values[0], values[1]))
            if chosen is None:
                lost += 1
                continue
            b, q, p = chosen
            piece = int(table[x, (b * nq + q) * npt + p])
            units += list(universe.pieces[piece])
            letters.append(Letter(x, q, p, b, piece, False))
        return units, letters, lost

    def span_word(
        self, table, length, universe, values
    ) -> tuple[list[str], list[Letter], int]:
        """
        A word of spans: the thread of every letter on a copy; the span to the next letter's thread, or the tail when
        it reaches the word's length (or no span can be written) and the word closes; the next letter then starts the
        next word. A letter whose thread has neither is left out and the next one starts afresh (the reader then loses
        the word, spans.write_copies).
        """
        npt = len(POINTS)
        copies = QUARTERS * npt
        rows = st.NP * copies
        width = rows + 1
        allowed = [q * npt + p for q, p in self.copies_of(values)]
        kept = values[0] * npt + values[1]
        units: list[str] = []
        letters: list[Letter] = []
        lost = 0
        copy = None
        while True:
            x = self.take()
            if copy is None:
                copy = self.pick(
                    [c for c in allowed if (table[x * copies + c] >= 0).any()], kept
                )
                if copy is None:
                    lost += 1
                    continue
            row = x * copies + copy
            blocks = self.allowed_blocks(len(letters), values[2])
            y = self.peek()
            spans = [
                (b, c)
                for b in blocks
                for c in allowed
                if table[row, b * width + y * copies + c] >= 0
            ]
            step = self.pick(spans, (values[2], kept))
            tails = [b for b in blocks if table[row, b * width + rows] >= 0]
            tail = self.pick(tails, values[2])
            span_piece = (
                int(table[row, step[0] * width + y * copies + step[1]]) if step else -1
            )
            tail_piece = (
                int(table[row, tail * width + rows]) if tail is not None else -1
            )
            reach = len(units) + max(
                len(universe.pieces[span_piece]) if step else 0,
                len(universe.pieces[tail_piece]) if tail is not None else 0,
            )
            if tail is not None and (step is None or reach >= length):
                units += list(universe.pieces[tail_piece])
                letters.append(
                    Letter(x, copy // npt, copy % npt, tail, tail_piece, False)
                )
                return units, letters, lost
            if step is None:
                lost += 1
                copy = None
                continue
            units += list(universe.pieces[span_piece])
            letters.append(
                Letter(x, copy // npt, copy % npt, step[0], span_piece, False)
            )
            copy = step[1]


RULE_KS = (1, 2, 3, 4, 5, 6, 7, 8, "line")
RULE_STEPS = (1, -1, 17, -17, 34)
RULE_DRAWS = 20
RULE_SHUFFLES = 20
TRUE_RULE = (HOLD_WORDS, 17)
RULE_CONFIGS = {
    "R1": [
        Config("R1", (block,), "one", "rule", "rule")
        for block in BOOK_BLOCKS + (I290_BLOCK,)
    ],
    "R2": [
        Config("R2", BOOK_BLOCKS, rule, "rule", "rule") for rule in ("word", "section")
    ]
    + [Config("R2", I290_PAIR, "first_rest", "rule", "rule")],
    "R3": [Config("R3", (block,), "one", "rule", "rule") for block in SPAN_BLOCKS]
    + [Config("R3", SPAN_BLOCKS, rule, "rule", "rule") for rule in ("word", "section")],
}
RULE_CONTROL = (
    Config("R1", (I290_BLOCK,), "one", "rule", "rule"),
    Config("R2", I290_PAIR, "first_rest", "rule", "rule"),
    Config("R3", SPAN_BLOCKS, "word", "rule", "rule"),
)


@dataclass(frozen=True)
class Rule:
    """
    The scribe's rule of the offset: O held for k words (or a line) and moved by `step` places; k None: never moved.
    """

    k: int | str | None
    step: int

    @property
    def name(self) -> str:
        return "static" if self.k is None else f"k={self.k} step={self.step:+d}"

    def blocks(self, lines: list[int]) -> np.ndarray:
        """Per word of a section the number of moves before it (its words' lines given)."""
        n = len(lines)
        if self.k is None:
            return np.zeros(n, dtype=np.int64)
        if self.k == "line":
            return np.unique(np.asarray(lines), return_inverse=True)[1].astype(np.int64)
        return np.arange(n, dtype=np.int64) // int(self.k)

    def go(self, lines: list[int]) -> np.ndarray:
        """Per word whether the offset moves before it (WORD0's input)."""
        b = self.blocks(lines)
        return np.concatenate([[0], (np.diff(b) > 0).astype(np.int64)])


def all_rules() -> list[Rule]:
    return [Rule(None, 0)] + [Rule(k, s) for k in RULE_KS for s in RULE_STEPS]


def offset_tables(config: Config, sub: np.ndarray) -> np.ndarray:
    """
    Code books: [K, 68 offsets, points, 17 letters, blocks] the piece of letter x at offset O (its thread on the place
    (x + O) mod 68) with point P; span books: [K, 68, points, 17, rings, 18] the run from that thread to the next
    letter's (column 17 the tail).
    """
    npt = len(POINTS)
    place = (np.arange(st.NP)[None, :] + np.arange(st.PLACES)[:, None]) % st.PLACES
    sign, quarter = place % st.NP, place // st.NP
    points = np.arange(npt)
    nb = len(config.blocks)
    if config.kind == "book":
        cols = (
            np.arange(nb)[None, None, None, :] * QUARTERS + quarter[:, None, :, None]
        ) * npt + points[None, :, None, None]
        return sub[:, sign[:, None, :, None], cols]
    copies = QUARTERS * npt
    rows = st.NP * copies
    width = rows + 1
    row = (sign * copies + quarter * npt)[:, None, :] + points[None, :, None]
    target = np.concatenate([row, np.full((st.PLACES, npt, 1), rows)], axis=2)
    cols = (
        np.arange(nb)[None, None, None, :, None] * width + target[:, :, None, None, :]
    )
    return sub[:, row[:, :, :, None, None], cols]


def writable(
    config: Config, coverage: rd.Coverage, table: np.ndarray, types: np.ndarray
) -> np.ndarray:
    """
    [K, X, 68, points, types] whether the word types (letters free) can be written at an offset and point: X = 1, or
    the blocks of a rule `section`, or the pairs (A, Z) of `first_rest`.
    """
    k, n_off, npt = table.shape[:3]
    nb = len(config.blocks)
    flat = table.reshape(k * n_off * npt, *table.shape[3:])
    if config.kind == "book":
        if config.rule in ("one", "free"):
            got = coverage.written(flat)[:, types][None]
        elif config.rule == "word":
            got = np.any(
                [coverage.written(flat[:, :, [b]])[:, types] for b in range(nb)], axis=0
            )[None]
        elif config.rule == "section":
            got = np.stack(
                [coverage.written(flat[:, :, [b]])[:, types] for b in range(nb)]
            )
        else:
            got = first_rest_written(coverage, flat, types)
        x = got.shape[0]
        return got.reshape(x, k, n_off, npt, len(types)).transpose(1, 0, 2, 3, 4)
    spans = flat.reshape(flat.shape[0], st.NP, nb * (st.NP + 1))
    rule = {"one": "free"}.get(config.rule, config.rule)
    paths = sp.chain_paths(coverage, spans, nb, rule)[:, types] > 0
    x = nb if rule == "section" else 1
    return paths.reshape(x, k, n_off, npt, len(types)).transpose(1, 0, 2, 3, 4)


def first_rest_written(
    coverage: rd.Coverage, flat: np.ndarray, types: np.ndarray
) -> np.ndarray:
    """[A x Z, settings, types]: the first piece of the word from block A, every later one from block Z."""
    settings, _, nb = flat.shape
    has = np.zeros((settings, nb, coverage.size), dtype=bool)
    s, x, b = np.nonzero(flat >= 0)
    has[s, b, flat[s, x, b]] = True
    out = np.zeros((nb, nb, settings, len(types)), dtype=bool)
    for j, ty in enumerate(types.tolist()):
        end, spans = coverage.types[ty]
        reach = np.zeros((settings, nb, nb, end + 1), dtype=bool)
        for a, b2, piece in sorted(spans):
            if a == 0:
                reach[:, :, :, b2] |= has[:, :, None, piece]
            elif reach[:, :, :, a].any():
                reach[:, :, :, b2] |= reach[:, :, :, a] & has[:, None, :, piece]
        out[:, :, :, j] = reach[:, :, :, end].transpose(1, 2, 0)
    return out.reshape(nb * nb, settings, len(types))


@dataclass
class Scan:
    """Per rule the words written (best start per section), the best starts of every section and their ties."""

    coverage: dict[Rule, float]
    best: dict[Rule, list[tuple]]
    tied: dict[Rule, list[int]]
    at: dict[Rule, list[tuple]] = field(default_factory=dict)


def scan_rules(
    config: Config,
    sections: list[tuple[np.ndarray, list[int], list[int]]],
    rules: list[Rule],
) -> Scan:
    """
    The rules over the sections; sections: per section W [K, X, 68, points, words] (writable per word in its order),
    the words' lines and the K settings. The best start (setting, X, O, P) per section by words written.
    """
    total = sum(w.shape[-1] for w, _, _ in sections)
    coverage, best, tied, where = {}, {}, {}, {}
    for rule in rules:
        written, starts, ties, index = 0, [], [], []
        for w, lines, top in sections:
            shift = (rule.step * rule.blocks(lines)) % st.PLACES
            acc = np.zeros(w.shape[:-1])
            for d in np.unique(shift).tolist():
                acc += np.roll(w[..., shift == d].sum(-1), -d, axis=2)
            peak = acc.max()
            written += peak
            at = np.unravel_index(int(np.argmax(acc)), acc.shape)
            starts.append((top[at[0]], *(int(v) for v in at[1:])))
            index.append(tuple(int(v) for v in at))
            ties.append(int((acc == peak).sum()))
        coverage[rule] = written / max(1, total)
        best[rule] = starts
        tied[rule] = ties
        where[rule] = index
    return Scan(coverage, best, tied, where)


def rule_sections(
    lab: Lab, config: Config, text: Text, only=None
) -> list[tuple[np.ndarray, list[int], list[int]]]:
    """Per section of the text: W of writable() for its words, their lines, the K settings (by the free ceiling)."""
    book = lab.book(config)
    coverage = rd.Coverage(lab.universe, lab.page(text))
    if config.kind == "book":
        free = coverage.per_setting(book)
    else:
        paths = sp.chain_paths(coverage, book, len(config.blocks), "free") > 0
        by_word = paths[:, coverage.word_type]
        free = np.stack(
            [by_word[:, a:b].sum(1) for a, b in itertools.pairwise(coverage.bounds)],
            axis=1,
        )
    out = []
    for k in range(len(text.sections)):
        top = top_settings(
            free[:, k], K_BOOK if config.kind == "book" else K_SPAN, only
        )
        words = coverage.word_type[coverage.bounds[k] : coverage.bounds[k + 1]]
        types, inverse = np.unique(words, return_inverse=True)
        w = writable(config, coverage, offset_tables(config, book[top]), types)
        out.append((w[..., inverse], text.lines[k], top))
    return out


def family_scan(
    lab: Lab, family: list[Config], text: Text, rules: list[Rule]
) -> dict[Config, Scan]:
    return {
        config: scan_rules(config, rule_sections(lab, config, text), rules)
        for config in family
    }


def shuffled_sections(sections, rng: random.Random):
    """The words of every section in another order (the null of the order: the rule depends on it)."""
    out = []
    for w, lines, top in sections:
        order = list(range(w.shape[-1]))
        rng.shuffle(order)
        out.append((w[..., order], [lines[i] for i in order], top))
    return out


def ranked(scans: dict[Config, Scan]) -> list[tuple[float, Config, Rule]]:
    return sorted(
        (
            (scan.coverage[rule], config, rule)
            for config, scan in scans.items()
            for rule in scan.coverage
        ),
        key=lambda x: -x[0],
    )


def rule_rows(
    lab: Lab,
    name: str,
    text: Text,
    family: str,
    configs_of: list[Config],
    truth: tuple[Config, Rule] | None = None,
    draws: int = RULE_DRAWS,
    shuffles: int = RULE_SHUFFLES,
) -> None:
    """
    The rules of one family on a text: per configuration the rules by coverage; the family's best (configuration, rule)
    against the dealt wheel (the best of the same family on every draw) and the shuffled words (the best of the same
    family on every shuffle); truth (a plant): the rank of the true rule.
    """
    rules = all_rules()
    sections = {config: rule_sections(lab, config, text) for config in configs_of}
    scans = {
        config: scan_rules(config, secs, rules) for config, secs in sections.items()
    }
    order = ranked(scans)
    best_cov, best_config, best_rule = order[0]
    for config, scan in scans.items():
        listed = sorted(scan.coverage.items(), key=lambda x: -x[1])
        emit(
            {
                "text": name,
                "family": family,
                "config": config.name,
                "static": round(scan.coverage[Rule(None, 0)], 3),
                "top": [[rule.name, round(c, 3)] for rule, c in listed[:6]],
            }
        )
    row = {
        "text": name,
        "family": family,
        "best": [best_config.name, best_rule.name, round(best_cov, 3)],
        "static_of_best_config": round(scans[best_config].coverage[Rule(None, 0)], 3),
        "section_ties_of_best": scans[best_config].tied[best_rule],
    }
    if truth is not None:
        config, rule = truth
        within = sorted(scans[config].coverage.items(), key=lambda x: -x[1])
        cov = scans[config].coverage[rule]
        row["truth"] = [config.name, rule.name, round(cov, 3)]
        row["truth_rank_in_config"] = 1 + sum(c > cov for _, c in within)
        row["truth_tied_in_config"] = sum(c == cov for _, c in within)
        row["truth_rank_in_family"] = 1 + sum(c > cov for c, _, _ in order)
        row["static_of_truth_config"] = round(scans[config].coverage[Rule(None, 0)], 3)
    emit(row)
    shuffled = []
    for draw in range(shuffles):
        rng = random.Random(SHUFFLE_SEED + draw)
        mixed = {
            config: scan_rules(config, shuffled_sections(secs, rng), rules)
            for config, secs in sections.items()
        }
        shuffled.append(ranked(mixed)[0][0])
    dealt = []
    for draw in range(draws):
        null_lab = Lab(angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        scans_null = {
            config: scan_rules(config, rule_sections(null_lab, config, text), rules)
            for config in configs_of
        }
        dealt.append(ranked(scans_null)[0][0])
        print(
            json.dumps({"family": family, "dealt draw": draw, "done": True}),
            file=sys.stderr,
            flush=True,
        )
    emit(
        {
            "text": name,
            "family": family,
            "best_coverage": round(best_cov, 3),
            "dealt": summary_of(best_cov, dealt),
            "shuffled": summary_of(best_cov, shuffled),
        }
    )


def summary_of(x: float, values: list[float]) -> dict:
    return {
        "mean": round(float(np.mean(values)), 3),
        "max": round(max(values), 3),
        "p": round((1 + sum(v >= x for v in values)) / (1 + len(values)), 3),
        "draws": len(values),
    }


@dataclass(frozen=True)
class Placed:
    """A letter read under a rule: the letter, the offset and point of its thread, the block, the piece, a tie."""

    letter: int
    offset: int
    point: int
    block: int
    piece: int
    tie: bool

    @property
    def place(self) -> int:
        return (self.letter + self.offset) % st.PLACES


@dataclass
class RuleRead:
    """A text read under a rule: per section the setting, the words (None a slip), the readings per word read."""

    config: Config
    rule: Rule
    text: Text
    settings: list[int]
    words: list[list[list[Placed] | None]]
    readings: list[int]


def read_rule(lab: Lab, config: Config, rule: Rule, text: Text, only=None) -> RuleRead:
    """
    The text read by the configuration's VM2 reader under the rule (reading.offset_reader, spans.offset_span_reader):
    every (setting, point) of a section as holes, the best section value kept (the first on a tie); the step a hole,
    its moments WORD0's input; per letter its offset, point, block and piece out of the best path; the reader's
    readings of every word read under its state (Coverage.readings, spans.chain_readings over the offset tables); a tie
    where another block allowed writes the same piece.
    """
    book = lab.book(config)
    coverage = rd.Coverage(lab.universe, lab.page(text))
    nb, npt = len(config.blocks), len(POINTS)
    sections = rule_sections(lab, config, text, only)
    settings, words, counts = [], [], []
    for k, (_, lines, top) in enumerate(sections):
        sub = book[top]
        table = offset_tables(config, sub)
        if config.kind == "book":
            program = rd.offset_reader(len(top), nb, npt, config.rule)
        else:
            program = sp.offset_span_reader(len(top), npt, nb, config.rule)
        page = lab.page(text, k)
        machine = core.Machine(program, lab.universe.world(sub))
        best = None
        for t, p in itertools.product(range(len(top)), range(npt)):
            core_text = dataclasses.replace(
                page.text,
                holes=np.tile(
                    np.array([[t, p, rule.step % st.PLACES]], dtype=np.int32),
                    (len(page.text.holes), 1),
                ),
                w0_inputs=rule.go(lines)[:, None].astype(np.int32),
            )
            got = core.sections(machine, page.built.lattice, core_text, "best")
            if best is None or got.section_value[0] > best[0].section_value[0]:
                best = (got, t, p)
        got, t, p = best
        row = []
        for w in range(len(got.letters)):
            if got.letters[w] is None or got.way[w] == -2:
                row.append(None)
                continue
            word = []
            for x, step in zip(got.letters[w], got.path[w]):
                state = program.decode_state(step[0])
                here = table[t, state["O"], p, x]
                if config.kind == "book":
                    b = vm_block(config, state, step[4])
                    piece = int(here[b])
                    allowed = (
                        [b]
                        if config.rule in ("one", "section", "first_rest")
                        else range(nb)
                    )
                    tie = sum(int(here[c]) == piece for c in allowed) > 1
                else:
                    m, b = step[4] % (st.NP + 1), step[4] // (st.NP + 1)
                    b = {"one": 0, "free": b}.get(config.rule, state.get("B", 0))
                    piece = int(here[b, m])
                    allowed = range(nb) if config.rule in ("free", "word") else [b]
                    tie = sum(int(here[c, m]) == piece for c in allowed) > 1
                word.append(Placed(int(x), state["O"], p, b, piece, tie))
            row.append(word)
            ty = int(coverage.word_type[coverage.bounds[k] + w])
            counts.append(
                rule_readings(config, coverage, table[t, word[0].offset, p], ty, word)
            )
        settings.append(top[t] if any(x is not None for x in row) else -1)
        words.append(row)
    return RuleRead(config, rule, text, settings, words, counts)


def rule_readings(
    config: Config,
    coverage: rd.Coverage,
    table: np.ndarray,
    ty: int,
    word: list[Placed],
) -> int:
    """The reader's letter sequences of a word type at its offset and point (blocks as the rule lets them)."""
    blocks = sorted({x.block for x in word})
    if config.kind == "book":
        if config.rule in ("free", "word"):
            return coverage.readings(table, ty)
        if config.rule == "first_rest":
            return coverage.readings(table[:, blocks], ty)
        return coverage.readings(table[:, blocks[:1]], ty)
    nb = len(config.blocks)
    spans = table.reshape(st.NP, nb * (st.NP + 1))
    if config.rule in ("free", "word"):
        return sp.chain_readings(coverage, spans, ty, 1, nb, config.rule)
    b = blocks[0]
    return sp.chain_readings(
        coverage, spans[:, b * (st.NP + 1) : (b + 1) * (st.NP + 1)], ty, 1
    )


def rule_statistics(read: RuleRead) -> dict:
    """Coverage, readings per word, ties, and the share of neighbouring words read on one offset (the rule's (a))."""
    letters = [x for s in read.words for w in s if w is not None for x in w]
    words = sum(len(s) for s in read.words)
    done = sum(w is not None for s in read.words for w in s)
    pairs = shared = 0
    for section in read.words:
        for a, b in itertools.pairwise(section):
            if a is None or b is None:
                continue
            pairs += 1
            shared += bool(
                {(x.place, x.point) for x in a} & {(x.place, x.point) for x in b}
            )
    return {
        "coverage": round(done / max(1, words), 3),
        "readings_median": float(np.median(read.readings)) if read.readings else None,
        "readings_one": (
            round(sum(r == 1 for r in read.readings) / len(read.readings), 3)
            if read.readings
            else None
        ),
        "ties": (
            round(sum(x.tie for x in letters) / len(letters), 3) if letters else None
        ),
        "a_shared": round(shared / pairs, 3) if pairs else None,
    }


def rules_read_rows(
    name: str, config: Config, rule: Rule, positions_path: str | None
) -> None:
    """
    The text read by the VM under the rule against the same configuration read freely (every choice per letter): the
    coverage, the readings per word, the ties; the positions of the rule's reading as JSONL (one row per letter).
    """
    lab = Lab()
    text = manuscript_text(name)
    ruled = read_rule(lab, config, rule, text)
    free = Config(config.family, config.blocks, config.rule, "letter", "letter")
    loose = statistics(read_text(lab, free, text), lab.wheel)
    emit(
        {
            "text": name,
            "config": config.name,
            "rule": rule.name,
            "under_rule": rule_statistics(ruled),
            "free": {
                "coverage": loose["d_coverage"],
                "readings_median": loose["d_readings_median"],
                "readings_one": loose["d_readings_one"],
                "ties": loose["d_ties"],
                "a_shared": loose["a_shared"],
            },
        }
    )
    emit(
        {
            "text": name,
            "config": config.name,
            "rule": rule.name,
            "classes": word_classes(ruled),
        }
    )
    if positions_path:
        with open(positions_path, "a") as out:
            out.writelines(json.dumps(row) + "\n" for row in placed_rows(lab, ruled))


WORD_CLASSES = {
    "qo-": lambda w, first, last: w.startswith("qo"),
    "ch-/sh-": lambda w, first, last: w.startswith(("ch", "sh")),
    "bench": lambda w, first, last: any(b in w for b in ("ckh", "cth", "cph", "cfh")),
    "line start": lambda w, first, last: first,
    "line end": lambda w, first, last: last,
    "short (<= 3 glyphs)": lambda w, first, last: len(sv.glyphs_of(w)) <= 3,
    "long (>= 7 glyphs)": lambda w, first, last: len(sv.glyphs_of(w)) >= 7,
}


def word_classes(read: RuleRead) -> dict:
    """Which words the rule writes: per class (WORD_CLASSES) the words and the share written; the words both ways."""
    rows = []
    for k, words in enumerate(read.words):
        lines = read.text.lines[k]
        for w, (word, written) in enumerate(zip(words, read.text.written[k])):
            first = w == 0 or lines[w] != lines[w - 1]
            last = w == len(words) - 1 or lines[w] != lines[w + 1]
            rows.append((written, word is not None, first, last))
    out = {
        "all": {
            "words": len(rows),
            "written": round(sum(r[1] for r in rows) / max(1, len(rows)), 3),
        }
    }
    for name, test in WORD_CLASSES.items():
        mine = [r for r in rows if test(r[0], r[2], r[3])]
        if mine:
            out[name] = {
                "words": len(mine),
                "written": round(sum(r[1] for r in mine) / len(mine), 3),
            }
    written = collections.Counter(r[0] for r in rows if r[1])
    missed = collections.Counter(r[0] for r in rows if not r[1])
    out["written_words"] = [w for w, _ in written.most_common(40)]
    out["missed_words"] = [w for w, _ in missed.most_common(40)]
    return out


def placed_rows(lab: Lab, read: RuleRead) -> list[dict]:
    """The positions of a reading under a rule as data, one row per letter (the brief: the sequence of positions)."""
    out = []
    for k, (setting, words) in enumerate(zip(read.settings, read.words)):
        for w, (word, written) in enumerate(zip(words, read.text.written[k])):
            base = {
                "text": read.text.name,
                "config": read.config.name,
                "rule": read.rule.name,
                "section": k,
                "word": w,
                "written": written,
            }
            if word is None:
                out.append(base | {"read": False})
                continue
            for i, x in enumerate(word):
                step, output = read.config.blocks[x.block]
                out.append(
                    base
                    | {
                        "read": True,
                        "letter_index": i,
                        "setting": setting,
                        "setting_text": lab.wheel.settings[setting].describe(),
                        "letter": lab.wheel.row[x.letter],
                        "offset": x.offset,
                        "row_sign": lab.wheel.row[x.place % st.NP],
                        "place": x.place,
                        "quarter": x.place // st.NP + 1,
                        "point": POINTS[x.point],
                        "ring": ring_name(step),
                        "output": output,
                        "piece": "".join(lab.universe.pieces[x.piece]),
                        "tie": x.tie,
                    }
                )
    return out


GREEDY_DRAWS = 50


def covered(w: np.ndarray, lines: list[int], rule: Rule, at: tuple) -> np.ndarray:
    """Per word of a section whether the rule writes it from the start `at` (indices of W: setting, X, O, point)."""
    shift = (rule.step * rule.blocks(lines)) % st.PLACES
    t, x, offset, point = at
    return w[t, x, (offset + shift) % st.PLACES, point, np.arange(w.shape[-1])]


@dataclass
class Greedy:
    """The family's best (configuration, rule), then the best one over the words it leaves, and what each writes."""

    first: tuple[float, Config, Rule]
    static: float
    second: tuple[float, Config, Rule]
    masks: list[np.ndarray]
    seconds: list[np.ndarray]

    @property
    def total(self) -> float:
        return self.first[0] + self.second[0]


def greedy(sections_of: dict[Config, list], rules: list[Rule]) -> Greedy:
    """
    The first rule: the family's best by coverage; the second: the family's best over the words the first leaves (its
    coverage counted over all words, so first + second is the share the two write).
    """
    scans = {
        config: scan_rules(config, secs, rules) for config, secs in sections_of.items()
    }
    cov1, config1, rule1 = ranked(scans)[0]
    masks = [
        covered(w, lines, rule1, at)
        for (w, lines, _), at in zip(sections_of[config1], scans[config1].at[rule1])
    ]
    best2, seconds = None, None
    for config, secs in sections_of.items():
        left = [(w & ~mask, lines, top) for (w, lines, top), mask in zip(secs, masks)]
        scan = scan_rules(config, left, rules)
        for rule, cov in scan.coverage.items():
            if best2 is None or cov > best2[0]:
                best2 = (cov, config, rule)
                seconds = [
                    covered(w, lines, rule, at)
                    for (w, lines, _), at in zip(left, scan.at[rule])
                ]
    return Greedy(
        (cov1, config1, rule1),
        scans[config1].coverage[Rule(None, 0)],
        best2,
        masks,
        seconds,
    )


def shuffled_family(
    sections_of: dict[Config, list], rng: random.Random
) -> dict[Config, list]:
    """The words of every section in one other order, the same for every configuration."""
    first = next(iter(sections_of.values()))
    orders = []
    for w, _, _ in first:
        order = list(range(w.shape[-1]))
        rng.shuffle(order)
        orders.append(order)
    return {
        config: [
            (w[..., o], [lines[i] for i in o], top)
            for (w, lines, top), o in zip(secs, orders)
        ]
        for config, secs in sections_of.items()
    }


def rules_greedy(
    name: str, family: str, draws: int = GREEDY_DRAWS, shuffles: int = GREEDY_DRAWS
) -> None:
    """
    The family's first and second rule on the text (greedy), against the dealt wheel and the shuffled words (draws
    each, the same greedy on every draw); which words each writes, by class, and what stands beside the switch.
    """
    lab = Lab()
    text = manuscript_text(name)
    rules = all_rules()
    configs = RULE_CONFIGS[family]
    sections_of = {config: rule_sections(lab, config, text) for config in configs}
    found = greedy(sections_of, rules)
    emit(
        {
            "text": name,
            "family": family,
            "first": [
                found.first[1].name,
                found.first[2].name,
                round(found.first[0], 3),
            ],
            "static_of_first_config": round(found.static, 3),
            "second": [
                found.second[1].name,
                found.second[2].name,
                round(found.second[0], 3),
            ],
            "total": round(found.total, 3),
        }
    )
    emit({"text": name, "family": family, "switch": switch_rows(text, found)})
    mixed = [
        greedy(shuffled_family(sections_of, random.Random(SHUFFLE_SEED + d)), rules)
        for d in range(shuffles)
    ]
    dealt = []
    for draw in range(draws):
        null_lab = Lab(angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        dealt.append(
            greedy(
                {config: rule_sections(null_lab, config, text) for config in configs},
                rules,
            )
        )
        print(
            json.dumps({"family": family, "greedy dealt draw": draw, "done": True}),
            file=sys.stderr,
            flush=True,
        )
    for label, nulls in (("dealt wheel", dealt), ("shuffled words", mixed)):
        emit(
            {
                "text": name,
                "family": family,
                "null": label,
                "first": summary_of(found.first[0], [g.first[0] for g in nulls]),
                "first_over_static": summary_of(
                    found.first[0] - found.static,
                    [g.first[0] - g.static for g in nulls],
                ),
                "second": summary_of(found.second[0], [g.second[0] for g in nulls]),
                "total": summary_of(found.total, [g.total for g in nulls]),
            }
        )


def switch_rows(text: Text, found: Greedy) -> dict:
    """
    Per word which rule writes it (first, second, none) and what stands beside it: its class (WORD_CLASSES), the last
    glyph of the word before it (the seam), the sign of the f66r column at its line (f66r by line); counts only.
    """
    columns = f66r_column_by_line() if text.name == "f66r:line" else {}
    table: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for k, (mask, second) in enumerate(zip(found.masks, found.seconds)):
        lines = text.lines[k]
        strings = text.written[k]
        for w, written in enumerate(strings):
            which = "first" if mask[w] else "second" if second[w] else "none"
            first = w == 0 or lines[w] != lines[w - 1]
            last = w == len(strings) - 1 or lines[w] != lines[w + 1]
            table["all"][which] += 1
            for name, test in WORD_CLASSES.items():
                if test(written, first, last):
                    table[name][which] += 1
            if w:
                glyphs = sv.glyphs_of(strings[w - 1])
                table[f"after -{glyphs[-1] if glyphs else ''}"][which] += 1
            if columns:
                table[f"column {columns.get(k, '-')}"][which] += 1
    return {
        key: dict(counter)
        for key, counter in sorted(table.items(), key=lambda kv: -sum(kv[1].values()))
    }


def f66r_column_by_line() -> dict[int, str]:
    """The signs of the f66r column by the line of text nearest them (lines of f66r counted from 0)."""
    out: dict[int, str] = {}
    for sign in sources.f66r.column():
        out[sign.line - 1] = (out.get(sign.line - 1, "") + " " + sign.table).strip()
    return out


UNCOVERED_EXAMPLES = 12


def rules_uncovered(name: str, family: str) -> None:
    """
    The family's first and second rule (greedy, no nulls) on the running text; the labels of the page apart (each its
    own section: a label has no order); the words neither rule writes, as the envelope decomposes them (rings, items,
    whole or cut) against the words the rules write.
    """
    lab = Lab()
    text = manuscript_text(name)
    rules = all_rules()
    sections_of = {
        config: rule_sections(lab, config, text) for config in RULE_CONFIGS[family]
    }
    found = greedy(sections_of, rules)
    emit(
        {
            "text": name,
            "family": family,
            "running_text": {
                "first": [
                    found.first[1].name,
                    found.first[2].name,
                    round(found.first[0], 3),
                ],
                "second": [
                    found.second[1].name,
                    found.second[2].name,
                    round(found.second[0], 3),
                ],
                "total": round(found.total, 3),
            },
        }
    )
    labels = labels_text(name.split(":")[0])
    if labels is not None:
        static = Rule(None, 0)
        for config in (found.first[1], found.second[1]):
            scan = scan_rules(config, rule_sections(lab, config, labels), [static])
            emit(
                {
                    "text": name,
                    "labels": len(labels.sections),
                    "config": config.name,
                    "written": round(scan.coverage[static], 3),
                }
            )
    groups: dict[str, list] = {"first": [], "second": [], "none": []}
    for k, (mask, second) in enumerate(zip(found.masks, found.seconds)):
        for w, word in enumerate(text.words[k]):
            groups["first" if mask[w] else "second" if second[w] else "none"].append(
                word
            )
    for group, words in groups.items():
        emit(
            {"text": name, "family": family, "group": group, **envelope_summary(words)}
        )
    for word in groups["none"][:UNCOVERED_EXAMPLES]:
        emit(
            {
                "text": name,
                "family": family,
                "uncovered": word.written,
                "cheapest": cheapest_decompositions(word),
            }
        )


def labels_text(page: str) -> Text | None:
    """The labels of a page (box.sources kind L), each its own section; None when the page has none."""
    try:
        found = sources.page(page, kind="L")[0]
    except ValueError:
        return None
    words = [w for paragraph in found.paragraphs for line in paragraph for w in line]
    if not words:
        return None
    return Text(
        f"{page}:labels",
        [[lattices.chains_of(w, bench_units=True)] for w in words],
        [[0] for _ in words],
        [[w.written] for w in words],
        [[w] for w in words],
    )


def envelope_summary(words: list) -> dict:
    """Of words: the share the envelope decomposes, the fewest pieces, of the cheapest decomposition's pieces the share
    whole and the rings they stand on, and the share of words with q, ch / sh at the start, a bench.
    """
    fewest, whole, pieces, rings = [], 0, 0, collections.Counter()
    for word in words:
        env = envelope.decompose(word)
        least = env.fewest()
        if least is None:
            continue
        fewest.append(least)
        best = min(
            (v.decompositions()[0] for v in env.variants if v.fewest() is not None),
            key=lambda d: (d.size, d.cost),
        )
        for piece in best.pieces:
            pieces += 1
            whole += piece.whole
            rings.update({location.ring for location in piece.locations})
    n = max(1, len(words))
    return {
        "words": len(words),
        "decomposable": round(len(fewest) / n, 3),
        "fewest_pieces_mean": round(float(np.mean(fewest)), 2) if fewest else None,
        "pieces_whole": round(whole / max(1, pieces), 3),
        "pieces_on_ring": {
            f"r{k}": round(v / max(1, pieces), 3) for k, v in sorted(rings.items())
        },
        "q_start": round(sum(w.written.startswith("q") for w in words) / n, 3),
        "ch_sh_start": round(
            sum(w.written.startswith(("ch", "sh")) for w in words) / n, 3
        ),
        "bench": round(
            sum(
                any(b in w.written for b in ("ckh", "cth", "cph", "cfh")) for w in words
            )
            / n,
            3,
        ),
    }


def cheapest_decompositions(word, most: int = 2) -> list[str]:
    """The cheapest decompositions of a word by the envelope: pieces with where they stand (first three places each)."""
    env = envelope.decompose(word)
    out = []
    for variant in env.variants:
        if variant.fewest() is None:
            continue
        for decomposition in variant.decompositions()[:most]:
            out.append(
                " + ".join(
                    f"{piece.text} [{'; '.join(location.shown() for location in piece.locations[:3])}]"
                    for piece in decomposition.pieces
                )
            )
    return out[:most] or ["no decomposition"]


def rules_control(only_family: str | None = None) -> None:
    """The plants held (k = 4, a quarter step: TRUE_RULE) and random through RULE_CONTROL, scanned with their family."""
    lab = Lab()
    lengths = sv.page_lengths("f58r")
    plain = sv.latin()
    truth_rule = Rule(*TRUE_RULE)
    for config in RULE_CONTROL:
        if only_family not in (None, config.family):
            continue
        family = RULE_CONFIGS[config.family]
        free = Config(config.family, config.blocks, config.rule, "letter", "letter")
        for policy in ("held", "random"):
            plant = write_plant(lab, free, lengths, plain, policy, PLANT_SEED)
            emit(
                {
                    "rules control": config.name,
                    "policy": policy,
                    "left_out": plant.left_out,
                }
            )
            rule_rows(
                lab,
                plant.text.name,
                plant.text,
                config.family,
                family,
                (config, truth_rule),
            )


def rules_measure(
    name: str, family: str, draws: int = RULE_DRAWS, shuffles: int = RULE_SHUFFLES
) -> None:
    text = manuscript_text(name)
    rule_rows(Lab(), name, text, family, RULE_CONFIGS[family], None, draws, shuffles)


def demo_rows(config: Config, only: tuple[int, ...] | None = None) -> None:
    """f66r line 4 and the first DEMO_PARAGRAPHS paragraphs of f58r, word by word, as the scribe would be told."""
    lab = Lab()
    for name in ("f66r:line", "f58r:paragraph"):
        text = manuscript_text(name)
        got = read_text(lab, config, text, readings=False, only=only)
        print_demo(
            lab,
            name,
            text,
            got.settings,
            got.words,
            lambda word: describe_word(lab, config, word),
        )


def print_demo(
    lab: Lab, name: str, text: Text, settings: list[int], words, describe
) -> None:
    for k, (setting, row) in enumerate(zip(settings, words)):
        strings = text.written[k]
        if name == "f66r:line" and tuple(strings[: len(EXAMPLE)]) != EXAMPLE:
            continue
        if name == "f58r:paragraph" and k >= DEMO_PARAGRAPHS:
            continue
        print(
            f"== {name} section {k}: {lab.wheel.settings[setting].describe() if setting >= 0 else 'nothing read'}"
        )
        for written, word in zip(strings, row):
            print(f"{written:>12}  {describe(word)}")


I290_CONFIGS = tuple(
    Config(family, blocks, rule, quarter, point)
    for family, blocks, rule in (
        ("R1", (I290_BLOCK,), "one"),
        ("R2", I290_PAIR, "first_rest"),
    )
    for quarter, point in OPTIONS
) + (Config("NEG", (("thread4", "sign"),), "one", "letter", "letter"),)
I290_KEYS = (
    "a_shared",
    "b_letter_entropy",
    "b_letter_mode",
    "b_word_entropy",
    "b_word_mode",
)


def i290_rows() -> None:
    """
    The families that write f66r line 4 in the position of I290 (the I290 block, the I290 pair by first_rest) and the
    negative control sign, read under the settings of I290 (I290_SETTINGS): (a) to (d), (a) and (b) against the dealt
    wheel (DRAWS, the same settings) and the shuffled words (SHUFFLES).
    """
    lab = Lab()
    nulls = [
        Lab(angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        for draw in range(DRAWS)
    ]
    for name in TEXTS:
        text = manuscript_text(name)
        for config in I290_CONFIGS:
            observed = statistics(
                read_text(lab, config, text, only=I290_SETTINGS), lab.wheel
            )
            dealt = [
                statistics(
                    read_text(null, config, text, readings=False, only=I290_SETTINGS),
                    null.wheel,
                )
                for null in nulls
            ]
            shuffled = [
                statistics(
                    read_text(
                        lab,
                        config,
                        shuffled_text(text, random.Random(SHUFFLE_SEED + d)),
                        readings=False,
                        only=I290_SETTINGS,
                    ),
                    lab.wheel,
                )
                for d in range(SHUFFLES)
            ]
            emit(
                {
                    "text": name,
                    "config": config.name,
                    "settings": "I290",
                    "observed": observed,
                    "dealt": against(
                        observed, dealt, I290_KEYS + ("d_coverage", "d_ties")
                    ),
                    "shuffled": against(observed, shuffled, I290_KEYS),
                }
            )


def rule_named(name: str) -> Rule:
    if name == "static":
        return Rule(None, 0)
    k, step = name.split(",")
    return Rule(k if k == "line" else int(k), int(step))


def rules_demo_rows(config: Config, rule: Rule) -> None:
    """f66r line 4 and the first paragraphs of f58r read under the rule, word by word."""
    lab = Lab()
    for name in ("f66r:line", "f58r:paragraph"):
        text = manuscript_text(name)
        got = read_rule(lab, config, rule, text)
        print(
            json.dumps(
                {
                    "text": name,
                    "config": config.name,
                    "rule": rule.name,
                    **rule_statistics(got),
                }
            )
        )
        print_demo(
            lab,
            name,
            text,
            got.settings,
            got.words,
            lambda word: describe_placed(lab, config, word),
        )


def describe_placed(lab: Lab, config: Config, word: list[Placed] | None) -> str:
    if word is None:
        return "not written under this rule (a slip)"
    parts = []
    for x in word:
        step, output = config.blocks[x.block]
        piece = "".join(lab.universe.pieces[x.piece])
        tie = " (tie)" if x.tie else ""
        sign = lab.wheel.row[x.place % st.NP]
        parts.append(
            f"[letter {lab.wheel.row[x.letter]} +{x.offset} -> {sign} place {x.place} q{x.place // st.NP + 1} "
            f"{POINTS[x.point]} -> {ring_name(step)} {output}: {piece}{tie}]"
        )
    return " ".join(parts)


def describe_word(lab: Lab, config: Config, word: list[Letter] | None) -> str:
    if word is None:
        return "not written by this program (a slip)"
    parts = []
    for x in word:
        step, output = config.blocks[x.block]
        piece = "".join(lab.universe.pieces[x.piece])
        tie = " (tie)" if x.tie else ""
        parts.append(
            f"[{lab.wheel.row[x.letter]} place {x.place} q{x.quarter + 1} {POINTS[x.point]} -> {ring_name(step)} {output}: {piece}{tie}]"
        )
    return " ".join(parts)


def emit(row: dict) -> None:
    print(json.dumps(row, default=lambda x: x.item()), flush=True)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
