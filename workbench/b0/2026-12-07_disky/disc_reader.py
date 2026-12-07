"""
Does a stretch of the manuscript read as a language through the wheel of two discs (box.wheel.two_discs): the inner
disc stands at one turn for a paragraph (a block of f66r), a word is what lies on the spoke of one sign of the row,
and that sign is the letter?

Question  as above, for the views that pass a gate on planted texts.
Reader    a view = a shape, a dial and a reach of two_discs. Per stretch the turn (0..67) under which most of its
          words read as exactly ONE letter (a tie: the lowest turn); a word that no place writes, or that places of
          two letters write, is unread. The letter is the place of the row mod 17.
Measure   the battery (box.battery.decrypt): the letters as a Reading, a section per stretch, a read word one place,
          an unread word a slip that breaks the run (`gaps` = "break") or is left out so that the read letters of
          a stretch run on (`gaps` = "skip": the rest of the text would be filler, which the project does not
          assume; kept beside as the best case of a thin reading). solve(shifts=False) relabels the seventeen
          places freely, so the order of the alphabet on the row is not assumed; segment() splits into Latin forms.
          C = Latin bits per letter, E = the share of letters inside dictionary forms of three letters and more.
Nulls     each through the same reader and battery, DRAWS draws:
            line     the inner words of every line in a new order (box.control.line_nulls.inner_order)
            matched  the text as it is, read with a wheel whose items are dealt among places of as many signs
            borders  the borders of the stretches of every page moved round the page by one offset
          READ = C and E both above every draw of every null.
Plant     Latin (folded to seventeen letters, the letters laid on the row in a secret order) written by the same
          cipher on the shape of a manuscript text, the turn drawn anew for every stretch. A letter is written by a
          word of one of its four places, a word that reads back as that letter alone when there is one; a letter
          with no word at the stretch's turn is left out (its share is in the row).
            full  every word of the text is a word of the cipher
            thin  only as many words of every stretch as the reader reads there in the manuscript are words of the
                  cipher (at the positions it reads), the rest stay the manuscript's words: the power the reader
                  has on the manuscript, where the cipher writes a small share of the words
Order     probe: hand 2 over 12 pages, every view, full and thin (hand3: the row cut on hand 3 too). gate: for
          every view whose thin plant of the probe was READ, a thin plant on hand 3 over 12 pages, both hands over
          6 and 3 pages and the three pages of the tutorial; and for every thin plant that was READ, whatever its
          text, a second seed on that text. register: the texts of the manuscript to run, each under a view only
          when the thin plants of both seeds of the view on that text were READ, with the prints of the files and
          of the reading layer. manuscript: those texts, once.
Merged    nothing (disc_common, Word).

Rows are appended to the .jsonl, one per text and one per null of a cell; what is there is skipped.
Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_reader.py profile
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_reader.py plant --set probe
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_reader.py plant --set gate
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_reader.py table
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_reader.py register --note '...'
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_reader.py manuscript
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_reader.py verdict
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import datetime
import functools
import collections
import dataclasses
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import disc_common as common
from box import sources
from box.control import rule
from box.wheel import two_discs
from box.battery import decrypt
from box.control import streams
from box.control import line_nulls
from box.plaintext import folded17

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-07_two_disc_section_reader"
HAND2 = ("f75r", "f75v", "f76r", "f76v", "f77r", "f77v", "f78r", "f78v", "f79r", "f79v", "f80r", "f80v")
HAND3 = ("f103r", "f103v", "f104r", "f104v", "f105r", "f105v", "f106r", "f106v", "f107r", "f107v", "f108r", "f108v")
UNITS = {"hand 2": HAND2, "hand 3": HAND3, "tutorial": common.PAGES}
NULLS = ("line", "matched", "borders")
GAPS = ("break", "skip")
PLANTS = ("full", "thin")
READ_RULE = f"C and E above all {common.DRAWS} draws of each of the nulls"
REGISTRATION = OUT / "registration.json"
FILES = (
    "scripts/box/wheel/two_discs.py",
    "workbench/b0/2026-12-07_disky/disc_common.py",
    "workbench/b0/2026-12-07_disky/disc_reader.py",
)
PROBE_TEXT = ("hand 2", 12)
GATE_TEXTS = (("hand 3", 12), ("hand 2", 6), ("hand 3", 6), ("hand 2", 3), ("hand 3", 3), ("tutorial", 3))
SECOND_SEED = 1
LATIN_SHOWN = 400
UNREAD = -1


@dataclass(frozen=True)
class View:
    outer: str
    inner: str
    ring: int
    dial: str
    reach: int = 0
    gaps: str = "break"

    def shape(self) -> two_discs.Shape:
        return two_discs.Shape(self.outer, self.inner, self.ring)

    def __str__(self) -> str:
        return f"{self.shape()} | dial {self.dial} reach {self.reach} gaps {self.gaps}"


@dataclass(frozen=True)
class Cell:
    """One text to read: a unit of the manuscript and its first pages under a view, as it is or planted."""

    unit: str
    pages: int
    view: View
    plant: str = ""
    seed: int = 0

    @property
    def name(self) -> str:
        planted = f" | plant {self.plant} seed {self.seed}" if self.plant else ""
        return f"{self.unit} {self.pages} pages | {self.view}{planted}"


@dataclass(frozen=True)
class Read:
    """Per stretch the turn the reader took and per word its letter (UNREAD for none)."""

    turns: tuple[int, ...]
    letters: tuple[np.ndarray, ...]

    def read_share(self) -> float:
        words = sum(len(found) for found in self.letters)
        return sum(int((found >= 0).sum()) for found in self.letters) / max(1, words)


@dataclass(frozen=True)
class Judged:
    c: float
    e: float
    letters: int
    latin: str


@dataclass(frozen=True)
class Plant:
    text: common.Text
    truth: tuple[np.ndarray, ...]
    turns: tuple[int, ...]
    left_out: float


def unit_text(unit: str, pages: int) -> common.Text:
    """
    The first `pages` pages of a unit as stretches: paragraphs, and on f66r the blocks of the column.

    Raises:
        KeyError: An unknown unit.
    """
    found: list[common.Stretch] = []
    for page in UNITS[unit][:pages]:
        found += common.column_blocks() if page == "f66r" else common.paragraphs(page)
    return common.Text(tuple(found))


@functools.cache
def wheel(seed: int | None = None) -> two_discs.Discs:
    return two_discs.Discs.drawn() if seed is None else two_discs.Discs.dealt(seed)


@functools.cache
def tables(view: View, seed: int | None = None) -> tuple[two_discs.Table, ...]:
    """The table of every turn of a view on the drawn wheel, or on the matched wheel of a seed."""
    discs = wheel(seed)
    return tuple(discs.standing(turn, view.dial, view.reach).table(view.shape()) for turn in range(two_discs.PLACES))


def letter_of(token: common.Token, letters_of: dict[str, frozenset[int]]) -> int:
    """The one letter the readings of a word stand for under a table, UNREAD for none or more than one."""
    found = frozenset().union(*(letters_of.get(reading, frozenset()) for reading in token.readings))
    return next(iter(found)) if len(found) == 1 else UNREAD


def read(text: common.Text, view: View, seed: int | None = None) -> Read:
    """Every stretch read at the turn under which most of its words read as one letter (module, Reader)."""
    by_turn = [table.letters_of for table in tables(view, seed)]
    turns, letters = [], []
    for stretch in text.stretches:
        found = [
            np.array([letter_of(token, letters_of) for token in stretch.tokens], dtype=np.int64)
            for letters_of in by_turn
        ]
        best = int(np.argmax([(row >= 0).sum() for row in found]))
        turns.append(best)
        letters.append(found[best])
    return Read(tuple(turns), tuple(letters))


def reading_of(found: Read, gaps: str) -> decrypt.Reading:
    """
    The letters as the battery's reading (module, Measure).

    Raises:
        ValueError: An unknown way with the unread words.
    """
    if gaps not in GAPS:
        raise ValueError(f"the unread words are one of {GAPS}, not {gaps!r}")

    sections = []
    for letters in found.letters:
        words = [(int(letter),) if letter >= 0 else None for letter in letters if gaps == "break" or letter >= 0]
        if any(word is not None for word in words):
            sections.append(words)
    return decrypt.Reading(sections)


def judged(found: Read, gaps: str) -> Judged:
    """A read text through the battery's solver and split; nan under three letters."""
    reading = reading_of(found, gaps)
    count = reading.letters()
    if count < 3:
        return Judged(float("nan"), float("nan"), count, "")
    solution = decrypt.solve(reading, shifts=False)
    split = decrypt.segment(solution, reading)
    latin = " / ".join("".join(letter or "?" for letter in section) for section in solution.text(reading))
    return Judged(solution.per_letter, split.covered, count, latin)


def null_text(text: common.Text, kind: str, rng: np.random.Generator) -> common.Text:
    """
    A null of the text itself (module, Nulls: line, borders).

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "line":
        return common.Text(
            tuple(dataclasses.replace(stretch, tokens=reordered(stretch.tokens, rng)) for stretch in text.stretches)
        )
    if kind != "borders":
        raise ValueError(f"a null of the text is line or borders, not {kind!r}")

    stretch_of = common.null_stretches(text, "shift", rng)
    moved = [[] for _ in text.stretches]
    for token, stretch in zip(text.tokens, stretch_of):
        moved[stretch].append(token)
    return common.Text(
        tuple(dataclasses.replace(stretch, tokens=tuple(tokens)) for stretch, tokens in zip(text.stretches, moved))
    )


def reordered(tokens: tuple[common.Token, ...], rng: np.random.Generator) -> tuple[common.Token, ...]:
    lines: dict[str, list[common.Token]] = {}
    for token in tokens:
        lines.setdefault(token.locus, []).append(token)
    return tuple(token for line in line_nulls.inner_order(list(lines.values()), rng) for token in line)


def planted(shape: common.Text, view: View, kind: str, seed: int, language: str = "latin") -> Plant:
    """
    A text of a language written by the cipher of a view on the shape of a manuscript text (module, Plant).

    Raises:
        ValueError: An unknown kind of plant.
    """
    if kind not in PLANTS:
        raise ValueError(f"a plant is one of {PLANTS}, not {kind!r}")

    rng = streams.np_rng(common.SEED, "plant", str(view), kind, seed, len(shape.tokens))
    order = rng.permutation(two_discs.LETTERS)
    plain = iter(order[folded17.plain(language, 4 * len(shape.tokens), 500 + (seed * 1511) % 6000)])
    by_turn = tables(view)
    manuscript = read(shape, view)
    stretches, truth, turns = [], [], []
    tried = left = 0
    for stretch, was_read in zip(shape.stretches, manuscript.letters):
        turn = int(rng.integers(two_discs.PLACES))
        table = by_turn[turn]
        tokens, letters = [], []
        for token, had in zip(stretch.tokens, was_read):
            if kind == "thin" and had < 0:
                tokens.append(token)
                letters.append(UNREAD)
                continue
            word = None
            while word is None:
                letter = int(next(plain))
                word = word_for(table, letter, rng)
                tried += 1
                left += word is None
            tokens.append(common.Token(token.locus, word, (word,), len(word)))
            letters.append(letter)
        stretches.append(dataclasses.replace(stretch, tokens=tuple(tokens)))
        truth.append(np.array(letters, dtype=np.int64))
        turns.append(turn)
    return Plant(common.Text(tuple(stretches)), tuple(truth), tuple(turns), left / max(1, tried))


def word_for(table: two_discs.Table, letter: int, rng: np.random.Generator) -> str | None:
    """A word that writes a letter: one that reads back as that letter alone when there is one; None with no word."""
    written = sorted(set().union(*(table.write(letter, quarter) for quarter in range(two_discs.QUARTERS))))
    if not written:
        return None
    clear = [word for word in written if len(table.letters_of[word]) == 1]
    among = clear or written
    return among[int(rng.integers(len(among)))]


def letters_back(found: Read, plant: Plant) -> tuple[float, float]:
    """Of the words the plant wrote, the share read as the letter written; of the stretches, the share at the true turn."""
    good = total = 0
    for letters, wrote in zip(found.letters, plant.truth):
        total += int((wrote >= 0).sum())
        good += int(((letters == wrote) & (wrote >= 0)).sum())
    same = sum(a == b for a, b in zip(found.turns, plant.turns)) / max(1, len(plant.turns))
    return good / max(1, total), same


def text_of(cell: Cell) -> tuple[common.Text, Plant | None]:
    shape = unit_text(cell.unit, cell.pages)
    if not cell.plant:
        return shape, None
    plant = planted(shape, cell.view, cell.plant, cell.seed)
    return plant.text, plant


def text_row(cell: Cell) -> dict:
    text, plant = text_of(cell)
    started = time.time()
    found = read(text, cell.view)
    verdict = judged(found, cell.view.gaps)
    row = {
        "cell": cell.name,
        "part": "text",
        "words": len(text.tokens),
        "stretches": len(text.stretches),
        "read": round(found.read_share(), 4),
        "letters": verdict.letters,
        "c": round(verdict.c, 4),
        "e": round(verdict.e, 4),
        "turns": list(found.turns),
        "latin": verdict.latin[:LATIN_SHOWN],
        "seconds": round(time.time() - started, 1),
    }
    if plant is not None:
        back, same = letters_back(found, plant)
        row |= {"letters_back": round(back, 4), "true_turns": round(same, 4), "left_out": round(plant.left_out, 4)}
    return row


def null_row(cell: Cell, kind: str, tick=None) -> dict:
    """
    The draws of one null of a cell (module, Nulls).

    Raises:
        ValueError: An unknown null.
    """
    if kind not in NULLS:
        raise ValueError(f"a null is one of {NULLS}, not {kind!r}")

    text, _ = text_of(cell)
    rng = streams.np_rng(common.SEED, "null", cell.name, kind)
    started = time.time()
    cs, es, shares = [], [], []
    for draw in range(common.DRAWS):
        if kind == "matched":
            found = read(text, cell.view, seed=common.SEED + draw)
        else:
            found = read(null_text(text, kind, rng), cell.view)
        verdict = judged(found, cell.view.gaps)
        cs.append(round(verdict.c, 4))
        es.append(round(verdict.e, 4))
        shares.append(round(found.read_share(), 4))
        if tick is not None:
            tick()
    return {
        "cell": cell.name,
        "part": kind,
        "c": cs,
        "e": es,
        "read": shares,
        "seconds": round(time.time() - started, 1),
    }


def part_row(cell: Cell, part: str, tick=None) -> dict:
    return text_row(cell) if part == "text" else null_row(cell, part, tick)


def stored(path: Path) -> dict[str, dict[str, dict]]:
    found: dict[str, dict[str, dict]] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            row = json.loads(line)
            found.setdefault(row["cell"], {})[row["part"]] = row
    return found


def views() -> list[View]:
    """The views of the reader: the three ways of copying of the brief, each with either inner ring."""
    return [
        View("whole", "whole", 0, "v4"),
        View("head.row", "tail.row", 0, "drawn"),
        View("head.without", "tail.with", 0, "v3"),
        View("sign", "tail.row", 0, "drawn"),
        View("head.row", "tail.row", 0, "drawn", reach=1),
    ]


def plant_cells(which: str) -> list[Cell]:
    """
    The planted cells of a set: `probe` = hand 2 over 12 pages, full and thin (thin with both ways of the unread
    words); `gate` = every unit and length for the views whose probe passed.

    Raises:
        ValueError: An unknown set.
    """
    if which == "probe":
        out = []
        for view in views():
            out.append(Cell("hand 2", 12, view, "full"))
            out.append(Cell("hand 2", 12, view, "thin"))
            out.append(Cell("hand 2", 12, dataclasses.replace(view, gaps="skip"), "thin"))
        return out
    if which == "hand3":
        row_cut = views()[1]
        return [
            Cell("hand 3", 12, row_cut, "thin"),
            Cell("hand 3", 12, dataclasses.replace(row_cut, gaps="skip"), "thin"),
        ]
    if which != "gate":
        raise ValueError(f"a set of plants is probe, hand3 or gate, not {which!r}")
    have = stored(OUT / "plant.jsonl")
    other_texts = [Cell(unit, pages, view, "thin") for view in probe_read() for unit, pages in GATE_TEXTS]
    again = [dataclasses.replace(cell, seed=SECOND_SEED) for cell in first_seed_cells() if is_read(cell, have)]
    return other_texts + again


def probe_read() -> list[View]:
    """The views, each with its way of the unread words, whose thin plant of the probe was READ."""
    have = stored(OUT / "plant.jsonl")
    return [cell.view for cell in plant_cells("probe") if cell.plant == "thin" and is_read(cell, have)]


def first_seed_cells() -> list[Cell]:
    """Every thin plant of the first seed the sets hold: the probe, hand 3 under the row cut, the gate's other texts."""
    thin = [cell for cell in plant_cells("probe") + plant_cells("hand3") if cell.plant == "thin"]
    return thin + [Cell(unit, pages, view, "thin") for view in probe_read() for unit, pages in GATE_TEXTS]


def is_read(cell: Cell, have: dict[str, dict[str, dict]]) -> bool:
    return "text" in have.get(cell.name, {}) and verdict_of(have[cell.name])["read"]


def cells_of(which: str) -> list[Cell]:
    return manuscript_cells(registered()) if which == "manuscript" else plant_cells(which)


def manuscript_cells(registration: dict) -> list[Cell]:
    return [Cell(entry["unit"], entry["pages"], View(**entry["view"])) for entry in registration["manuscript"]]


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def register(note: str) -> None:
    """
    The registration before the manuscript: the rule, what the probe and the gate read, the cells to run and the
    prints of the files and of the reading layer. A text of the manuscript is run under a view only when the thin
    plants of both seeds of that view on that text were READ.

    Raises:
        ValueError: A registration is already there (a new one is a new file by hand, the old kept as void).
    """
    if REGISTRATION.exists():
        raise ValueError(f"{REGISTRATION} exists: move it aside as void with its reason, then register again")

    plants = stored(OUT / "plant.jsonl")
    judged = {name: verdict_of(parts) for name, parts in plants.items() if "text" in parts}
    entries = []
    for cell in first_seed_cells():
        second = dataclasses.replace(cell, seed=SECOND_SEED)
        if is_read(cell, plants) and is_read(second, plants):
            entries.append(
                {
                    "unit": cell.unit,
                    "pages": cell.pages,
                    "view": dataclasses.asdict(cell.view),
                    "plants_read": [cell.name, second.name],
                }
            )
    body = {
        "name": "two_disc_section_reader",
        "origin": "hypothesis of an outside reader (remotefox/remotefox_otoceni_a_uprava.md), taken up on RemoteFox's word of 7 Dec 2026; not his sentence",
        "question": "does a stretch of the manuscript read as a language when the inner disc of the wheel stands at one turn per paragraph and a word is what lies on the spoke of one sign of the row?",
        "rule": READ_RULE,
        "nulls": list(NULLS),
        "draws": common.DRAWS,
        "plant": "thin: only as many words of every stretch as the reader reads there in the manuscript are words of the cipher; the power the reader has at the share of words the cipher writes",
        "note": note,
        "plants_read": sorted(name for name, found in judged.items() if found["read"]),
        "plants_not_read": sorted(name for name, found in judged.items() if found["complete"] and not found["read"]),
        "plants_incomplete": sorted(name for name, found in judged.items() if not found["complete"]),
        "manuscript": entries,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(f"registered {rule.registration_sha(body)}: {len(entries)} texts of the manuscript -> {REGISTRATION}")


def registered() -> dict:
    """
    The registration, checked against the files as they are now.

    Raises:
        ValueError: No registration, an edited one, or a file or the reading layer changed since.
    """
    if not REGISTRATION.exists():
        raise ValueError("no registration: run `register` after the gate")
    kept = json.loads(REGISTRATION.read_text())
    if rule.registration_sha(kept["registration"]) != kept["sha256"]:
        raise ValueError("the registration was edited after it was written")
    changed = [name for name, sha in file_shas().items() if kept["registration"]["files"].get(name) != sha]
    if changed:
        raise ValueError(f"changed since the registration: {', '.join(changed)}")
    if kept["registration"]["sources"] != sources.fingerprint():
        raise ValueError("the reading layer changed since the registration")
    return kept["registration"]


def path_of(which: str) -> Path:
    return OUT / ("manuscript.jsonl" if which == "manuscript" else "plant.jsonl")


def run(cells: list[Cell], path: Path, minutes: float) -> None:
    started = time.time()
    for cell in cells:
        for part in ("text", *NULLS):
            if part in stored(path).get(cell.name, {}):
                continue
            if time.time() - started > minutes * 60:
                print("out of time", file=sys.stderr)
                return
            row = part_row(cell, part)
            with path.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(f"{cell.name} | {part} done in {row['seconds']} s", file=sys.stderr, flush=True)


def verdict_of(parts: dict[str, dict]) -> dict:
    text = parts["text"]
    out = {}
    for measure in ("c", "e"):
        out[measure] = {kind: common.above(text[measure], parts[kind][measure]) for kind in NULLS if kind in parts}
    complete = all(kind in parts for kind in NULLS)
    out["read"] = complete and all(count == common.DRAWS for found in out.values() for count in found.values())
    out["complete"] = complete
    return out


def table(path: Path) -> None:
    print(
        f"rule: READ = {READ_RULE}; `above` = the number of the {common.DRAWS} draws of a null the text stands above\n"
    )
    for name, parts in stored(path).items():
        if "text" not in parts:
            continue
        text = parts["text"]
        verdict = verdict_of(parts)
        line = f"{name}\n    words {text['words']} read {text['read']:.3f} letters {text['letters']} C {text['c']:.3f} E {text['e']:.3f}"
        if "letters_back" in text:
            line += f" | letters back {text['letters_back']:.3f} true turns {text['true_turns']:.3f} left out {text['left_out']:.3f}"
        for kind in NULLS:
            if kind in parts:
                null = parts[kind]
                line += f"\n    {kind:8} C {np.nanmean(null['c']):.3f} (max {np.nanmax(null['c']):.3f}) above {verdict['c'][kind]:2d} | E {np.nanmean(null['e']):.3f} (max {np.nanmax(null['e']):.3f}) above {verdict['e'][kind]:2d} | read {np.mean(null['read']):.3f}"
        state = "READ" if verdict["read"] else ("not read" if verdict["complete"] else "incomplete")
        print(line + f"\n    -> {state}\n    latin: {text['latin'][:160]}\n")


def profile() -> None:
    """How far a full plant is from the manuscript: the words the cipher writes against the words of the text."""
    print(
        "how a plant differs from the manuscript, hand 2 over 12 pages; `read` = the share of words read as one letter at the stretch's best turn\n"
    )
    shape = unit_text("hand 2", 12)
    own = collections.Counter(token.written for token in shape.tokens)
    print(
        f"manuscript: words {len(shape.tokens)}, distinct {len(own)}, mean length {np.mean([len(token.written) for token in shape.tokens]):.2f} letters of EVA"
    )
    print("  most frequent: " + ", ".join(f"{word} {count}" for word, count in own.most_common(15)))
    for view in views():
        found = read(shape, view)
        ever = set().union(*(table.vocabulary() for table in tables(view)))
        writable = np.mean([any(reading in ever for reading in token.readings) for token in shape.tokens])
        plant = planted(shape, view, "full", 0)
        words = collections.Counter(token.written for token in plant.text.tokens)
        shared = sum(count for word, count in words.items() if word in own) / len(plant.text.tokens)
        numbered = np.mean(
            ["@" in token.written or "v" in token.written or "x" in token.written for token in plant.text.tokens]
        )
        print(f"\nview {view}")
        print(
            f"  manuscript: read {found.read_share():.3f} at the best turn of every stretch; words some turn writes {writable:.3f}; words the cipher writes over all turns {len(ever)}"
        )
        print(
            f"  plant: distinct {len(words)}, mean length {np.mean([len(token.written) for token in plant.text.tokens]):.2f}, words that are words of this manuscript text {shared:.3f}, words with a sign the text never writes {numbered:.3f}, letters left out {plant.left_out:.3f}"
        )
        print("  most frequent: " + ", ".join(f"{word} {count}" for word, count in words.most_common(15)))
        print("  a line: " + " ".join(token.written for token in plant.text.tokens[:12]))


def verdict() -> None:
    """The registered texts of the manuscript against their nulls, and the count that decides."""
    registration = registered()
    have = stored(path_of("manuscript"))
    cells = manuscript_cells(registration)
    print(f"registered {registration['time_utc']}; rule: READ = {READ_RULE}\n")
    table(path_of("manuscript"))
    done = [cell for cell in cells if "text" in have.get(cell.name, {}) and verdict_of(have[cell.name])["complete"]]
    read_cells = [cell for cell in done if verdict_of(have[cell.name])["read"]]
    print(f"registered texts {len(cells)}, complete {len(done)}, READ {len(read_cells)}")
    for cell in read_cells:
        print(f"  READ: {cell.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("profile", "plant", "table", "register", "manuscript", "verdict"))
    parser.add_argument("--set", default="probe")
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--only", type=int, help="only the cell of this number of the set")
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if args.what == "profile":
        profile()
    elif args.what == "table":
        table(OUT / "plant.jsonl")
    elif args.what == "register":
        register(args.note)
    elif args.what == "verdict":
        verdict()
    else:
        which = "manuscript" if args.what == "manuscript" else args.set
        cells = cells_of(which)
        run(cells if args.only is None else [cells[args.only]], path_of(which), args.minutes)


if __name__ == "__main__":
    main()
