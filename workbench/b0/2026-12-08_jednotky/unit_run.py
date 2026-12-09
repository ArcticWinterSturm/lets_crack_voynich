"""
The readers of unit_common.py (family U: two to four letters per word, one per unit; family K: the letter is the step
of the anchor between neighbouring words) on planted texts and on the manuscript, cell by cell.

Question  does a stretch of one hand read as a language when every unit of a word carries a letter of one alphabet
          of seventeen (U), or when a letter is the step of the word's anchor on the row of ring 2 from the word
          before (K)?
Measure   the battery's C (Latin bits per letter after its solver) and E (share of letters inside Latin forms) of
          the held-out part read with the key searched on the learning part; beside, the reader's own `order` and
          the share of held-out letters left unread.
Null      unit_common.nulls_of(axis): line, adjust, slots, sections, items (U); line, r2_order, adjust (K). DRAWS
          draws each, every draw searched anew and put through the same battery. z beside only.
Control   plant: Latin written by the same rule on the shape of the stretch with its own words, no filler, no
          slips. First the probe of power (the text and the null `line`): a cell whose plant does not stand above
          every draw of `line` in C and in E is UNDECIDED and goes no further. Then the gate (every null of the
          axis). READ = C and E above every draw of every null. A plant that is READ is searched once more from a
          second seed; a view passes when every unit of its length is READ under both. The manuscript is run only
          after `register`, once, on the views that passed, under both seeds.
          Cross check: a plant of family U read by the readers of one letter per word (S: stem -> letter, K: anchor
          and shift) and of two (A: stem and adjustment) of workbench/b0/2026-12-08_dvojice, and their plants read
          by readers of family U; each against `line`.
Merged    what unit_common says.

Rows are appended to the .jsonl, one per text and one per null of a cell; what is there is skipped; --minutes stops.
Run from data/ (X = the path of unit_pool.py's docstring):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_run.py shapes
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_run.py plant --only '...'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_run.py register --note '...'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_run.py manuscript
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_run.py summary --file plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_run.py verdict
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import datetime
import functools
import dataclasses
from pathlib import Path
from collections.abc import Callable

import numpy as np

import pair_common as pair
import unit_common as unit
import spoj_common as spoj
from box import sources
from box.battery import decrypt
from box.control import rule
from box.control import streams
from box.plaintext import folded17

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-08_units_per_word_and_step"
REGISTRATION = OUT / "registration.json"
HANDS = ("hand 2", "hand 3")
SPECIAL = ("f57r+f88v>f66r", "f66r>f57r+f88v")
GROUPS = (
    ("12 pages", 12, HANDS),
    ("6 pages", 6, HANDS),
    ("f57r+f88v>f66r", 3, SPECIAL[:1]),
    ("f66r>f57r+f88v", 3, SPECIAL[1:]),
)
MEASURES = ("c", "e")
SEARCHES = (1, 2)
READ_RULE = f"C and E above all {unit.DRAWS} draws of each of the nulls of the axis"
LATIN_SHOWN = 400
SHAPE_RULE = "shape_fits"
LANGUAGE = "latin"
FOREIGN_READERS = {"S": pair.Axis("S"), "K1": pair.Axis("K", rule="tall"), "A": pair.Axis("A", "stem", "12")}
FOREIGN_WRITERS = {"K1": pair.Axis("K", rule="tall"), "A": pair.Axis("A", "stem", "12")}
CROSS_WRITERS = (
    unit.Axis("U", "canon", "one", "text"),
    unit.Axis("U", "slots", "position", "text"),
    unit.Axis("U", "fewest", "one", "text"),
)
FILES = (
    "workbench/b0/2026-12-08_jednotky/unit_common.py",
    "workbench/b0/2026-12-08_jednotky/unit_run.py",
    "workbench/b0/2026-12-08_dvojice/pair_common.py",
    "workbench/b0/2026-12-07_spoj/spoj_text.py",
    "workbench/b0/2026-12-07_spoj/spoj_common.py",
    "workbench/b0/2026-12-07_kotva/anchor_common.py",
    "workbench/b0/2026-12-05_homofon/homofon_common.py",
    "workbench/b0/2026-12-04_kmen/stem_common.py",
    "scripts/box/battery/many_to_one_groups.py",
    "scripts/box/battery/many_to_one_groups_native.c",
    "scripts/box/battery/many_to_one.py",
    "scripts/box/battery/many_to_one_native.c",
    "scripts/box/battery/additive_key.py",
    "scripts/box/battery/additive_key_native.c",
    "scripts/box/battery/section_key.py",
    "scripts/box/battery/stem_runs.py",
    "scripts/box/battery/edit_digits.py",
    "scripts/box/battery/decrypt.py",
    "scripts/box/control/line_nulls.py",
    "scripts/box/control/dealt_values.py",
    "scripts/box/control/section_nulls.py",
    "scripts/box/wheel/windows.py",
    "scripts/box/plaintext/folded17.py",
)


@dataclasses.dataclass(frozen=True)
class Cell:
    """
    A text read by an axis: the manuscript (no writer) or a plant written by the rule of `writer`. `foreign`: ""
    or, for the cross check, "reader X" (the plant of `writer` read by reader X of FOREIGN_READERS, `axis` is the
    writer) or "writer X" (a plant of FOREIGN_WRITERS read by `axis`).
    """

    unit: str
    pages: int
    axis: unit.Axis
    writer: unit.Axis | None = None
    seed: int = 1
    search: int = 1
    foreign: str = ""

    @property
    def name(self) -> str:
        what = "manuscript"
        if self.foreign.startswith("writer"):
            what = f"plant by {self.foreign} seed {self.seed}"
        elif self.writer is not None:
            what = f"plant by {self.writer}{' unit by unit' * (self.writer.family == 'U')} seed {self.seed}"
        reader = self.foreign if self.foreign.startswith("reader") else str(self.axis)
        return f"{self.unit} {self.pages} pages | {reader} | {LANGUAGE} | {what} | search {self.search}"

    @property
    def crossed(self) -> bool:
        return bool(self.foreign) or (self.writer is not None and self.writer != self.axis)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "what",
        choices=(
            "shapes",
            "anchors",
            "stock",
            "plant",
            "register",
            "manuscript",
            "table",
            "summary",
            "profiles",
            "verdict",
            "gate",
        ),
    )
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--note", default="")
    parser.add_argument("--languages", nargs="*", default=["latin", "italian", "occitan", "mhg"])
    parser.add_argument("--file", default="plant")
    parser.add_argument("--only", default="", help="run only the cells whose name holds this text")
    args = parser.parse_args()
    if args.what == "anchors":
        print(sources.banner(sources.pages(language="B")))
        anchors()
    elif args.what == "stock":
        print(sources.banner(sources.pages(language="B")))
        stock(args.languages)
    elif args.what == "shapes":
        print(sources.banner(sources.pages(language="B")))
        shapes()
    elif args.what == "plant":
        print(sources.banner(sources.pages(language="B")))
        run([cell for cell in plant_cells() if args.only in cell.name], OUT / "plant.jsonl", args.minutes)
    elif args.what == "register":
        register(args.note)
    elif args.what == "manuscript":
        cells = manuscript_cells(registered())
        print(sources.banner(sources.pages(language="B")))
        run([cell for cell in cells if args.only in cell.name], OUT / "manuscript.jsonl", args.minutes)
    elif args.what == "verdict":
        verdict()
    elif args.what == "gate":
        gate()
    elif args.what == "summary":
        summary(OUT / f"{args.file}.jsonl")
    elif args.what == "profiles":
        profiles(OUT / f"{args.file}.jsonl")
    else:
        table(OUT / f"{args.file}.jsonl")


def axes_u(sectional: tuple[tuple[str, str, int], ...]) -> list[unit.Axis]:
    """Family U: every split under one map and under a map per position, a key per page, and the given settings per section (key, grain, modes)."""
    out = []
    for split in unit.SPLITS:
        own = "position" if split == "slots" else "one"
        out += [unit.Axis("U", split, maps, "text") for maps in ("one", "position")]
        out.append(unit.Axis("U", split, own, "page"))
        out += [unit.Axis("U", split, own, key, grain, modes) for key, grain, modes in sectional]
    return out


def axes_k(edit: bool) -> list[unit.Axis]:
    """Family K: every rule, lag, with and without the step over the line end, a bare stem a break or a place of its own; with `edit` also the shift per edit (over lines only: its search is four times the work)."""
    out = [
        unit.Axis("K", rule=anchor, lag=lag, lines=lines, bare=bare)
        for anchor in ("tall", "first", "last")
        for lag in (1, 2)
        for lines in (True, False)
        for bare in ("break", "own")
    ]
    if edit:
        out += [
            unit.Axis("K", rule=anchor, lag=lag, bare="own", edit=True)
            for anchor in ("tall", "first", "last")
            for lag in (1, 2)
        ]
    return out


def axes_k_clean() -> list[unit.Axis]:
    """
    Family K on the cleaned stretch, the step over two words the main axis: every rule, a bare stem a break or a
    place of its own, the step over the line end; the text with the `l` words cut, without the first lines, both,
    both without the words with a bench (the beats change places there), and both with a bench word a reset; the
    step from the word before on the text cleaned of both.
    """
    cleaned = (
        ("ljoint", ""),
        ("nofirst", ""),
        ("ljoint nofirst", ""),
        ("ljoint nofirst nobench", ""),
        ("ljoint nofirst", "reset"),
    )
    out = [
        unit.Axis("K", rule=anchor, lag=2, bare=bare, text=text, bench=bench)
        for anchor in ("tall", "first", "last")
        for bare in ("break", "own")
        for text, bench in cleaned
    ]
    return out + [
        unit.Axis("K", rule=anchor, lag=1, bare=bare, text="ljoint nofirst")
        for anchor in ("tall", "first", "last")
        for bare in ("break", "own")
    ]


def view_axes() -> list[tuple[str, int, tuple[str, ...], unit.Axis]]:
    """Every view: a length (GROUPS) and an axis that is run on it."""
    full = (
        ("shift", "page", 0),
        ("shift", "paragraph", 0),
        ("modes", "page", 2),
        ("modes", "paragraph", 2),
        ("modes", "page", 3),
        ("modes", "paragraph", 3),
    )
    short = (("shift", "paragraph", 0), ("modes", "paragraph", 2))
    out = []
    for label, pages, units in GROUPS:
        sectional = full if label == "12 pages" else () if label == "6 pages" else short
        out += [(label, pages, units, axis) for axis in axes_u(sectional) + axes_k(label != "6 pages")]
        out += [(label, pages, units, axis) for axis in axes_k_clean() if label != "6 pages"]
    return out


def plant_cells() -> list[Cell]:
    """The plants of every view; the cross check (module); and the second search of every plant the file says is READ."""
    base = [Cell(name, pages, axis, axis) for _, pages, units, axis in view_axes() for name in units]
    crossed = [
        Cell(name, 12, writer, writer, foreign=f"reader {reader}")
        for writer in CROSS_WRITERS
        for reader in FOREIGN_READERS
        for name in HANDS
    ]
    crossed += [
        Cell(name, 12, axis, None, foreign=f"writer {writer}")
        for axis in CROSS_WRITERS
        for writer in FOREIGN_WRITERS
        for name in HANDS
    ]
    have = stored(OUT / "plant.jsonl")
    again = [dataclasses.replace(cell, search=2) for cell in base if view_stands(cell, have, "read")]
    return base + crossed + again


def siblings(cell: Cell) -> list[Cell]:
    """The cells of the view of a plain plant cell: one per unit of its length, under the first search."""
    units = next(units for _, pages, units in GROUPS if pages == cell.pages and cell.unit in units)
    return [dataclasses.replace(cell, unit=name, search=1) for name in units]


def keeps_shape(parts: dict[str, dict]) -> bool:
    """Whether the plant of a cell keeps the shape of the manuscript by the rule in force (SHAPE_RULE); a plant of family K has no such rule."""
    return parts.get("text", {}).get(SHAPE_RULE, True)


def view_stands(cell: Cell, have: dict[str, dict[str, dict]], key: str) -> bool:
    """Whether every unit of the view of a plant cell has `key` (probe, read) true under the first search and a plant that keeps the shape."""
    mine = [(have.get(other.name, {}), other) for other in siblings(cell)]
    return all(keeps_shape(parts) and verdict_of(parts, other).get(key) for parts, other in mine)


def manuscript_cells(registration: dict) -> list[Cell]:
    out = []
    for entry in registration["manuscript"]:
        axis = unit.Axis(**entry["axis"])
        out += [Cell(name, entry["pages"], axis, search=search) for name in entry["units"] for search in SEARCHES]
    return out


def run(cells: list[Cell], path: Path, minutes: float) -> None:
    """The parts of the cells that are not in the file yet and are worth running, appended one by one."""
    OUT.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    todo = [(cell, part) for cell in cells for part in parts_of(cell) if part not in stored(path).get(cell.name, {})]
    print(f"{len(cells)} cells, {len(todo)} parts to do", flush=True)
    for cell, part in todo:
        if time.monotonic() - started > minutes * 60:
            print("out of time, run again to go on", flush=True)
            return

        have = stored(path).get(cell.name, {})
        if part in have or not worth_running(cell, part, have):
            continue

        row = part_row(cell, part)
        with path.open("a") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        have = stored(path)[cell.name]
        if "text" in have:
            print(line_of(cell, have), flush=True)
    print("all parts done", flush=True)


def parts_of(cell: Cell) -> tuple[str, ...]:
    return "text", *(("line",) if cell.crossed else unit.nulls_of(cell.axis))


def worth_running(cell: Cell, part: str, have: dict[str, dict]) -> bool:
    """
    The probe of power: for a plant a null after `line` is run only when its C and E stand above every draw of
    `line`. The second search of a plant runs every part at once: its view is READ under the first already.
    """
    if cell.writer is None and not cell.foreign or part in ("text", "line") or cell.search > 1:
        return True
    if "text" not in have or "line" not in have:
        return False
    return all(above(have["text"][key], have["line"][key]) == unit.DRAWS for key in MEASURES)


def part_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """One row of the file: the text of a cell or one of its nulls, with its name and the time it took."""
    began = time.monotonic()
    row = text_row(cell) if part == "text" else null_row(cell, part, tick)
    return {"cell": cell.name, "part": part} | row | {"seconds": round(time.monotonic() - began, 1)}


@functools.cache
def model() -> folded17.Model:
    return folded17.trained(LANGUAGE, folded17.held_out_text(LANGUAGE))


@functools.cache
def text_of(
    cell_unit: str, pages: int, writer: unit.Axis | None, foreign: str, seed: int, clean: str = ""
) -> tuple[pair.Text, np.ndarray | None, float, np.ndarray]:
    """The text of a cell (the manuscript or a plant), the letters the plant wrote, the share it skipped and its settings."""
    none = np.zeros(0, dtype=np.int64)
    if foreign.startswith("writer"):
        shape = pair.manuscript(cell_unit, pages, False, False)
        plant = pair.planted(shape, FOREIGN_WRITERS[foreign.split()[1]], LANGUAGE, 0.0, seed)
        return plant.text, None, plant.skipped, none, {}
    shape = unit.manuscript(cell_unit, pages, clean)
    if writer is None:
        return shape, None, 0.0, none, {}

    found = unit.planted(shape, writer, LANGUAGE, seed)
    return found.text, found.truth, found.skipped, found.settings, found.how


def reading(
    cell: Cell, text: pair.Text, kind: str, drawn: np.random.Generator | None, search: np.random.Generator
) -> unit.Read | pair.Read:
    """A text of a cell (or one draw of a null of it) read by the reader of the cell."""
    if cell.foreign.startswith("reader"):
        axis = FOREIGN_READERS[cell.foreign.split()[1]]
        halved = pair.halved(text, axis.split)
        return (
            pair.read(halved, axis, model(), search)
            if kind == "text"
            else pair.null_read(halved, axis, kind, model(), drawn, search)
        )
    if kind != "text":
        return unit.null_read(text, cell.axis, kind, model(), drawn, search)
    return unit.read(text if cell.axis.family == "K" else unit.cut(text, cell.axis.split), cell.axis, model(), search)


def text_row(cell: Cell) -> dict:
    """The text of a cell read and put through the battery."""
    text, truth, skipped, settings, how = text_of(
        cell.unit, cell.pages, cell.writer, cell.foreign, cell.seed, cell.axis.text
    )
    found = reading(cell, text, "text", None, streams.np_rng(unit.SEED, cell.name, "text"))
    judged = spoj.judged(found)
    row: dict = {
        "words": len(text),
        "held_letters": judged.letters,
        "learned_letters": found.learned_letters,
        "unread": round(found.unread, 4),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
        "c": round(judged.c, 4),
        "e": round(judged.e, 4),
        "latin": judged.latin[:LATIN_SHOWN],
    }
    if isinstance(found, unit.Read):
        row["profile"] = unit.profile(text, cell.axis)
        if len(found.settings):
            values, counts = np.unique(found.settings[found.settings >= 0], return_counts=True)
            row["settings"] = {str(int(value)): int(count) for value, count in zip(values, counts)}
    if cell.writer is not None or cell.foreign:
        row["skipped"] = round(skipped, 4)
    if truth is not None and isinstance(found, unit.Read):
        row["back"] = round(unit.letters_back(found, truth), 3)
        if not cell.axis.keyless:
            row["fit_found"] = round(unit.key_fit(text, cell.axis, found.every, found.settings, model()), 4)
            row["fit_planted"] = round(unit.key_fit(text, cell.axis, truth, settings, model()), 4)
        row["profile_manuscript"] = unit.profile(unit.manuscript(cell.unit, cell.pages, cell.axis.text), cell.axis)
        if cell.axis.family == "U":
            row["how"] = {key: round(value, 4) for key, value in how.items()}
            row["profile_fits"] = unit.profile_fits(row["profile"], row["profile_manuscript"])
            row["shape_fits"] = unit.shape_fits(row["profile"], row["profile_manuscript"], how)
    return row


def null_row(cell: Cell, kind: str, tick: Callable[[], None] | None = None) -> dict:
    """DRAWS draws of one null of a cell, each searched anew and put through the battery; `tick` after every draw."""
    text = text_of(cell.unit, cell.pages, cell.writer, cell.foreign, cell.seed, cell.axis.text)[0]
    values: dict[str, list[float]] = {"order": [], "c": [], "e": [], "unread": []}
    for draw in range(unit.DRAWS):
        drawn = streams.np_rng(unit.SEED, cell.name, kind, draw)
        search = streams.np_rng(unit.SEED, cell.name, kind, draw, "search")
        found = reading(cell, text, kind, drawn, search)
        judged = spoj.judged(found)
        values["order"].append(round(found.order, 4))
        values["c"].append(round(judged.c, 4))
        values["e"].append(round(judged.e, 4))
        values["unread"].append(round(found.unread, 4))
        if tick is not None:
            tick()
    return values


def stored(path: Path) -> dict[str, dict[str, dict]]:
    """Per cell its rows by part (`text` or the name of a null)."""
    out: dict[str, dict[str, dict]] = {}
    if path.exists():
        for row in map(json.loads, path.read_text().splitlines()):
            out.setdefault(row["cell"], {})[row["part"]] = row
    return out


def above(value: float, nulls: list[float]) -> int:
    return int(sum(value > null for null in nulls))


def verdict_of(parts: dict[str, dict], cell: Cell) -> dict:
    """
    Per value and null the number of draws under the text and z; `probe` (C and E above every draw of `line`) and,
    once every null of the cell is in or the probe failed, `read` by READ_RULE.
    """
    if "text" not in parts:
        return {}

    text = parts["text"]
    out: dict = {"above": {}, "z": {}}
    for kind, nulls in parts.items():
        if kind == "text":
            continue
        for key in ("order", *MEASURES):
            out["above"][f"{key} {kind}"] = above(text[key], nulls[key])
            out["z"][f"{key} {kind}"] = round(decrypt.z_against(text[key], np.array(nulls[key])), 2)
    if "c line" in out["above"]:
        out["probe"] = all(out["above"][f"{key} line"] == unit.DRAWS for key in MEASURES)
    names = [f"{key} {kind}" for key in MEASURES for kind in parts_of(cell)[1:]]
    if all(found in out["above"] for found in names):
        out["read"] = all(out["above"][found] == unit.DRAWS for found in names)
    elif out.get("probe") is False:
        out["read"] = False
    return out


def line_of(cell: Cell, parts: dict[str, dict]) -> str:
    text = parts["text"]
    found = verdict_of(parts, cell)
    words = [cell.name, f"held letters {text['held_letters']} unread {text['unread']:.3f}"]
    words += [f"{key} {text[key]:.2f}" for key in ("back", "skipped", "fit_found", "fit_planted") if key in text]
    for key in ("order", *MEASURES):
        nulls = " ".join(
            f"{kind} {np.median(parts[kind][key]):.3f} over {found['above'][f'{key} {kind}']} z {found['z'][f'{key} {kind}']:+.1f}"
            for kind in parts
            if kind != "text"
        )
        words.append(f"{key} {text[key]:.3f} [{nulls}]")
    words += [f"{key} {found[key]}" for key in ("probe", "read") if key in found]
    return " | ".join(words)


def every_cell(path: Path) -> dict[str, Cell]:
    cells = (
        plant_cells()
        if path.name == "plant.jsonl"
        else manuscript_cells(json.loads(REGISTRATION.read_text())["registration"])
    )
    return {cell.name: cell for cell in cells}


def table(path: Path) -> None:
    cells = every_cell(path)
    for name, parts in stored(path).items():
        if "text" in parts and name in cells:
            print(line_of(cells[name], parts))


def summary(path: Path) -> None:
    """A line per cell: unread, letters back and skipped (plants), C and E with the lowest number of draws under them over the nulls of the cell and the lowest z, the probe and the rule."""
    cells = every_cell(path)
    print(
        "cell | held letters | unread | back | skipped | C (draws under, lowest z) | E (draws under, lowest z) | probe | read"
    )
    for name, parts in stored(path).items():
        if "text" not in parts or name not in cells:
            continue

        text, found = parts["text"], verdict_of(parts, cells[name])
        shown = []
        for key in MEASURES:
            have = [kind for kind in parts_of(cells[name])[1:] if f"{key} {kind}" in found["above"]]
            under = min((found["above"][f"{key} {kind}"] for kind in have), default=-1)
            z = min((found["z"][f"{key} {kind}"] for kind in have), default=float("nan"))
            shown.append(f"{text[key]:.3f} ({under}, {z:+.1f})")
        back = f"{text['back']:.2f}" if "back" in text else "-"
        skipped = f"{text['skipped']:.2f}" if "skipped" in text else "-"
        print(
            f"{name} | {text['held_letters']} | {text['unread']:.3f} | {back} | {skipped} | {shown[0]} | {shown[1]} | "
            f"{found.get('probe', '?')} | {found.get('read', '?')}"
        )


def profiles(path: Path) -> None:
    """How far every plant is from the manuscript it is written on."""
    for name, parts in stored(path).items():
        text = parts.get("text", {})
        if "profile_manuscript" not in text:
            continue

        pairs = " ".join(f"{key} {text['profile_manuscript'][key]} / {text['profile'][key]}" for key in text["profile"])
        print(f"{name}: manuscript / plant: {pairs} | skipped {text['skipped']}")


def shapes() -> None:
    """Per stretch and split of family U and rule of family K what the reader is given (unit_common.profile)."""
    for _, pages, units in GROUPS:
        for name in units:
            text = unit.manuscript(name, pages)
            held = unit.held_pages(text)[text.page]
            print(f"{text.name}: {len(text)} words, {int(held.sum())} on the held-out pages")
            for split in unit.SPLITS:
                print(f"  U {split}: {unit.profile(text, unit.Axis('U', split, 'one', 'text'))}")
            for anchor in ("tall", "first", "last"):
                print(f"  K {anchor}: {unit.profile(text, unit.Axis('K', rule=anchor, bare='own'))}")


def stock(languages: list[str]) -> None:
    """
    Can the words of a stretch write a language when a unit is a letter? Per hand, split, maps and language the
    profile of the plant written unit by unit against the manuscript (units per word, word types, entropy of the
    units), the share of words that had to be put together because the stretch has no word for their letters, and
    the shares reshaped, broken and skipped. No reader is run. Below, from plant_own_words.jsonl, the other
    direction for Latin: a scribe held to the words of the stretch (the longest word that spells the next letters),
    the share of letters he cannot write and the units per word he ends on.
    """
    print(
        "stretch | split maps | language | manuscript / plant: units per word, word types, unit bits | composed reshaped broken skipped | shape_fits profile_fits"
    )
    for name in HANDS:
        shape = unit.manuscript(name, 12)
        for split in unit.SPLITS:
            for maps in ("one", "position"):
                axis = unit.Axis("U", split, maps, "text")
                mine = unit.profile(shape, axis)
                for language in languages:
                    try:
                        plant = unit.planted(shape, axis, language, 1)
                    except ValueError as error:
                        print(f"{name} | {split} {maps} | {language} | not written: {error}", flush=True)
                        continue

                    made = unit.profile(plant.text, axis)
                    shown = ", ".join(f"{mine[key]} / {made[key]}" for key in unit.PROFILE_KEYS)
                    how = " ".join(f"{plant.how[key]:.3f}" for key in ("composed", "reshaped", "broken", "skipped"))
                    print(
                        f"{name} | {split} {maps} | {language} | {shown} | {how} | {unit.shape_fits(made, mine, plant.how)} {unit.profile_fits(made, mine)}",
                        flush=True,
                    )
    print(
        "\nheld to the words of the stretch (Latin, the writer until 8 Dec 2026 18:40): cell | letters skipped | units per word manuscript / plant | word types manuscript / plant"
    )
    for name, parts in stored(OUT / "plant_own_words.jsonl").items():
        text = parts.get("text", {})
        if "12 pages" in name and "key text" in name and "profile_manuscript" in text:
            was, made = text["profile_manuscript"], text["profile"]
            print(
                f"{name.split(' | latin')[0]} | {text['skipped']:.3f} | {was['units_per_word']} / {made['units_per_word']} | {was['word_classes']} / {made['word_classes']}"
            )


def anchors(draws: int = 500) -> None:
    """
    No reader: the share of pairs of words of a line, one to three words apart, that stand on the same anchor (rule
    tall; two bare stems share no anchor), on every stretch as it is and cleaned, against the inner words of every
    line in a new order (`draws` draws, z in their sigma). The excess two words apart is I429; the question is
    whether cutting the `l` words and leaving out the first lines makes it larger. Two anchors: `head`, the one the
    readers of this probe take (on the stem N4 without the `y` that stands for its ending, so `chedy` is bare), and
    `stem`, the one of I429 (workbench/b0/2026-12-07_spoj/anchor_lags.py: on the whole stem N4, `chedy` stands on
    `y`). And two measures of the CLASS of the word instead of its anchor: `class 3` (the first sign of the stem N4
    is a tall sign, `ch` / `sh`, or anything else; I429) and `class 2` (only the first two classes; a word of the
    third shares nothing).
    """
    print(
        "stretch | text | anchor | words | apart 1: share, null, z | apart 2: share, null, z | apart 3: share, null, z"
    )
    for name, pages in (("hand 2", 12), ("hand 3", 12), ("f57r+f88v>f66r", 3)):
        for clean in ("", "ljoint", "nofirst", "ljoint nofirst", "ljoint nofirst nobench"):
            text = unit.manuscript(name, pages, clean)
            stems = [unit.edit_digits.stem(word) for word in text.units]
            kinds = {
                "head": np.array([unit.stem_runs.anchor(pair.anchor_head(stem), "tall") for stem in stems]),
                "stem": np.array([unit.stem_runs.anchor(stem, "tall") for stem in stems]),
                "class 3": np.array([word_class(stem) for stem in stems]),
                "class 2": np.array([word_class(stem) if word_class(stem) < 2 else -1 for stem in stems]),
            }
            for kind, own in kinds.items():
                found = same_anchor(text, own)
                rng = streams.np_rng(unit.SEED, "anchors", name, clean, kind)
                nulls = np.array([same_anchor(text, own[unit.null_source(text, "line", rng)]) for _ in range(draws)])
                shown = " | ".join(
                    f"{value:.3f}, {nulls[:, at].mean():.3f}, {(value - nulls[:, at].mean()) / max(1e-9, nulls[:, at].std()):+.1f}"
                    for at, value in enumerate(found)
                )
                print(f"{name} {pages} pages | {clean or 'as it is'} | {kind} | {len(text)} | {shown}", flush=True)


def word_class(stem: tuple[str, ...]) -> int:
    """The class of a stem N4 by its first sign, as I429 takes it: 0 a tall sign, 1 `ch` / `sh`, 2 anything else."""
    return 0 if stem[0] in unit.edit_digits.TALL else 1 if stem[0] in ("ch", "sh") else 2


def same_anchor(text: pair.Text, own: np.ndarray) -> list[float]:
    """Per distance 1, 2, 3 the share of pairs of words of a line that far apart with the same anchor."""
    out = []
    for apart in (1, 2, 3):
        inside = text.line[apart:] == text.line[:-apart]
        same = (own[apart:] == own[:-apart]) & (own[apart:] >= 0)
        out.append(float((same & inside).sum() / max(1, inside.sum())))
    return out


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def passed_views(judged: dict[str, dict], plants: dict[str, dict[str, dict]]) -> tuple[list[dict], list[str]]:
    """The views whose plant is READ in every unit under both searches, and the others that were run."""
    entries, undecided, left_out = [], [], []
    for label, pages, units, axis in view_axes():
        names = [Cell(name, pages, axis, axis, search=search).name for name in units for search in SEARCHES]
        if not any(name in judged for name in names):
            continue
        if not in_scope(axis):
            left_out.append(f"{label} | {axis}")
        elif all(judged.get(name, {}).get("read") and keeps_shape(plants[name]) for name in names):
            entries.append({"axis": dataclasses.asdict(axis), "pages": pages, "units": list(units), "length": label})
        else:
            undecided.append(f"{label} | {axis}")
    return entries, undecided + [f"{name} (out of scope)" for name in left_out]


def in_scope(axis: unit.Axis) -> bool:
    """
    What is run on the manuscript of family U (the word stock is its main result, word_stock_run.txt): a key per
    section (page, shift, modes) under any split, and one key for the stretch only where a unit is a piece of an
    item of the wheel or a pair of signs. Family K whole but for the step with a shift per edit: its three views
    whose plant is READ cost a quarter of what the manuscript may cost under the cap of core-hours of this probe
    and the task names the shift as optional; they are left for a run of their own.
    """
    if axis.family == "K":
        return not axis.edit
    return axis.key != "text" or axis.split in ("fewest", "greedy", "pairs")


def gate() -> None:
    """Per view what the probe and the gate said of its plants, with the search that failed told from the limit by `learned`."""
    plants = stored(OUT / "plant.jsonl")
    cells = every_cell(OUT / "plant.jsonl")
    judged = {
        name: verdict_of(parts, cells[name]) for name, parts in plants.items() if "text" in parts and name in cells
    }
    entries, undecided = passed_views(judged, plants)
    print(f"views whose plant is READ in every unit under both searches: {len(entries)}; undecided: {len(undecided)}")
    for label, pages, units, axis in view_axes():
        words = []
        for name in units:
            for search in SEARCHES:
                key = Cell(name, pages, axis, axis, search=search).name
                if key not in judged:
                    continue
                text = plants[key]["text"]
                words.append(
                    f"{name} s{search}: back {text.get('back', float('nan')):.2f} skipped {text.get('skipped', 0):.2f} "
                    f"C {text['c']:.2f} E {text['e']:.2f} probe {judged[key].get('probe', '?')} read {judged[key].get('read', '?')}"
                )
        if words:
            print(f"{label} | {axis} | " + " | ".join(words))


def register(note: str) -> None:
    """
    The registration before the manuscript: the rule, what the probe and the gate said, the cells to run and the
    prints of the files and of the reading layer.

    Raises:
        ValueError: A registration is already there (a new one is a new file by hand, the old kept as void).
    """
    if REGISTRATION.exists():
        raise ValueError(f"{REGISTRATION.name} exists: move it aside as void with its reason, then register again")

    plants = stored(OUT / "plant.jsonl")
    cells = every_cell(OUT / "plant.jsonl")
    judged = {
        name: verdict_of(parts, cells[name]) for name, parts in plants.items() if "text" in parts and name in cells
    }
    entries, undecided = passed_views(judged, plants)
    body = {
        "name": "units_per_word_and_step",
        "origin": "hypothesis of an outside reader (two older probes of hers, not measured with today's tools) and the task as it was added to; not a thesis of RemoteFox. His own words on how many signs a word carries, verbatim (remotefox/remotefox_loupani_obalky_skrtani.md, 10 Nov 2026, ~19:45): 'me se zda jeden znak hrozne malo, to by byl cely voynich realne par stranek textu. cekal bych spis 2-4'",
        "question": "Does a stretch of one hand read as a language when (U) every unit of a word carries one letter of an alphabet of seventeen and the plain text is the stream of units across the words, or (K) the letter is the step of the anchor of the word on the row of ring 2 of f57v from the word before (or the word before that)?",
        "family U": "splits canon / slots / fewest / greedy / pairs; maps one / position; keys text (box.battery.many_to_one_groups.staged_search), page (a key per page, odd lines learned, even lines read), shift per page or paragraph (box.battery.additive_key annealed from a hot start, box.battery.section_key.settled for the held-out sections), modes 2 or 3 per page or paragraph (unit_common)",
        "family K": "L_i = alphabet[(pos(w_i) - pos(w_(i-lag))) mod 17 (+ shift of the edit of w_i)], pos the place on the row of ring 2 of the anchor of the stem N4 (box.battery.stem_runs: tall / first / last), a bare stem a searched place per first sign or a break; lag 1 or 2; over the line end or not (unit_common)",
        "note": note,
        "split": "pages alternately (1st, 3rd, ... learning) on the hands; f57r+f88v>f66r and f66r>f57r+f88v as named; key page: lines of a page alternately; a reader with no key (K, bare break, no edit) reads every page",
        "search": {
            "budget": dataclasses.asdict(unit.BUDGET),
            "staged": dataclasses.asdict(unit.STAGED),
            "direct": dataclasses.asdict(unit.DIRECT),
            "direct_edit": dataclasses.asdict(unit.DIRECT_EDIT),
            "rounds": unit.ROUNDS,
            "fits": unit.FITS,
            "draws": unit.DRAWS,
            "seed": unit.SEED,
            "searches": list(SEARCHES),
        },
        "nulls": {
            "line": "inner words of every line in a new order, first and last word in place",
            "adjust": "words dealt among the places of the words with the same stem N4 within the page",
            "slots": "U: the units of position p moved on by p words within the page",
            "sections": "U shift / modes: box.control.section_nulls.turned over the sections",
            "items": "U fewest / greedy: the signs of the items of rings 1, 3, 4 dealt among the items, lengths kept",
            "r2_order": "K: the seventeen places of the row in a random order",
            "same path": "every draw of every null: key searched anew on its learning part, held-out part read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out part (a section per page, a letter one place, an unread letter a slip), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": READ_RULE + "; z (decrypt.z_against) is shown beside and decides nothing",
        "verdict": {
            "reads": "a view (axis x length) READ in every unit of its length (both hands; a stretch with f66r alone) under both searches",
            "no": "a registered view whose units are not all READ under both searches",
            "undecided": "a view whose plant the probe or the gate did not read in every unit of its length under both searches: not run on the manuscript",
            "views": f"{len(entries)} views; a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "prediction": "no registered view reads",
        "scope": "family K but for the step with a shift per edit (not run: the cap of core-hours), the step over two words on the cleaned stretch the main axis; family U only the views whose plant keeps the shape and is READ, with a key per section under any split or one key for the stretch under fewest / greedy / pairs (in_scope)",
        "plant shape": {
            "rule": SHAPE_RULE,
            "shape_fits": f"family U: units per word of the plant within {unit.PROFILE_REACH} of the manuscript's, at most {unit.MOST_SKIPPED} of the letters skipped and {unit.MOST_BROKEN} of the words broken; a view whose plant does not keep it is undecided because of the plant",
            "profile_fits": f"the stricter rule, written beside and deciding nothing: {', '.join(unit.PROFILE_KEYS)} all within {unit.PROFILE_REACH}; no split meets it (word_stock_run.txt)",
            "family K": "written with the words of the stretch; no rule of shape, the profile is reported",
        },
        "gate_passed": sorted(name for name, found in judged.items() if found.get("read")),
        "gate_failed": sorted(name for name, found in judged.items() if found.get("read") is False),
        "undecided": undecided,
        "manuscript": entries,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(f"registered {rule.registration_sha(body)}: {len(entries)} views, {len(undecided)} undecided")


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


def verdict() -> None:
    """The verdict by the registration, view by view."""
    registration = registered()
    rows = stored(OUT / "manuscript.jsonl")
    print(
        f"registration {rule.registration_sha(registration)}; {len(registration['manuscript'])} views; rule: {registration['read']}"
    )
    reads = 0
    for entry in registration["manuscript"]:
        axis = unit.Axis(**entry["axis"])
        words = []
        every = True
        for name in entry["units"]:
            for search in SEARCHES:
                cell = Cell(name, entry["pages"], axis, search=search)
                parts = rows.get(cell.name, {})
                found = verdict_of(parts, cell)
                if "read" not in found:
                    words.append(f"{name} search {search}: not run")
                    every = False
                    continue

                every &= found["read"]
                shown = " ".join(
                    f"{key} over {found['above'][key]} z {found['z'][key]:+.1f}"
                    for key in found["above"]
                    if not key.startswith("order")
                )
                text = parts["text"]
                words.append(
                    f"{name} search {search}: READ {found['read']} C {text['c']:.3f} E {text['e']:.3f} unread {text['unread']:.3f} [{shown}]"
                )
        reads += every
        print(f"{entry['length']:<15} | {axis!s:<44} {'reads' if every else 'no'} | " + " | ".join(words))
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print(f"undecided (plant not read, not run): {len(registration['undecided'])}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
