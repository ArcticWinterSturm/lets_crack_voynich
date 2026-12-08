"""
The readers of state_common.py (a word read in the state the word before left behind) on planted texts and on the
manuscript, cell by cell.

Question  does a stretch of one hand read as a language when the word is read in a state set by the end of the
          word before (the state shifts the key, picks the table, the letter is the passage itself, or a hidden
          place on the row that every word moves on)? And does a text written that way have the seam of the book?
Measure   the battery's C (Latin bits per letter after its solver) and E (share of letters inside Latin forms) of
          the held-out pages read with the key searched on the learning pages; beside, the reader's own `order`, the
          share of held-out letters left unread, and for a plant the letters read back, the score of the found key
          against the planted one and its profile against the manuscript (seam in bits, bench after an ending).
Null      state_common.NULLS of the family: line, seam, adjust, halves, r2_order. DRAWS draws each, every draw
          searched anew and put through the same battery. z = decrypt.z_against, beside only.
Control   plant: Latin written by the same rule on the shape of the stretch with its own words, no filler, no slips
          (state_common, Plant). First the probe of power (the text and the null `line`): a cell whose plant does
          not stand above every draw of `line` in C and in E is UNDECIDED and goes no further. Then the gate (every
          null of the family) and the same once more from a second seed of the search (`search 2`). A text is READ
          when C and E both stand above every one of the DRAWS draws of every null of its family (READ_RULE); a
          view passes when every unit of its length is READ under both searches. The manuscript is run only after
          `register`, once, on the views that passed, under both searches.
          Cross check of a new blind spot: a plant written with a state read by the readers without one (K0:
          anchor and shift; A0: two letters per word), and a plant written without a state read by the readers with
          one, each against `line`.
Merged    what state_common says.

Rows are appended to the .jsonl, one per text and one per null of a cell; what is there is skipped; --minutes stops.
Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice:$W/2026-12-08_hledani:$W/2026-12-08_stav"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_run.py profiles
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_run.py plant --only 'f57r'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_run.py summary --file plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_run.py register --note '...'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_run.py manuscript --only 'f57r'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_run.py verdict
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
from collections.abc import Callable

import numpy as np

import pair_common as pair
import spoj_common as spoj
import state_common as st
from box import sources
from box.battery import decrypt
from box.control import rule
from box.control import streams

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-08_state_across_seam"
HANDS = ("hand 2", "hand 3")
SEAMS_LISTED = 24
LEAST = 8
SPECIAL = "f57r+f88v>f66r"
GROUPS = (("12 pages", 12, HANDS), (SPECIAL, 3, (SPECIAL,)))
MEASURES = ("c", "e")
SEARCHES = (1, 2)
READ_RULE = f"C and E above all {st.DRAWS} draws of each of the nulls of the family"
LATIN_SHOWN = 700
V = st.View
SEAM_SHOWN = (V("S2A", "last"), V("S1A", "last"), V("S1A", "end7"))
VIEWS = (
    V("S1A", "end7"),
    V("S1A", "last"),
    V("S1A", "mask"),
    V("S1A", "anchor"),
    V("S1A", "end7", reset="paragraph"),
    V("S1A", "end7", opening="setting"),
    V("S2A", "end7"),
    V("S2A", "last"),
    V("S2A", "end3"),
    V("S1", "end7", edit="parts"),
    V("S1", "end7"),
    V("S2K", "end2", edit="parts"),
    V("S2K", "end3", edit="parts"),
    V("S2K", "end6", edit="parts"),
    V("S2K", "end3"),
    V("S2P", "end2"),
    V("S2P", "end3"),
    V("S2M", "end2"),
    V("S2E", "end3"),
    V("S2E", "end6"),
    V("S3", "end7", "start3", reset="paragraph"),
    V("S3", "last", "fine", reset="paragraph"),
    V("S3", "mask", "fine", reset="paragraph"),
    V("S3", "last", "fine", opening="setting"),
    V("S3W", "end7", "start3", reset="paragraph"),
    V("S3W", "last", "fine", reset="paragraph"),
    V("S4W"),
    V("S4E", edit="parts"),
    V("S4WE", edit="parts"),
    V("S4WE", edit="parts", reset="paragraph"),
)
PASSED_PROBE = (
    V("S1A", "end7"),
    V("S1A", "last"),
    V("S1A", "mask"),
    V("S1A", "end7", reset="paragraph"),
    V("S1A", "end7", opening="setting"),
    V("S2A", "end7"),
    V("S2A", "last"),
    V("S2A", "end3"),
    V("S2K", "end3", edit="parts"),
    V("S2E", "end3"),
    V("S2E", "end6"),
)
BENCH_STATE = (
    V("S1A", "end7", bench="zero"),
    V("S1A", "end7", bench="step"),
    V("S2A", "end7", bench="zero"),
    V("S1A", "end7", bench="held"),
    V("S2A", "end7", bench="held"),
)
PLANS = (
    ("raw", VIEWS),
    ("clean", (*PASSED_PROBE, *BENCH_STATE)),
    ("clean+bench", (V("S1A", "end7"), V("S2A", "end7"))),
)
NOT_REGISTERED = ("S3", "S3W", "S4W", "S4E", "S4WE")
STATELESS = (V("K0"), V("A0"))
CROSS = (
    V("S1A", "end7"),
    V("S2A", "end7"),
    V("S2K", "end3", edit="parts"),
    V("S3", "last", "fine", reset="paragraph"),
)
FILES = (
    "workbench/b0/2026-12-08_stav/state_common.py",
    "workbench/b0/2026-12-08_stav/state_run.py",
    "workbench/b0/2026-12-08_hledani/staged_common.py",
    "workbench/b0/2026-12-08_dvojice/pair_common.py",
    "workbench/b0/2026-12-07_spoj/spoj_text.py",
    "workbench/b0/2026-12-07_spoj/spoj_common.py",
    "workbench/b0/2026-12-07_kotva/anchor_common.py",
    "workbench/b0/2026-12-05_homofon/homofon_common.py",
    "workbench/b0/2026-12-04_kmen/stem_common.py",
    "scripts/box/battery/many_to_one_groups.py",
    "scripts/box/battery/many_to_one_groups_native.c",
    "scripts/box/battery/many_to_one_groups_native_lib.py",
    "scripts/box/battery/many_to_one.py",
    "scripts/box/battery/many_to_one_native.c",
    "scripts/box/battery/additive_key.py",
    "scripts/box/battery/additive_key_native.c",
    "scripts/box/battery/stem_runs.py",
    "scripts/box/battery/edit_digits.py",
    "scripts/box/battery/decrypt.py",
    "scripts/box/control/line_nulls.py",
    "scripts/box/control/dealt_values.py",
    "scripts/box/plaintext/folded17.py",
)


@dataclasses.dataclass(frozen=True)
class Cell:
    """A text read by a view: the manuscript (no writer) or a plant written by the rule of `writer`."""

    unit: str
    pages: int
    view: st.View
    writer: st.View | None = None
    seed: int = 1
    search: int = 1
    language: str = "latin"
    clean: str = "raw"

    @property
    def name(self) -> str:
        what = "manuscript" if self.writer is None else f"plant by {self.writer} seed {self.seed}"
        text = f"{self.unit} {self.pages} pages" + ("" if self.clean == "raw" else f" {self.clean}")
        return f"{text} | {self.view} | {self.language} | {what} | search {self.search}"

    @property
    def crossed(self) -> bool:
        return self.writer is not None and self.writer != self.view


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "what", choices=("plant", "cross", "manuscript", "summary", "profiles", "seams", "register", "verdict")
    )
    parser.add_argument("--addition", action="store_true", help="the registration of the cleaned texts")
    parser.add_argument("--file", choices=("plant", "manuscript", "cross"), default="plant")
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    if args.what == "plant":
        run([cell for cell in plant_cells() if args.only in cell.name], OUT / "plant.jsonl", args.minutes)
    elif args.what == "cross":
        run([cell for cell in cross_cells() if args.only in cell.name], OUT / "cross.jsonl", args.minutes)
    elif args.what == "manuscript":
        cells = [cell for cell in manuscript_cells(registered(args.addition)) if args.only in cell.name]
        run(cells, OUT / "manuscript.jsonl", args.minutes)
    elif args.what == "summary":
        summary(OUT / f"{args.file}.jsonl")
    elif args.what == "profiles":
        profiles()
    elif args.what == "seams":
        seams()
    elif args.what == "register":
        register(args.note, args.addition)
    else:
        verdict(args.addition)


def plant_cells() -> list[Cell]:
    return [
        Cell(unit, pages, view, view, search=search, clean=clean)
        for search in SEARCHES
        for clean, views in PLANS
        for _, pages, units in GROUPS
        for unit in units
        for view in views
        if clean == "raw" or unit != SPECIAL
    ]


def cross_cells() -> list[Cell]:
    """A plant with a state under the readers without one, and a plant without a state under the readers with one."""
    cells = []
    for unit in HANDS:
        cells += [Cell(unit, 12, reader, writer) for writer in CROSS for reader in STATELESS]
        cells += [Cell(unit, 12, reader, writer) for writer in STATELESS for reader in CROSS]
        cells += [Cell(unit, 12, view, view) for view in STATELESS]
    return cells


def manuscript_cells(registration: dict) -> list[Cell]:
    return [
        Cell(unit, entry["pages"], st.View(**entry["view"]), search=search, clean=entry.get("clean", "raw"))
        for entry in registration["manuscript"]
        for unit in entry["units"]
        for search in SEARCHES
    ]


def cell_of(fields: dict) -> Cell:
    """A cell from its fields as dataclasses.asdict gives them (the views as dictionaries)."""
    views = {key: st.View(**fields[key]) for key in ("view", "writer") if fields[key] is not None}
    return Cell(**(fields | views))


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
        if part in have or not worth_running(cell, part, stored(path)):
            continue

        row = part_row(cell, part)
        with path.open("a") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        have = stored(path)[cell.name]
        if "text" in have:
            print(line_of(cell.name, have), flush=True)
    print("all parts done", flush=True)


def parts_of(cell: Cell) -> tuple[str, ...]:
    return "text", *(("line",) if cell.crossed else st.NULLS[cell.view.family])


def probed(parts: dict[str, dict]) -> bool | None:
    """The probe of power of a cell: C and E above every draw of `line`; None while it is not in."""
    if parts.get("text", {}).get("unwritable"):
        return False
    if "text" not in parts or "line" not in parts:
        return None
    return all(above(parts["text"][key], parts["line"][key]) == st.DRAWS for key in MEASURES)


def worth_running(cell: Cell, part: str, rows: dict[str, dict[str, dict]]) -> bool:
    """
    The probe of power: a null of a plant after `line` is run only when its C and E stand above every draw of
    `line`, and nothing of the second search is run unless the first search passed the probe.
    """
    if cell.writer is None:
        return True
    if rows.get(cell.name, {}).get("text", {}).get("unwritable"):
        return False

    first = rows.get(dataclasses.replace(cell, search=1).name, {})
    if cell.search != 1:
        return probed(first) is True and (part in ("text", "line") or probed(rows.get(cell.name, {})) is True)
    return part in ("text", "line") or probed(first) is True


def part_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """
    One row of the file: the text of a cell or one of its nulls, with its name and the time it took; `unwritable`
    alone for a plant the rule cannot write.
    """
    began = time.monotonic()
    try:
        row = text_row(cell) if part == "text" else null_row(cell, part, tick)
    except st.Unwritable:
        row = {"unwritable": True}
    return {"cell": cell.name, "part": part} | row | {"seconds": round(time.monotonic() - began, 1)}


def text_row(cell: Cell) -> dict:
    """The text of a cell read and put through the battery."""
    text, plant = text_of(cell)
    model = st.model_of(cell.language)
    record: list = []
    found = st.text_read(text, cell.view, model, streams.np_rng(st.SEED, cell.name, "text"), record)
    judged = spoj.judged(found)
    row: dict = {
        "words": len(text),
        "held_letters": judged.letters,
        "learned_letters": found.learned_letters,
        "unread": round(found.unread, 4),
        "idle": round(found.undecomposed, 4),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
        "c": round(judged.c, 4),
        "e": round(judged.e, 4),
        "latin": judged.latin[:LATIN_SHOWN],
    }
    if plant is None:
        return row

    row["back"] = round(pair.letters_back(found, plant.truth), 3)
    row["plant"] = {
        "balance": round(plant.balance, 4),
        "skipped": round(plant.skipped, 4),
        "depends": round(plant.depends, 4),
    }
    if record and not cell.crossed:
        scored = st.planted_gap(record[0], st.columns_of(text, cell.view), cell.view, plant.truth, model)
        row["found_score"], row["planted_score"] = round(scored[0], 4), round(scored[1], 4)
    return row


def null_row(cell: Cell, kind: str, tick: Callable[[], None] | None = None) -> dict:
    """DRAWS draws of one null of a cell, each searched anew and put through the battery; `tick` after every draw."""
    text, _ = text_of(cell)
    model = st.model_of(cell.language)
    values: dict[str, list[float]] = {"order": [], "c": [], "e": [], "unread": []}
    for draw in range(st.DRAWS):
        drawn = streams.np_rng(st.SEED, cell.name, kind, draw)
        search = streams.np_rng(st.SEED, cell.name, kind, draw, "search")
        found = st.null_read(text, cell.view, kind, model, drawn, search)
        judged = spoj.judged(found)
        values["order"].append(round(found.order, 4))
        values["c"].append(round(judged.c, 4))
        values["e"].append(round(judged.e, 4))
        values["unread"].append(round(found.unread, 4))
        if tick is not None:
            tick()
    return values


def text_of(cell: Cell) -> tuple[pair.Text, st.Plant | None]:
    shape = st.manuscript(cell.unit, cell.pages, cell.clean)
    if cell.writer is None:
        return shape, None

    plant = planted(cell.unit, cell.pages, cell.writer, cell.language, cell.seed, cell.clean)
    return plant.text, plant


@functools.cache
def planted(unit: str, pages: int, writer: st.View, language: str, seed: int, clean: str = "raw") -> st.Plant:
    return st.planted(st.manuscript(unit, pages, clean), writer, language, seed)


def stored(path: Path) -> dict[str, dict[str, dict]]:
    """Per cell its rows by part (`text` or the name of a null)."""
    out: dict[str, dict[str, dict]] = {}
    if path.exists():
        for row in map(json.loads, path.read_text().splitlines()):
            out.setdefault(row["cell"], {})[row["part"]] = row
    return out


def above(value: float, nulls: list[float]) -> int:
    return int(sum(value > null for null in nulls))


def nulls_of(name: str) -> tuple[str, ...]:
    """The nulls a cell is judged by, from its name: those of its family, `line` alone for a cross check."""
    fields = name.split(" | ")
    family = fields[1].split()[0]
    crossed = fields[3].startswith("plant by ") and not fields[3].startswith(f"plant by {fields[1]} seed")
    return ("line",) if crossed else st.NULLS[family]


def verdict_of(parts: dict[str, dict], name: str) -> dict:
    """
    Per value and null the number of draws under the text and z; `probe` (C and E above every draw of `line`) and,
    once every null of the cell is in or the probe failed, `read` by READ_RULE.
    """
    if "text" not in parts:
        return {}
    if parts["text"].get("unwritable"):
        return {"unwritable": True, "probe": False, "read": False}

    text = parts["text"]
    out: dict = {"above": {}, "z": {}}
    parts = {kind: found for kind, found in parts.items() if not found.get("unwritable")}
    for kind, nulls in parts.items():
        if kind == "text":
            continue
        for key in ("order", *MEASURES):
            out["above"][f"{key} {kind}"] = above(text[key], nulls[key])
            out["z"][f"{key} {kind}"] = round(decrypt.z_against(text[key], np.array(nulls[key])), 2)
    if "c line" in out["above"]:
        out["probe"] = all(out["above"][f"{key} line"] == st.DRAWS for key in MEASURES)
    names = [f"{key} {kind}" for key in MEASURES for kind in nulls_of(name)]
    if all(found in out["above"] for found in names):
        out["read"] = all(out["above"][found] == st.DRAWS for found in names)
    elif out.get("probe") is False:
        out["read"] = False
    return out


def line_of(name: str, parts: dict[str, dict]) -> str:
    text = parts["text"]
    if text.get("unwritable"):
        return f"{name} | UNWRITABLE: the rule cannot write the language with the words of the stretch"

    parts = {kind: found for kind, found in parts.items() if not found.get("unwritable")}
    found = verdict_of(parts, name)
    words = [name, f"held letters {text['held_letters']} unread {text['unread']:.3f}"]
    if "back" in text:
        words.append(f"back {text['back']:.2f}")
    if "found_score" in text:
        words.append(f"found {text['found_score']:.3f} planted {text['planted_score']:.3f}")
    for key in ("order", *MEASURES):
        nulls = " ".join(
            f"{kind} {np.median(parts[kind][key]):.3f} over {found['above'][f'{key} {kind}']} z {found['z'][f'{key} {kind}']:+.1f}"
            for kind in parts
            if kind != "text"
        )
        words.append(f"{key} {text[key]:.3f} [{nulls}]")
    for key in ("probe", "read"):
        if key in found:
            words.append(f"{key} {found[key]}")
    return " | ".join(words)


def summary(path: Path) -> None:
    """Every cell of a file as a line, then how many passed the probe and the gate and why the others did not."""
    rows = stored(path)
    judged = {name: verdict_of(parts, name) for name, parts in rows.items() if "text" in parts}
    for name, parts in rows.items():
        if "text" in parts:
            print(line_of(name, parts))
    probe = [name for name, found in judged.items() if found.get("probe")]
    read = [name for name, found in judged.items() if found.get("read")]
    print(f"\ncells {len(judged)}; probe passed {len(probe)}; READ {len(read)}; rule: {READ_RULE}")
    for name, found in judged.items():
        text = rows[name]["text"]
        if found.get("probe") is not False or "found_score" not in text:
            continue
        gap = text["found_score"] - text["planted_score"]
        why = (
            "search (the found key scores under the planted one)"
            if gap < 0
            else "limit (the found key scores above the planted one)"
        )
        print(f"probe failed: {name} | back {text['back']:.2f} | found - planted {gap:+.3f} | {why}")
    if path.name == "plant.jsonl":
        for addition in (False, True):
            entries, undecided = passed_views(judged, addition)
            what = "cleaned texts" if addition else "raw text"
            print(f"{what}: views READ in every unit under both searches: {len(entries)}; others run: {len(undecided)}")
            for entry in entries:
                print(f"  passes: {entry['length']} | {st.View(**entry['view'])}")


def profiles() -> None:
    """
    The plants of every view against the manuscript (state_common.profile), the manuscript first, appended to
    profiles_run.txt; a line that is there is not made again.
    """
    path = OUT / "profiles_run.txt"
    OUT.mkdir(parents=True, exist_ok=True)
    have = {line.rsplit(" | ", 1)[0] for line in path.read_text().splitlines()} if path.exists() else set()

    def put(head: str, made: dict | str) -> None:
        with path.open("a") as out:
            out.write(f"{head} | {made if isinstance(made, str) else json.dumps(made)}\n")

    for clean, pages, unit, views in profiled():
        shape = st.manuscript(unit, pages, clean)
        if f"{shape.name} | manuscript" not in have:
            put(f"{shape.name} | manuscript", st.profile(shape))
        for view in views:
            head = f"{shape.name} | plant by {view}"
            if head in have:
                continue
            try:
                plant = planted(unit, pages, view, "latin", 1, clean)
            except st.Unwritable:
                put(head, "UNWRITABLE")
                continue

            made = {key: round(getattr(plant, key), 4) for key in ("balance", "skipped", "depends")}
            put(head, made | st.profile(plant.text, shape))


def profiled() -> list[tuple[str, int, str, tuple[st.View, ...]]]:
    """The texts of profiles(): every stretch raw with every view and the readers without a state, then the plans."""
    out = [("raw", pages, unit, (*VIEWS, *STATELESS)) for _, pages, units in GROUPS for unit in units]
    return out + [(clean, 12, unit, views) for clean, views in PLANS[1:] for unit in HANDS]


def seams() -> None:
    """
    Which seams the book has and a plant has not: per stretch the pairs (last unit of the word before, first unit of
    the word) inside lines that stand most above chance in the manuscript (count at least LEAST, by their bits:
    share x log2 of the lift), with the lift of the same pair in the plants of SEAM_SHOWN.
    """
    for unit in HANDS:
        shape = st.manuscript(unit, 12)
        texts = {"manuscript": shape} | {str(view): planted(unit, 12, view, "latin", 1).text for view in SEAM_SHOWN}
        tables = {name: seam_table(text) for name, text in texts.items()}
        own = tables["manuscript"]
        top = sorted((pair for pair, found in own.items() if found[0] >= LEAST), key=lambda pair: -own[pair][2])
        print(
            f"{unit} 12 pages: pair | manuscript count, lift, bits | "
            + " | ".join(f"{name} count, lift" for name in SEAM_SHOWN)
        )
        for found in top[:SEAMS_LISTED]:
            count, lift, bits = own[found]
            others = " | ".join(
                f"{tables[str(view)].get(found, (0, 0.0, 0.0))[0]}, {tables[str(view)].get(found, (0, 0.0, 0.0))[1]:.2f}"
                for view in SEAM_SHOWN
            )
            print(f"  -{found[0]} > {found[1]}- | {count}, {lift:.2f}, {bits:+.4f} | {others}")


def seam_table(text: pair.Text) -> dict[tuple[str, str], tuple[int, float, float]]:
    """Per pair (last unit, first unit) of neighbours inside lines: its count, its lift over chance and its bits."""
    inside = np.flatnonzero(text.line[1:] == text.line[:-1])
    pairs = [(text.units[at][-1], text.units[at + 1][0]) for at in inside]
    last, first, both = (collections.Counter(found) for found in (*zip(*pairs), pairs))
    out = {}
    for found, count in both.items():
        lift = count * len(pairs) / (last[found[0]] * first[found[1]])
        out[found] = (count, lift, count / len(pairs) * float(np.log2(lift)))
    return out


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def passed_views(judged: dict[str, dict], addition: bool) -> tuple[list[dict], list[str]]:
    """
    The views whose plant is READ in every unit under both searches, and the others that were run; of the raw text,
    or (the addition) of the cleaned texts. A family of NOT_REGISTERED is never run on the manuscript.
    """
    entries, undecided = [], []
    for clean, views in PLANS[1:] if addition else PLANS[:1]:
        for label, pages, units in GROUPS:
            for view in views:
                names = [
                    Cell(unit, pages, view, view, search=search, clean=clean).name
                    for unit in units
                    for search in SEARCHES
                ]
                if not any(name in judged for name in names):
                    continue

                title = label if clean == "raw" else f"{label} {clean}"
                if view.family not in NOT_REGISTERED and all(judged.get(name, {}).get("read") for name in names):
                    entries.append(
                        {
                            "view": dataclasses.asdict(view),
                            "pages": pages,
                            "units": list(units),
                            "length": title,
                            "clean": clean,
                        }
                    )
                else:
                    undecided.append(f"{title} | {view}")
    return entries, undecided


def registration_path(addition: bool) -> Path:
    return OUT / ("registration_addition.json" if addition else "registration.json")


def register(note: str, addition: bool = False) -> None:
    """
    The registration before the manuscript: the rule, what the probe and the gate said, the cells to run and the
    prints of the files and of the reading layer.

    Raises:
        ValueError: A registration is already there (a new one is a new file by hand, the old kept as void).
    """
    path = registration_path(addition)
    if path.exists():
        raise ValueError(f"{path.name} exists: move it aside as void with its reason, then register again")

    plants = stored(OUT / "plant.jsonl")
    judged = {name: verdict_of(parts, name) for name, parts in plants.items() if "text" in parts}
    entries, undecided = passed_views(judged, addition)
    body = {
        "name": "state_across_seam" + (" addition: cleaned texts" if addition else ""),
        "text": (
            "clean = every word cut after a unit ending in l unless the next begins with k, s, y (fact I374), and the first line of every paragraph left out (I396); clean+bench = the same with a bench read as e + tall sign + e (I385); state_common.py, Clean"
            if addition
            else "raw: the first reading of every word of box.sources"
        ),
        "not registered": "families S3, S3W (the seam as a symbol was measured with a plant, fact I368; a stricter null cannot make its `no` a reading) and S4W, S4E, S4WE (a walk on the row: facts I338, I358, I366; no plant of theirs passed the probe in both hands) are not run on the manuscript whatever their gate says",
        "origin": "hypothesis from the break of I430 and of an outside reader; not a thesis of RemoteFox",
        "question": "Does a stretch of one hand read as a language when every word is read in a state the word before left behind (the end of word i - 1 sets the wheel for word i)?",
        "families": {
            "S1": "L = alphabet[(pos(stem) + delta(edit) + s(state)) mod 17]; edit whole = one value per edit, parts = a value per prefix + per number of e + per ending",
            "S1A": "L = alphabet[(pos(stem) + s(state)) mod 17], the edit carries no letter and hands the state on",
            "S2A": "L = g(anchor of the stem, state), a free table",
            "S2K": "L = alphabet[(pos(stem) + delta(edit, state)) mod 17]",
            "S2P": "two letters per word: L1 = f(stem), L2 = g(edit, state)",
            "S2M": "two letters per word: L1 = f(stem, state), L2 = g(edit)",
            "S2E": "L = g(edit, state)",
            "S3": "one letter per seam: L = g(state, start of the word)",
            "S3W": "g(state, start of the word), then f(stem), interleaved",
            "S4W": "pos_i = (pos_(i-1) + place of the anchor of the stem) mod 17, L_i = alphabet[pos_i]",
            "S4E": "pos_i = (pos_(i-1) + delta(edit)) mod 17",
            "S4WE": "pos_i = (pos_(i-1) + place of the anchor + delta(edit)) mod 17",
            "state": "a feature of the word before (last unit, ending in 7 / 6 / 3 / 2 classes, the end the mask writes, the anchor of its stem), set anew at every line or paragraph; state_common.py, State",
        },
        "note": note,
        "prediction": "no registered view reads the manuscript; the null a reading of the hypothesis has to clear is `seam`",
        "split": "pages of the text alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out (of f57r, f66r, f88v: f66r held out); a held-out word with a parameter or class the learning pages did not have is unread (a slip for the battery; in a walk the rest of its stretch too)",
        "search": {
            "budget": dataclasses.asdict(st.BUDGET),
            "staged": dataclasses.asdict(st.STAGED),
            "additive": dataclasses.asdict(st.STAGES),
            "walk": dataclasses.asdict(st.WALK),
            "draws": st.DRAWS,
            "seed": st.SEED,
            "searches": list(SEARCHES),
        },
        "nulls": {
            "line": "inner words of every line in a new order, the states derived anew",
            "seam": "the words of a page dealt among the places of the words with the same first unit, last unit and state handed on; for S3, S3W, S1A, S2A segments of one to four words inside a line exchanged within the page when their first words have the same start (anchor) and their last words hand on the same state",
            "adjust": "the edits dealt among the words of a page with the same stem and the same state, the states as they were",
            "halves": "the states moved on by one word within the page",
            "r2_order": "S4W: the seventeen places of the row in a random order",
            "same path": "every draw of every null: key searched anew on its learning pages, held-out pages read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out pages (a section per page, a letter one place, an unread letter a slip), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": READ_RULE + "; z (decrypt.z_against, in units of the nulls' sigma) is shown beside and decides nothing",
        "verdict": {
            "reads": "a view (family x axes x length) READ in every unit of its length (both hands; the stretch with f66r alone) under both searches",
            "no": "a registered view whose units are not all READ under both searches",
            "undecided": "a view whose plant the probe or the gate did not read in every unit of its length under both searches: not run on the manuscript",
            "views": f"{len(entries)} views; a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "gate_passed": sorted(name for name, found in judged.items() if found.get("read")),
        "gate_failed": sorted(name for name, found in judged.items() if found.get("read") is False),
        "undecided": undecided,
        "manuscript": entries,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    path.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(f"registered {rule.registration_sha(body)}: {len(entries)} views, {len(undecided)} undecided")


def registered(addition: bool = False) -> dict:
    """
    The registration, checked against the files as they are now.

    Raises:
        ValueError: No registration, an edited one, or a file or the reading layer changed since.
    """
    path = registration_path(addition)
    if not path.exists():
        raise ValueError(f"no {path.name}: run `register` after the gate")

    kept = json.loads(path.read_text())
    if rule.registration_sha(kept["registration"]) != kept["sha256"]:
        raise ValueError("the registration was edited after it was written")

    changed = [name for name, sha in file_shas().items() if kept["registration"]["files"].get(name) != sha]
    if changed:
        raise ValueError(f"changed since the registration: {', '.join(changed)}")
    if kept["registration"]["sources"] != sources.fingerprint():
        raise ValueError("the reading layer changed since the registration")
    return kept["registration"]


def verdict(addition: bool = False) -> None:
    """The verdict by the registration, view by view."""
    registration = registered(addition)
    rows = stored(OUT / "manuscript.jsonl")
    print(
        f"registration {rule.registration_sha(registration)}; {len(registration['manuscript'])} views; rule: {registration['read']}"
    )
    reads = 0
    for entry in registration["manuscript"]:
        view = st.View(**entry["view"])
        words = []
        every = True
        for unit in entry["units"]:
            for search in SEARCHES:
                cell = Cell(unit, entry["pages"], view, search=search, clean=entry.get("clean", "raw"))
                parts = rows.get(cell.name, {})
                found = verdict_of(parts, cell.name)
                if "read" not in found:
                    words.append(f"{unit} search {search}: not run")
                    every = False
                    continue

                every &= found["read"]
                cells = " ".join(
                    f"{name} over {found['above'][name]} z {found['z'][name]:+.1f}"
                    for name in found["above"]
                    if not name.startswith("order")
                )
                text = parts["text"]
                words.append(
                    f"{unit} search {search}: READ {found['read']} C {text['c']:.3f} E {text['e']:.3f} unread {text['unread']:.3f} [{cells}]"
                )
        reads += every
        print(f"{entry['length']:<20} | {view!s:<44} {'reads' if every else 'no'} | " + " | ".join(words))
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print(f"undecided (plant not read, not run): {len(registration['undecided'])}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
