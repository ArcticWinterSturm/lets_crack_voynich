"""
Does a hand read as a language when the STEM of a word is only a carrier and the EDIT of the word (prefix, number of
`e`, ending) gives a small digit, k digits of neighbouring words giving one plain letter (k = 2, 3, 4)? Planted texts,
nulls, the gate through the battery and the manuscript, cell by cell. One file, so that it can run as a pool try.

Question  hypothesis of remotefox/remotefox_otoceni_a_uprava.md, section 7: one letter of the plain text is spread
          over the edits of 2 to 4 neighbouring words. A reader that takes one word at a time is blind to it (I413).
Text      box.sources, first reading of a word. Hand 2: f75r .. f80v, hand 3: f103r .. f108v (12 pages each, the
          pages of I419). Pages alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out. Every word is read;
          the words of an unfinished group at an end of a segment carry nothing and their share is reported.
Views     box.battery.edit_digits.VIEWS, built once per hand from the edits of the learning pages of its 12 pages
          and then fixed for that hand's shorter texts, planted texts and nulls. Reset: the phase of the groups is
          set anew at every line / paragraph / page. Phase: the first group of a segment starts at word 0 .. k-1,
          one phase for the whole text; all k are searched and the one with the best score per letter on the
          learning pages is taken (the same for the manuscript, the plants and every draw of a null).
Reader    box.battery.many_to_one.search over the symbols (groups of k digits) of the learning pages, a chain per
          page; the key reads the held-out pages. A held-out symbol the learning pages never had carries nothing.
          Own value, never the verdict: `order` = trigram minus unigram, bits per held-out letter.
Battery   the held-out letters as decrypt.Reading (a section per page, every letter a word of one place),
          decrypt.solve(shifts=False) and decrypt.segment: C = Latin bits per letter, E = share of letters inside
          Latin forms of three letters and more.
Nulls     each through the same views, search (all phases) and battery, DRAWS draws:
            stem   the edits dealt among the words of the same stem N4 of a page (box.control.dealt_values, null
                   a): stems and the edits' frequencies per stem and page stay, their order goes
            line   the words of every line in a new order, first and last in place (box.control.line_nulls)
Plant     Latin written by the same rule on the shape of the text: stems, lines, paragraphs and pages stay, the
          edits are written anew. A code gives every symbol a letter (symbols by their expected frequency from the
          text's digits, largest first, each to the letter that lacks most of its share); a group of k words takes
          the next letter and one of its symbols, drawn by the product over the k words of the digit's share
          within the word's stem (count + ALPHA x the text's share); each word then takes an edit with that digit
          from its own stem's edits by their counts, or, when the stem has none, from all edits with that digit
          (`foreign`). Letters with no symbol (views of 16 symbols) are left out of the plain text. Words of an
          unfinished group stay. errors > 0: that share of local slips, half a random edit, half two neighbours of
          a line swapped. profile() says how far the plant is from the text. This form (`edits`) keeps the stems
          where they are and loses the text's tie of edit to stem. The form `words` keeps that tie exactly and
          loses the order of the stems instead: the words of a page are dealt anew over its places, a group takes
          the next letter and one of its symbols (drawn by the product of the numbers of words of the page still
          free for each digit), each place a free word of the page with that digit, or, when none is left, a word
          of the whole text with it (`foreign`). The words at places of unfinished groups stay.
Read      a text is READ when C and E both stand above every one of the DRAWS draws of both nulls (the rule of
          I419). z (decrypt.z_against, in units of the nulls' sigma) is printed beside and decides nothing.
Probe     planted texts only, at 3, 6 and 12 pages: search and the null `stem`, no battery. A view passes where
          the plant's `order` stands above all draws. A view the probe does not find is not run on the manuscript.
Added     two more axes, with their own gate and their own registration (registration_addition.json), run after
          the base: (1) language: the key is searched under the letter model of Italian, Occitan or Middle High
          German instead of Latin, the plant is a text of that language (the battery stays Latin, as in I419), on
          LANGUAGE_VIEWS; (2) `carriers`, an axis WITH SKIPPED WORDS: only a word whose stem has at least two
          different edits on the learning pages gives a digit, the other words are skipped and do not move the
          phase (the carrying stems of I413). The plant of that axis (form `words`) writes only into such words.
Merged    what the stem level N4 and the edit say (edit_digits); nothing else.

Run from data/ (cells append to the .jsonl of the stage; a cell already there is skipped; --minutes stops):
    X="PYTHONPATH=../scripts"; R=../workbench/b0/2026-12-07_skupiny/grouped_run.py
    env $X ~/voynich_venv/bin/python3 $R probe
    env $X ~/voynich_venv/bin/python3 $R gate
    env $X ~/voynich_venv/bin/python3 $R register --note '...'
    env $X ~/voynich_venv/bin/python3 $R manuscript
    env $X ~/voynich_venv/bin/python3 $R verdict > results/2026-12-07_grouped_edit_reader/verdict_run.txt
    then gate, register, manuscript and verdict again with --addition
As a pool try the rows go to stdout (`--rows`) and the cells are given by name (`--names "a;b"`); `collect <file>`
appends the rows of a try's printout to the .jsonl of their stage. The manuscript run on the pool takes `--expect`,
the print of the registration, and refuses when its own files or reading layer give another.
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import datetime
import collections
import dataclasses
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from box.battery import decrypt
from box.battery import edit_digits
from box.battery import many_to_one
from box.control import rule
from box.control import streams
from box.control import line_nulls
from box.control import dealt_values
from box.plaintext import folded17

HERE = Path(__file__).resolve().parent
RESULTS = "results/2026-12-07_grouped_edit_reader"
OUT = HERE.parents[2] / "data" / RESULTS if HERE.name == "2026-12-07_skupiny" else Path(RESULTS)
REGISTRATION = OUT / "registration.json"
ADDITION = OUT / "registration_addition.json"
HANDS = {
    "hand 2": ("f75r", "f75v", "f76r", "f76v", "f77r", "f77v", "f78r", "f78v", "f79r", "f79v", "f80r", "f80v"),
    "hand 3": ("f103r", "f103v", "f104r", "f104v", "f105r", "f105v", "f106r", "f106v", "f107r", "f107v", "f108r", "f108v"),
}  # fmt: skip
PAGES = 12
LADDER = (12, 6, 3)
RESETS = ("line", "paragraph", "page")
NULLS = ("stem", "line")
FORMS = ("edits", "words")
GATE_PLANTS = ((0.0, "words"), (0.0, "edits"), (0.05, "edits"))
LANGUAGE = "latin"
ADDED_LANGUAGES = ("italian", "occitan", "mhg")
LANGUAGE_VIEWS = ("k2s4", "k3sum", "k4e")
CARRIER_VIEWS = tuple(view for view in edit_digits.VIEWS if view != "k4ending")
CARRIER_EDITS = 2
BUDGET = many_to_one.Budget(restarts=20, heats=100, moves=40, hot=6.0, cold=0.3, kicks=10, kick=3, sweeps=30)
SEED = 20261207
DRAWS = 20
ALPHA = 1.0
LATIN_SHOWN = 400
READ_RULE = f"C and E above all {DRAWS} draws of each of the two nulls"
MEASURES = ("c", "e")
ROW_MARK = "ROW "
ADDITION_NOTE = (
    "axes added after the base registration, on the controller's word and before any run of them on the manuscript: "
    "the key searched under Italian, Occitan and Middle High German on LANGUAGE_VIEWS (the plant is of that language, "
    "the battery stays Latin); `carriers`, an axis with skipped words: only words whose stem has at least two edits "
    "on the learning pages give a digit, the rest are skipped and do not move the phase. A view is registered when "
    "the gate read its clean plant of the form `words` in both hands."
)
MODULES = (edit_digits, many_to_one, decrypt, line_nulls, dealt_values, folded17)


@dataclass(frozen=True)
class Text:
    """A text in reading order as columns: per word its stem, edit, written form, locus, page, paragraph, line."""

    name: str
    pages: tuple[str, ...]
    stems: tuple[edit_digits.Units, ...]
    edits: tuple[edit_digits.Edit, ...]
    written: tuple[str, ...]
    loci: tuple[str, ...]
    page: np.ndarray
    paragraph: np.ndarray
    line: np.ndarray

    def __len__(self) -> int:
        return len(self.stems)

    def with_words(self, name: str, order: np.ndarray, edits: tuple[edit_digits.Edit, ...] | None = None) -> Text:
        """The same shape with the words taken in `order` (stem, written form, and the edit unless given)."""
        return dataclasses.replace(
            self,
            name=name,
            stems=tuple(self.stems[at] for at in order),
            written=tuple(self.written[at] for at in order),
            edits=edits if edits is not None else tuple(self.edits[at] for at in order),
        )

    def segments(self, reset: str) -> list[list[np.ndarray]]:
        """Per page its segments (module, Views, Reset), each the indices of its words."""
        column = {"line": self.line, "paragraph": self.paragraph, "page": self.page}[reset]
        out: list[list[np.ndarray]] = [[] for _ in self.pages]
        cuts = np.flatnonzero(np.diff(column) != 0) + 1
        for found in np.split(np.arange(len(self)), cuts):
            if len(found):
                out[int(self.page[found[0]])].append(found)
        return out

    def learning(self) -> np.ndarray:
        return self.page % 2 == 0


@dataclass(frozen=True)
class Read:
    phase: int
    key: np.ndarray
    learned: float
    learned_letters: int
    letters: tuple[np.ndarray, ...]
    held_symbols: tuple[np.ndarray, ...]
    order: float
    left: float
    unseen: float


@dataclass(frozen=True)
class Plant:
    text: Text
    code: np.ndarray
    truth: np.ndarray
    starts: np.ndarray
    foreign: float


@dataclass(frozen=True)
class Cell:
    stage: str
    hand: str
    pages: int
    view: str
    reset: str
    errors: float = -1.0
    form: str = "edits"
    seed: int = 1
    language: str = LANGUAGE
    carrier: bool = False

    @property
    def planted(self) -> bool:
        return self.errors >= 0

    @property
    def name(self) -> str:
        what = f"plant {self.form} errors {self.errors} seed {self.seed}" if self.planted else "manuscript"
        added = (f" | {self.language}" if self.language != LANGUAGE else "") + (" | carriers" if self.carrier else "")
        return f"{self.stage} | {self.hand} {self.pages} pages | {self.view} {self.reset} | {what}{added}"

    @classmethod
    def named(cls, name: str) -> Cell:
        """The cell of a name (a pool try gets its cells by name: it has no file of the stage before)."""
        stage, text, view, what, *added = name.split(" | ")
        hand, pages, _ = text.rsplit(" ", 2)
        carrier = "carriers" in added
        language = next((found for found in added if found != "carriers"), LANGUAGE)
        if what == "manuscript":
            return cls(stage, hand, int(pages), *view.split(), language=language, carrier=carrier)
        _, form, _, errors, _, seed = what.split()
        return cls(stage, hand, int(pages), *view.split(), float(errors), form, int(seed), language, carrier)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "what", choices=("probe", "gate", "register", "manuscript", "table", "verdict", "collect", "profile", "shas")
    )
    parser.add_argument("file", nargs="?", default="")
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument(
        "--piece", default="0/1", help="i/n: every n-th cell from the i-th; or the places of the cells, 3,17,40"
    )
    parser.add_argument("--rows", action="store_true", help="print the rows instead of appending them (pool try)")
    parser.add_argument(
        "--expect", default="", help="the print of files and reading layer the manuscript run must match"
    )
    parser.add_argument("--names", default="", help="the cells to run by name, joined by `;` (pool try)")
    parser.add_argument(
        "--only", default="", help="probe / gate: only cells whose name holds this (several parts joined by +)"
    )
    parser.add_argument("--note", default="")
    parser.add_argument("--addition", action="store_true", help="the added axes: other languages and carrying stems")
    args = parser.parse_args()

    named = [Cell.named(name) for name in args.names.split(";") if name]
    if any(cell.stage != args.what for cell in named):
        raise ValueError(f"--names holds a cell of another stage than {args.what}")

    if args.what == "probe":
        run(named or pieced(only(probe_cells(), args.only), args.piece), "probe", ("stem",), False, args)
    elif args.what == "gate":
        cells = addition_gate_cells() if args.addition else gate_cells()
        run(named or pieced(only(cells, args.only), args.piece), "gate", NULLS, True, args)
    elif args.what == "manuscript":
        expect = args.expect or registered(args.addition)["print"]
        if expect != environment_print():
            raise ValueError("the files or the reading layer are not those of the registration")
        run(named or pieced(registered_cells(args.addition), args.piece), "manuscript", NULLS, True, args)
    elif args.what == "register":
        register(args.note, args.addition)
    elif args.what == "verdict":
        verdict(args.addition)
    elif args.what == "collect":
        collect(Path(args.file))
    elif args.what == "profile":
        profiles()
    elif args.what == "shas":
        print(json.dumps({"files": file_shas(), "print": environment_print()}, indent=1))
    else:
        for row in done(OUT / f"{args.file or 'gate'}.jsonl").values():
            print(line_of(row))


def probe_cells() -> list[Cell]:
    return [
        Cell("probe", hand, pages, view, reset, 0.0, form)
        for pages in LADDER
        for form in FORMS
        for hand in HANDS
        for view in edit_digits.VIEWS
        for reset in RESETS
    ]


def gate_cells() -> list[Cell]:
    """The gate at 12 pages on the views the probe found there: the clean plant of both forms, `edits` with 5 % slips."""
    probe = done(OUT / "probe.jsonl")
    out = []
    for errors, form in GATE_PLANTS:
        for hand in HANDS:
            for view in edit_digits.VIEWS:
                for reset in RESETS:
                    found = probe.get(Cell("probe", hand, PAGES, view, reset, 0.0, form).name)
                    if found is not None and found["order_passes"]:
                        out.append(Cell("gate", hand, PAGES, view, reset, errors, form))
    return out


def addition_entries() -> list[dict]:
    """The views of the added axes (module, Added): three languages on LANGUAGE_VIEWS, carrying stems on CARRIER_VIEWS."""
    out = [
        {"view": view, "reset": reset, "language": language, "carrier": False}
        for language in ADDED_LANGUAGES
        for view in LANGUAGE_VIEWS
        for reset in RESETS
    ]
    out += [
        {"view": view, "reset": reset, "language": LANGUAGE, "carrier": True}
        for view in CARRIER_VIEWS
        for reset in RESETS
    ]
    return out


def entry_cell(stage: str, hand: str, entry: dict, errors: float = -1.0, form: str = "edits") -> Cell:
    language = entry.get("language", LANGUAGE)
    return Cell(
        stage, hand, PAGES, entry["view"], entry["reset"], errors, form, 1, language, entry.get("carrier", False)
    )


def addition_gate_cells() -> list[Cell]:
    """The gate of the added axes: the clean plant of the form `words` (the one that keeps the text's profile)."""
    return [entry_cell("gate", hand, entry, 0.0, "words") for entry in addition_entries() for hand in HANDS]


def registered_cells(addition: bool = False) -> list[Cell]:
    return [entry_cell("manuscript", hand, entry) for entry in registered(addition)["manuscript"] for hand in HANDS]


def only(cells: list[Cell], part: str) -> list[Cell]:
    return [cell for cell in cells if all(found in cell.name for found in part.split("+"))]


def pieced(cells: list[Cell], piece: str) -> list[Cell]:
    """Every n-th cell from the i-th (`i/n`), or the cells at the places named (`3,17,40`)."""
    if "/" not in piece:
        return [cells[int(at)] for at in piece.split(",")]
    first, step = map(int, piece.split("/"))
    return cells[first::step]


def run(cells: list[Cell], stage: str, kinds: tuple[str, ...], battery: bool, args: argparse.Namespace) -> None:
    path = OUT / f"{stage}.jsonl"
    have = {} if args.rows else done(path)
    left = [cell for cell in cells if cell.name not in have]
    print(sources.banner(sources.pages(language="B")))
    print(f"{len(cells)} cells, {len(left)} to do", flush=True)
    progress = report.Progress(report.job_name(), total=len(left), part="grouped", unit="cells")
    started = time.monotonic()
    for cell in left:
        if time.monotonic() - started > args.minutes * 60:
            print("out of time, run again to go on", flush=True)
            break
        began = time.monotonic()
        row = measured(cell, kinds, battery)
        row["seconds"] = round(time.monotonic() - began, 1)
        if args.rows:
            print(ROW_MARK + json.dumps(row, ensure_ascii=False, separators=(",", ":")), flush=True)
        else:
            OUT.mkdir(parents=True, exist_ok=True)
            with path.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(line_of(row), flush=True)
        progress.advance(1, cell.name)
    progress.finish()


def measured(cell: Cell, kinds: tuple[str, ...], battery: bool) -> dict:
    """One cell: the text and DRAWS draws of every null, each searched anew over all phases (module, Nulls)."""
    shape = manuscript(cell.hand, cell.pages)
    view = hand_views(cell.hand)[cell.view]
    model = folded17.trained(cell.language, folded17.held_out_text(cell.language))
    text = shape
    plant = None
    if cell.planted:
        plant = planted(shape, view, cell.reset, cell.errors, cell.seed, cell.form, cell.language, cell.carrier)
        text = plant.text

    found = read(text, view, cell.reset, model, streams.np_rng(SEED, cell.name, "text"), carrier=cell.carrier)
    row: dict = {
        "cell": cell.name,
        "stage": cell.stage,
        "words": len(text),
        "symbols": view.size,
        "learned_letters": found.learned_letters,
        "held_letters": int(sum(len(page) for page in found.letters)),
        "phase": found.phase,
        "left": round(found.left, 3),
        "unseen": round(found.unseen, 3),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
        "key": found.key.tolist(),
    }
    if plant is not None:
        row["back"] = round(letters_back(found, plant, text, view, cell.reset, cell.carrier), 3)
        row["foreign"] = round(plant.foreign, 3)
    if battery:
        judge = judged(found)
        row |= {"c": round(judge[0], 4), "e": round(judge[1], 4), "latin": judge[2][:LATIN_SHOWN]}

    row["nulls"] = {}
    for kind in kinds:
        values: dict[str, list[float]] = {"order": [], "c": [], "e": []}
        for draw in range(DRAWS):
            null = null_text(text, kind, streams.np_rng(SEED, cell.name, kind, draw))
            drawn = read(
                null,
                view,
                cell.reset,
                model,
                streams.np_rng(SEED, cell.name, kind, draw, "search"),
                carrier=cell.carrier,
            )
            values["order"].append(round(drawn.order, 4))
            if battery:
                judge = judged(drawn)
                values["c"].append(round(judge[0], 4))
                values["e"].append(round(judge[1], 4))
        row["nulls"][kind] = {key: got for key, got in values.items() if got}
    return row | verdict_of(row)


def manuscript(hand: str, pages: int = PAGES) -> Text:
    """The first `pages` pages of a hand from box.sources as columns (module, Text)."""
    names = HANDS[hand][:pages]
    return text_of(f"{hand} {len(names)} pages", names)


def text_of(title: str, names: tuple[str, ...]) -> Text:
    """Pages of box.sources as columns, first reading of every word."""
    stems, edits, written, loci, page_of, paragraph_of, line_of_word = [], [], [], [], [], [], []
    paragraph = line = 0
    for number, name in enumerate(names):
        for lines in sources.page(name)[0].paragraphs:
            for words in lines:
                for word in words:
                    units = tuple(word.readings()[0])
                    if not units:
                        continue
                    stems.append(edit_digits.stem(units))
                    edits.append(edit_digits.edit(units))
                    written.append(word.written)
                    loci.append(word.locus)
                    page_of.append(number)
                    paragraph_of.append(paragraph)
                    line_of_word.append(line)
                line += 1
            paragraph += 1
    return Text(
        title, names, tuple(stems), tuple(edits), tuple(written), tuple(loci),
        np.array(page_of), np.array(paragraph_of), np.array(line_of_word),
    )  # fmt: skip


def hand_views(hand: str) -> dict[str, edit_digits.View]:
    """The views of a hand: from the edits of the learning pages of its 12 pages (module, Views)."""
    if hand not in VIEW_CACHE:
        text = manuscript(hand)
        VIEW_CACHE[hand] = edit_digits.views(
            [found for found, learning in zip(text.edits, text.learning()) if learning]
        )
    return VIEW_CACHE[hand]


VIEW_CACHE: dict[str, dict[str, edit_digits.View]] = {}


def carriers(text: Text) -> np.ndarray:
    """Per word whether its stem has at least CARRIER_EDITS different edits on the learning pages (module, Added)."""
    seen: dict = collections.defaultdict(set)
    for stem, edit, learning in zip(text.stems, text.edits, text.learning()):
        if learning:
            seen[stem].add(edit)
    return np.array([len(seen.get(stem, ())) >= CARRIER_EDITS for stem in text.stems])


def kept_segments(text: Text, reset: str, carrier: bool) -> list[list[np.ndarray]]:
    """Per page its segments as the indices of the words that give a digit: all, or the carrying ones (skipped words)."""
    segments = text.segments(reset)
    if not carrier:
        return segments
    mask = carriers(text)
    return [[found[mask[found]] for found in page] for page in segments]


def page_symbols(
    text: Text, view: edit_digits.View, reset: str, phase: int, carrier: bool = False
) -> tuple[list[np.ndarray], int]:
    """Per page the chain of symbols at a phase, and the number of words that carry nothing."""
    digits = view.digits(text.edits)
    chains = []
    carrying = 0
    for segments in kept_segments(text, reset, carrier):
        chain, _ = edit_digits.grouped([digits[found] for found in segments], view.k, view.states, phase)
        chains.append(chain)
        carrying += len(chain) * view.k
    return chains, len(text) - carrying


def read(
    text: Text,
    view: edit_digits.View,
    reset: str,
    model: folded17.Model,
    rng: np.random.Generator,
    budget: many_to_one.Budget = BUDGET,
    carrier: bool = False,
) -> Read:
    """The key found on the learning pages at the best phase, and the held-out pages read with it (module, Reader)."""
    best = None
    for phase in range(view.k):
        chains, left = page_symbols(text, view, reset, phase, carrier)
        found = many_to_one.search(many_to_one.Stream(chains[0::2], view.size), model, budget, rng)
        if best is None or found.per_letter > best[1].per_letter:
            best = (phase, found, chains, left)

    phase, found, chains, left = best
    seen = np.bincount(np.concatenate(chains[0::2]), minlength=view.size) > 0
    held = [np.where(seen[chain], chain, -1) for chain in chains[1::2]]
    letters = many_to_one.apply(found.key, held)
    symbols = sum(len(chain) for chain in held)
    unseen = sum(int((chain < 0).sum()) for chain in held) / max(1, symbols)
    return Read(
        phase, found.key, found.per_letter, found.letters, tuple(letters), tuple(held),
        many_to_one.order_gain(letters, model), left / max(1, len(text)), unseen,
    )  # fmt: skip


def judged(found: Read) -> tuple[float, float, str]:
    """C, E and the Latin the battery's solver writes from the held-out letters (module, Battery)."""
    reading = decrypt.Reading([[(int(letter),) for letter in page] for page in found.letters if len(page)])
    if reading.letters() < 3:
        return float("nan"), float("nan"), ""
    solution = decrypt.solve(reading, shifts=False)
    split = decrypt.segment(solution, reading)
    latin = " / ".join("".join(letter or "?" for letter in section) for section in solution.text(reading))
    return solution.per_letter, split.covered, latin


def null_text(text: Text, kind: str, rng: np.random.Generator) -> Text:
    """
    A null of a text (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "stem":
        words = dealt_values.Words.of(text.stems, text.page.tolist(), text.line.tolist(), text.paragraph.tolist())
        draw = dealt_values.dealt(dealt_values.groups(words, within="page"), rng)
        return dataclasses.replace(
            text, name=f"{text.name} null stem", edits=tuple(text.edits[at] for at in draw.source)
        )
    if kind == "line":
        cuts = np.flatnonzero(np.diff(text.line) != 0) + 1
        lines = line_nulls.inner_order([found.tolist() for found in np.split(np.arange(len(text)), cuts)], rng)
        return text.with_words(f"{text.name} null line", np.array([at for line in lines for at in line]))
    raise ValueError(f"unknown null {kind!r}: one of {', '.join(NULLS)}")


def movable(text: Text) -> float:
    """The share of words whose stem stands on their page again, so the null `stem` can give them another edit."""
    words = dealt_values.Words.of(text.stems, text.page.tolist(), text.line.tolist(), text.paragraph.tolist())
    return dealt_values.movable(dealt_values.groups(words, within="page"))


def letters_given(counts: np.ndarray, shares: np.ndarray) -> np.ndarray:
    """A letter for every symbol, largest first, each to the letter that lacks most of its share (module, Plant)."""
    lack = shares * counts.sum()
    out = np.zeros(len(counts), dtype=np.int64)
    for symbol in sorted(range(len(counts)), key=lambda found: -counts[found]):
        letter = int(np.argmax(lack))
        out[symbol] = letter
        lack[letter] -= counts[symbol]
    return out


def planted(
    shape: Text,
    view: edit_digits.View,
    reset: str,
    errors: float,
    seed: int,
    form: str = "edits",
    language: str = LANGUAGE,
    carrier: bool = False,
) -> Plant:
    """
    A text of a language written into a text by a view, phase 0 (module, Plant, Added).

    Raises:
        ValueError: An unknown form.
    """
    if form not in FORMS:
        raise ValueError(f"unknown form {form!r}: one of {', '.join(FORMS)}")

    added = ([language] if language != LANGUAGE else []) + (["carriers"] if carrier else [])
    rng = streams.np_rng(SEED, "plant", shape.name, view.name, reset, form, seed, *added)
    slips = streams.np_rng(SEED, "slips", shape.name, view.name, reset, form, errors, seed, *added)
    model = folded17.trained(language, folded17.held_out_text(language))
    digits = view.digits(shape.edits)
    share = np.bincount(digits, minlength=view.states) / len(digits)
    symbol_digits = np.array([edit_digits.digits_of(symbol, view.k, view.states) for symbol in range(view.size)])
    code = letters_given(share[symbol_digits].prod(1), np.exp2(model.uni))
    symbols_of = {letter: np.flatnonzero(code == letter) for letter in np.unique(code)}
    groups = [
        found
        for segments in kept_segments(shape, reset, carrier)
        for segment in segments
        for found in grouped_words(segment, view.k)
    ]
    plain = folded17.plain(language, len(groups) * 3, skip=500 + (seed * 1511) % 6000)
    plain = plain[np.isin(plain, list(symbols_of))][: len(groups)]
    starts = np.array([group[0] for group in groups], dtype=np.int64)
    if form == "words":
        order, foreign = dealt_words(shape, digits, groups, plain, symbols_of, symbol_digits, rng, carrier)
        edits = [shape.edits[at] for at in order]
        return slipped(
            shape, order, edits, errors, slips, form, code, plain, starts, foreign / max(1, len(groups) * view.k)
        )

    stem_digits: dict = collections.defaultdict(lambda: np.zeros(view.states))
    stem_edits: dict = collections.defaultdict(collections.Counter)
    all_edits: dict = collections.defaultdict(collections.Counter)
    for stem, edit, digit in zip(shape.stems, shape.edits, digits):
        stem_digits[stem][digit] += 1
        stem_edits[stem, int(digit)][edit] += 1
        all_edits[int(digit)][edit] += 1
    weight = {stem: (counts + ALPHA * share) / (counts.sum() + ALPHA) for stem, counts in stem_digits.items()}

    edits = list(shape.edits)
    foreign = 0
    for group, letter in zip(groups, plain):
        mine = symbols_of[int(letter)]
        odds = np.prod([weight[shape.stems[at]][symbol_digits[mine, place]] for place, at in enumerate(group)], axis=0)
        symbol = int(mine[rng.choice(len(mine), p=odds / odds.sum())])
        for place, at in enumerate(group):
            digit = int(symbol_digits[symbol, place])
            own = stem_edits.get((shape.stems[at], digit))
            foreign += own is None
            edits[at] = drawn(own or all_edits[digit], rng)

    return slipped(
        shape,
        np.arange(len(shape)),
        edits,
        errors,
        slips,
        form,
        code,
        plain,
        starts,
        foreign / max(1, len(groups) * view.k),
    )


def dealt_words(
    shape: Text, digits: np.ndarray, groups: list[np.ndarray], plain: np.ndarray, symbols_of: dict, symbol_digits: np.ndarray,
    rng: np.random.Generator, carrier: bool = False,
) -> tuple[np.ndarray, int]:  # fmt: skip
    """
    Per place the word of the text that stands there in a plant of the form `words`, and how many are foreign. With
    `carrier` a foreign word is drawn among the words of the groups only, so that it is a carrying one as well.
    """
    states = symbol_digits.max() + 1
    in_group = np.zeros(len(shape), dtype=bool)
    in_group[np.concatenate(groups)] = True
    free = collections.defaultdict(list)
    for at in rng.permutation(len(shape)):
        if in_group[at]:
            free[int(shape.page[at]), int(digits[at])].append(int(at))
    allowed = in_group if carrier else np.ones(len(shape), dtype=bool)
    every = [np.flatnonzero((digits == digit) & allowed) for digit in range(states)]

    order = np.arange(len(shape))
    foreign = 0
    for group, letter in zip(groups, plain):
        page = int(shape.page[group[0]])
        mine = symbols_of[int(letter)]
        room = np.array([len(free[page, digit]) + 0.5 for digit in range(states)])
        odds = room[symbol_digits[mine]].prod(1)
        symbol = int(mine[rng.choice(len(mine), p=odds / odds.sum())])
        for place, at in enumerate(group):
            digit = int(symbol_digits[symbol, place])
            if free[page, digit]:
                order[at] = free[page, digit].pop()
            else:
                order[at] = int(rng.choice(every[digit]))
                foreign += 1
    return order, foreign


def slipped(
    shape: Text, order: np.ndarray, edits: list, errors: float, slips: np.random.Generator, form: str, code: np.ndarray,
    plain: np.ndarray, starts: np.ndarray, foreign: float,
) -> Plant:  # fmt: skip
    """The plant with its local slips: a share errors / 2 of random edits and as many swaps of two neighbours of a line."""
    every = collections.Counter(shape.edits)
    edits = list(edits)
    for at in np.flatnonzero(slips.random(len(edits)) < errors / 2):
        edits[at] = drawn(every, slips)
    order = np.array(order)
    for at in range(len(shape) - 1):
        if shape.line[at] == shape.line[at + 1] and slips.random() < errors / 2:
            order[at], order[at + 1] = order[at + 1], order[at]
            edits[at], edits[at + 1] = edits[at + 1], edits[at]
    text = shape.with_words(f"plant {form} errors {errors} on {shape.name}", order, tuple(edits))
    return Plant(text, code, plain, starts, foreign)


def grouped_words(segment: np.ndarray, k: int) -> list[np.ndarray]:
    full = len(segment) // k
    return list(segment[: full * k].reshape(full, k))


def drawn(counts: collections.Counter, rng: np.random.Generator) -> edit_digits.Edit:
    found = sorted(counts, key=str)
    odds = np.array([counts[edit] for edit in found], dtype=float)
    return found[int(rng.choice(len(found), p=odds / odds.sum()))]


def letters_back(
    found: Read, plant: Plant, text: Text, view: edit_digits.View, reset: str, carrier: bool = False
) -> float:
    """
    Of the held-out groups of the plant, the share the reader has as a group at the same place and reads as the
    letter written.
    """
    written = dict(zip(plant.starts.tolist(), plant.truth.tolist()))
    held = text.page[plant.starts[: len(plant.truth)]] % 2 == 1
    good = 0
    pages = kept_segments(text, reset, carrier)[1::2]
    for segments, symbols in zip(pages, found.held_symbols):
        starts = [at for segment in segments for at in grouped_words(segment[found.phase :], view.k)]
        for group, symbol in zip(starts, symbols):
            good += symbol >= 0 and written.get(int(group[0])) == int(found.key[symbol])
    return good / max(1, int(held.sum()))


def profile(text: Text, view: edit_digits.View) -> dict:
    """What a plant may differ in from its text: the edits per stem, the digits and the same neighbours in a line."""
    of_stem = collections.Counter(zip(text.stems, text.edits))
    stems = collections.Counter(text.stems)
    after_stem = -sum(count / len(text) * np.log2(count / stems[stem]) for (stem, _), count in of_stem.items())
    digits = view.digits(text.edits)
    same_line = text.line[1:] == text.line[:-1]
    same_edit = np.array([a == b for a, b in zip(text.edits[1:], text.edits[:-1])])
    return {
        "edit_entropy_after_stem": round(float(after_stem), 3),
        "digit_share": [round(float(found), 3) for found in np.bincount(digits, minlength=view.states) / len(digits)],
        "same_digit_neighbours": round(float((digits[1:] == digits[:-1])[same_line].mean()), 3),
        "same_edit_neighbours": round(float(same_edit[same_line].mean()), 3),
        "movable": round(movable(text), 3),
    }


def profiles() -> None:
    """The profile of every hand's text and of its clean plants, view by view (reset by line)."""
    for hand in HANDS:
        shape = manuscript(hand)
        for view in hand_views(hand).values():
            print(f"{hand} | {view.rule()}")
            print(f"  manuscript  {json.dumps(profile(shape, view))}")
            for form in FORMS:
                plant = planted(shape, view, "line", 0.0, 1, form)
                print(f"  plant {form} {json.dumps(profile(plant.text, view))} foreign {plant.foreign:.3f}")


def above(value: float, nulls: list[float]) -> int:
    return int(sum(value > null for null in nulls))


def verdict_of(row: dict) -> dict:
    """Per value and null the number of draws under the text and z; `read` by READ_RULE; `order_passes` for the probe."""
    out: dict = {"z": {}, "above": {}}
    for kind, values in row["nulls"].items():
        for key, nulls in values.items():
            out["z"][f"{key} {kind}"] = round(float(decrypt.z_against(row[key], np.array(nulls))), 2)
            out["above"][f"{key} {kind}"] = above(row[key], nulls)
    names = [f"{key} {kind}" for key in MEASURES for kind in NULLS]
    if all(name in out["above"] for name in names):
        out["read"] = bool(all(out["above"][name] == DRAWS for name in names))
    out["order_passes"] = bool(out["above"]["order stem"] == DRAWS)
    return out


def done(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    return {row["cell"]: row for row in map(json.loads, path.read_text().splitlines())}


def collect(printout: Path) -> None:
    """The rows of a pool try's printout appended to the .jsonl of their stage; a cell already there is skipped."""
    OUT.mkdir(parents=True, exist_ok=True)
    added = 0
    for line in printout.read_text().splitlines():
        if not line.startswith(ROW_MARK):
            continue
        row = json.loads(line[len(ROW_MARK) :])
        path = OUT / f"{row['stage']}.jsonl"
        if row["cell"] in done(path):
            continue
        with path.open("a") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        added += 1
    print(f"{printout.name}: {added} rows added")


def line_of(row: dict) -> str:
    parts = [row["cell"], f"held {row['held_letters']} phase {row['phase']} left {row['left']:.2f}"]
    if "back" in row:
        parts.append(f"back {row['back']:.2f}")
    for key in ("order", "c", "e"):
        if key not in row:
            continue
        nulls = " ".join(
            f"{kind} {np.median(values[key]):.3f} z {row['z'][f'{key} {kind}']:+.1f} over {row['above'][f'{key} {kind}']}"
            for kind, values in row["nulls"].items()
            if key in values
        )
        parts.append(f"{key} {row[key]:.3f} [{nulls}]")
    for key in ("order_passes", "read"):
        if key in row:
            parts.append(f"{key} {row[key]}")
    return " | ".join(parts)


def file_shas() -> dict[str, str]:
    """
    The sha256 of this file and of the box modules the reader stands on, wherever they are installed. The C source
    of many_to_one is not among them: a pool machine holds only its build.
    """
    found = {"grouped_run.py": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    for module in MODULES:
        found[module.__name__] = hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()
    return found


def environment_print() -> str:
    return rule.registration_sha({"files": file_shas(), "sources": sources.fingerprint()})


def register(note: str, addition: bool = False) -> None:
    """
    The registration before the manuscript: the rule, the views with their bins, what the gate read, the cells to
    run and the prints of the files and the reading layer.

    Raises:
        ValueError: A registration is already there.
    """
    path = ADDITION if addition else REGISTRATION
    if path.exists():
        raise ValueError(f"{path} exists: move it aside as void with its reason, then register again")

    gate = done(OUT / "gate.jsonl")
    probe = done(OUT / "probe.jsonl")
    entries = []
    undecided = []
    wanted = (
        addition_entries()
        if addition
        else [{"view": view, "reset": reset} for view in edit_digits.VIEWS for reset in RESETS]
    )
    forms = ("words",) if addition else FORMS
    for entry in wanted:
        clean = [entry_cell("gate", hand, entry, 0.0, form).name for hand in HANDS for form in forms]
        if all(gate.get(name, {}).get("read", False) for name in clean):
            entries.append(entry)
        else:
            added = (" " + entry["language"] if addition else "") + (" carriers" if entry.get("carrier") else "")
            undecided.append(f"{entry['view']} {entry['reset']}{added}")

    body = {
        "name": "grouped_edit_reader" + (" addition" if addition else ""),
        "addition": ADDITION_NOTE if addition else "",
        "gate_plants": list(forms),
        "origin": "RemoteFox 7. 12. 2026, remotefox/remotefox_otoceni_a_uprava.md section 7: the stem is a carrier, a plain letter is spread over the edits of 2 to 4 neighbouring words",
        "question": "Does a hand read as a language when the edit of every word gives a small digit and k digits of neighbouring words (k = 2, 3, 4) give one of 17 letters by a many-to-one key?",
        "note": note,
        "text": {hand: list(pages) for hand, pages in HANDS.items()},
        "split": "pages alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out; every word is read, words of an unfinished group at an end of a segment carry nothing",
        "views": {hand: {name: view.rule() for name, view in hand_views(hand).items()} for hand in HANDS},
        "phase": "one phase 0 .. k-1 for the whole text, all searched, the best score per letter on the learning pages taken; the same for plants and every draw of a null",
        "search": dataclasses.asdict(BUDGET) | {"draws": DRAWS, "seed": SEED, "language": LANGUAGE},
        "nulls": {
            "stem": "edits dealt among the words of the same stem N4 of a page (box.control.dealt_values, null a)",
            "line": "inner words of every line in a new order, first and last in place (box.control.line_nulls.inner_order)",
            "same path": "every draw: views of the hand, all phases searched anew on its learning pages, held-out pages read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out letters (a section per page, every letter a word of one place), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": READ_RULE + "; z (in the nulls' sigma) beside, it decides nothing",
        "verdict": {
            "reads": "a view (view x reset) READ in both hands",
            "no": "the hands are not read and the gate read the clean plants of that view (both forms, `words` and `edits`) in both hands at 12 pages",
            "undecided": "the probe or the gate did not read a clean plant of the view (either form, either hand); such views are not run on the manuscript",
            "views": f"{len(entries)} views, each needs both hands; a view that reads is reported with the count of views beside it",
        },
        "gate_read": sorted(name for name, row in gate.items() if row.get("read")),
        "gate_not_read": sorted(name for name, row in gate.items() if not row.get("read")),
        "probe_not_found": sorted(name for name, row in probe.items() if not row["order_passes"]),
        "undecided": undecided,
        "manuscript": entries,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "print": environment_print(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    path.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(f"registered {rule.registration_sha(body)}: {len(entries)} views, print {body['print']} -> {path}")


def registered(addition: bool = False) -> dict:
    """
    The registration (of the base, or of the added axes), checked against itself.

    Raises:
        ValueError: No registration, or one edited after it was written.
    """
    path = ADDITION if addition else REGISTRATION
    if not path.exists():
        raise ValueError(f"no {path.name}: run `register` after the gate")
    stored = json.loads(path.read_text())
    if rule.registration_sha(stored["registration"]) != stored["sha256"]:
        raise ValueError("the registration was edited after it was written")
    return stored["registration"]


def verdict(addition: bool = False) -> None:
    """The verdict by the registration, view by view."""
    registration = registered(addition)
    rows = done(OUT / "manuscript.jsonl")
    print(
        f"registration {rule.registration_sha(registration)}; {len(registration['manuscript'])} views; rule: {registration['read']}"
    )
    reads = 0
    for entry in registration["manuscript"]:
        words = []
        both = True
        for hand in HANDS:
            row = rows.get(entry_cell("manuscript", hand, entry).name)
            if row is None:
                words.append(f"{hand}: not run")
                both = False
                continue
            both &= row["read"]
            cells = " ".join(
                f"{name} {row['above'][name]}/{DRAWS} z {row['z'][name]:+.1f}"
                for name in row["above"]
                if not name.startswith("order")
            )
            words.append(f"{hand}: READ {row['read']} phase {row['phase']} C {row['c']:.3f} E {row['e']:.3f} [{cells}]")
        reads += both
        added = (entry.get("language", LANGUAGE) + (" carriers" if entry.get("carrier") else "")) if addition else ""
        print(f"{entry['view']:<9}{entry['reset']:<10}{added:<16}{'reads' if both else 'no':<6}| " + " | ".join(words))
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print(f"undecided (not run on the manuscript): {', '.join(registration['undecided']) or 'none'}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
