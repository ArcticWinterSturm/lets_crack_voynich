"""
The gate of the undecided views of the readers of 7 Dec 2026 with the search exchanged (fact I431), a registration
of its own before the manuscript, the manuscript once, and the verdict. The readers, the plants (the same seeds),
the nulls and the battery are the finished modules (staged_readers.py); only the search differs (staged_common.py).

Question  which views that were undecided (the plant not read in every unit) become decidable when the key is
          searched from a hot start, and do the hands read under them?
View      a stretch length and an axis of one reader: its cells are the units of that length (hand 2 and hand 3;
          f57r + f66r; in I423 the unit `special`, f66r + f57r + f88v). The undecided views are taken from the
          files of the finished results (inventory.py): a view with a clean Latin plant that was not read in some
          unit.
Search    SEARCH of staged_common: a many-to-one key by the staged search with a hot start, an additive key
          annealed directly from a hot start; SEEDS seeds of the search (the text and the draws of a null are the
          same under both).
Measure   C (Latin bits per letter after the battery's solver) and E (the share of letters inside dictionary forms
          of three letters and more) on the held-out part, as in the finished results.
Null      those of the axis in the finished reader (`line`, `adjust`, `r2_order`, `matched`, `sections`, `signs`),
          DRAWS draws each, every draw searched anew with the same search.
Control   the plant of the view in every unit, under both seeds: READ = C and E above all 20 draws of every null of
          the axis. Rounds: the text; `line` when the key came back in every cell of the view under both seeds
          (letters back >= FOUND); the other nulls when every cell stands above every draw of `line`. A view is
          unlocked when every cell is READ under both seeds; only unlocked views are registered and run on the
          manuscript, by the same rule.
Merged    what each reader merges.

Run from data/ (W=../workbench/b0):
    X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_skupiny:$W/2026-12-07_kotva:$W/2026-12-07_usek:$W/2026-12-07_spoj:$W/2026-12-08_hledani"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_gate.py plant --minutes 25
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_gate.py table > results/2026-12-08_undecided_views_staged_search/gate_run.txt
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_gate.py register
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_gate.py manuscript --minutes 25
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_gate.py verdict > results/2026-12-08_undecided_views_staged_search/verdict_run.txt
"""

from __future__ import annotations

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

import inventory
import staged_common as staged
import staged_readers as readers
from box import sources
from box.control import rule

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = Path("results/2026-12-08_undecided_views_staged_search")
REGISTRATION = OUT / "registration.json"
SEARCH = "direct"
SEEDS = (1, 2)
DRAWS = 20
FOUND = 0.9
MEASURES = ("c", "e")
DROPPED = ("profile", "profile_manuscript", "plant", "found", "settings", "together", "nulls", "z", "above", "key")
LATIN_SHOWN = 160
CLEAN = " | latin | plant errors 0.0 seed 1"
SKIPPED_FILES = ("plant_sum_doubled_e.jsonl",)
ADDITION_FILE = "plant_addition.jsonl"
FACTS = ("I422", "I423", "I428", "I428+")
LOCAL_PAGES = (2,)
READ_RULE = f"C and E above all {DRAWS} draws of every null of the axis, in every unit of the view, under both seeds"
FILES = (
    "workbench/b0/2026-12-08_hledani/staged_common.py",
    "workbench/b0/2026-12-08_hledani/staged_readers.py",
    "workbench/b0/2026-12-08_hledani/staged_gate.py",
    "workbench/b0/2026-12-08_hledani/inventory.py",
    "workbench/b0/2026-12-07_spoj/spoj_text.py",
    "workbench/b0/2026-12-07_spoj/spoj_common.py",
    "workbench/b0/2026-12-07_spoj/spoj_run.py",
    "workbench/b0/2026-12-07_spoj/spoj_more.py",
    "workbench/b0/2026-12-07_spoj/spoj_more_run.py",
    "workbench/b0/2026-12-07_usek/section_common.py",
    "workbench/b0/2026-12-07_usek/section_run.py",
    "workbench/b0/2026-12-07_kotva/anchor_common.py",
    "workbench/b0/2026-12-07_kotva/anchor_run.py",
    "workbench/b0/2026-12-07_skupiny/grouped_run.py",
    "workbench/b0/2026-12-05_homofon/homofon_common.py",
    "workbench/b0/2026-12-05_homofon/homofon_run.py",
    "workbench/b0/2026-12-04_kmen/stem_common.py",
    "workbench/b0/2026-11-25_poradi/order_common.py",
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
    "scripts/box/plaintext/folded17.py",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("plant", "table", "register", "manuscript", "verdict"))
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    parser.add_argument("--pages", type=int, nargs="*", help="only the views of these lengths")
    args = parser.parse_args()
    if args.what in ("plant", "manuscript"):
        print(sources.banner(sources.pages(language="B")))
        parts = [part for part in missing(args.what) if args.only in part.name]
        run([part for part in parts if not args.pages or part.pages in args.pages], args.minutes)
    elif args.what == "table":
        table()
    elif args.what == "register":
        register()
    else:
        verdict()


@dataclasses.dataclass(frozen=True)
class Part:
    """One row to compute: the text of a cell or the draws of one of its nulls, under one seed of the search."""

    fact: str
    name: str
    seed: int
    part: str
    manuscript: bool = False

    @property
    def pages(self) -> int:
        return pages_of(self.name)

    @property
    def cell(self) -> object:
        """The reader's cell: the plant of that name, or the manuscript on the same stretch and axis."""
        cell = plant_cells(self.fact)[self.name]
        return dataclasses.replace(cell, plant=False) if self.manuscript else cell

    @property
    def key(self) -> tuple[str, str, int, str]:
        return self.fact, self.cell.name, self.seed, self.part

    def target(self) -> Path:
        return OUT / ("manuscript.jsonl" if self.manuscript else "plant.jsonl")


@dataclasses.dataclass(frozen=True)
class View:
    """An undecided view: its reader, its name (length and axis) and the names of the plants of its units."""

    fact: str
    name: str
    cells: tuple[str, ...]

    @property
    def pages(self) -> int:
        return int(self.name.split(" pages | ")[0])


@functools.cache
def plant_cells(fact: str) -> dict[str, object]:
    return {cell.name: cell for cell in readers.READERS[fact].cells()}


def pages_of(name: str) -> int:
    return int(name.split(" pages | ")[0].rsplit(" ", 1)[1])


@functools.cache
def views() -> tuple[View, ...]:
    """The undecided views of FACTS from the files of the finished results (module, View)."""
    cells = collections.defaultdict(dict)
    for known, folder, files in inventory.SOURCES:
        for file in files:
            fact = known + "+" * (file == ADDITION_FILE)
            if fact not in FACTS or file in SKIPPED_FILES:
                continue
            for plant in inventory.plants_of(known, inventory.RESULTS / folder / file):
                if plant.cell.endswith(CLEAN):
                    unit, rest = plant.cell.split(" pages | ", 1)
                    cells[fact, f"{unit.rsplit(' ', 1)[1]} pages | {rest[: -len(CLEAN)]}"][plant.cell] = plant.read
    return tuple(
        View(fact, name, tuple(sorted(units)))
        for (fact, name), units in sorted(cells.items())
        if not all(units.values())
    )


def stored(path: Path) -> dict[tuple[str, str, int, str], dict]:
    if not path.exists():
        return {}
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    return {(row["fact"], row["cell"], row["seed"], row["part"]): row for row in rows}


def above(value: float, nulls: list[float]) -> int:
    return int(sum(value > null for null in nulls))


def judged(rows: dict, fact: str, cell: object, seed: int) -> dict:
    """
    A cell under a seed by the rows there are: `found` (the key came back, plants only), `probe` (C and E above
    every draw of `line`), `read` (above every draw of every null), each missing while its rows are; `over` per
    null the draws under the text's C and E.
    """
    text = rows.get((fact, cell.name, seed, "text"))
    if text is None:
        return {}

    out: dict = {"over": {}}
    if "back" in text:
        out["found"] = text["back"] >= FOUND
    nulls = readers.READERS[fact].nulls(cell)
    for kind in nulls:
        null = rows.get((fact, cell.name, seed, kind))
        if null is not None:
            out["over"][kind] = tuple(above(text[key], null[key]) for key in MEASURES)
    if "line" in out["over"]:
        out["probe"] = out["over"]["line"] == (DRAWS, DRAWS)
    if len(out["over"]) == len(nulls):
        out["read"] = all(found == (DRAWS, DRAWS) for found in out["over"].values())
    elif out.get("found") is False or out.get("probe") is False:
        out["read"] = False
    return out


def missing(mode: str) -> list[Part]:
    """The rows a mode still needs, by the rounds of the module (Control); the manuscript runs every part at once."""
    if mode == "manuscript":
        rows = stored(OUT / "manuscript.jsonl")
        parts = [
            Part(entry["fact"], name, seed, kind, True)
            for entry in registered()["manuscript"]
            for name in entry["cells"]
            for seed in SEEDS
            for kind in ("text", *readers.READERS[entry["fact"]].nulls(plant_cells(entry["fact"])[name]))
        ]
        return [part for part in parts if part.key not in rows]

    rows = stored(OUT / "plant.jsonl")
    out = []
    for view in views():
        reader = readers.READERS[view.fact]
        cells = [plant_cells(view.fact)[name] for name in view.cells]
        states = [judged(rows, view.fact, cell, seed) for cell in cells for seed in SEEDS]
        wanted = ["text"]
        if all(state.get("found") for state in states):
            wanted.append("line")
        if all(state.get("probe") for state in states):
            wanted += [kind for kind in reader.nulls(cells[0]) if kind != "line"]
        out += [Part(view.fact, name, seed, kind) for kind in wanted for name in view.cells for seed in SEEDS]
    return [part for part in out if part.key not in rows]


def part_row(part: Part, tick: Callable[[], None] | None = None) -> dict:
    """
    One row: the text of a cell (a plant with the score of its planted key) or the draws of a null. The long fields
    of the readers' rows (DROPPED, the reading past LATIN_SHOWN letters) are left out: the output of a quick run on
    the pool is cut at 40 000 characters.
    """
    began = time.monotonic()
    reader = readers.READERS[part.fact]
    cell = part.cell
    with staged.searching(SEARCH, part.seed) as record:
        if part.part == "text":
            row = reader.text_row(cell)
            planted = None if part.manuscript else staged.best_planted(record, reader.truth(cell), reader.model(cell))
            if planted is not None:
                row["key_score"] = {key: round(value, 4) for key, value in dataclasses.asdict(planted).items()}
        else:
            row = reader.null_row(cell, part.part, tick)
    head = {"fact": part.fact, "cell": cell.name, "seed": part.seed, "part": part.part}
    kept = {key: value for key, value in row.items() if key not in DROPPED}
    if "latin" in kept:
        kept["latin"] = kept["latin"][:LATIN_SHOWN]
    return head | kept | {"seconds": round(time.monotonic() - began, 1)}


def run(parts: list[Part], minutes: float) -> None:
    """The parts computed one by one and appended; run again (after `table`) for the next round."""
    OUT.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    print(f"{len(parts)} parts to do", flush=True)
    for part in parts:
        if time.monotonic() - started > minutes * 60:
            print("out of time, run again to go on", flush=True)
            return

        row = part_row(part)
        with part.target().open("a") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"{part.fact} | {row['cell']} | seed {part.seed} | {part.part} | {row['seconds']:.0f} s", flush=True)
    print("all parts of this round done", flush=True)


def state_of(view: View, rows: dict) -> tuple[str, list[str]]:
    """Where a view stands (unlocked / the round it stopped at / not run) and a line per cell and seed."""
    lines, states = [], []
    for name in view.cells:
        cell = plant_cells(view.fact)[name]
        for seed in SEEDS:
            state = judged(rows, view.fact, cell, seed)
            states.append(state)
            lines.append(f"{name.split(' pages | ')[0]} seed {seed}: {cell_words(rows, view.fact, cell, seed, state)}")
    if any(not state for state in states):
        return "not run", lines
    if all(state.get("read") for state in states):
        return "unlocked", lines
    if not all(state["found"] for state in states):
        return "key not found", lines
    if not all(state.get("probe", True) for state in states):
        return "found, under line", lines
    if any(state.get("read") is False for state in states):
        return "found, under a null", lines
    return "in progress", lines


def cell_words(rows: dict, fact: str, cell: object, seed: int, state: dict) -> str:
    text = rows.get((fact, cell.name, seed, "text"))
    if text is None:
        return "not run"

    words = [f"C {text['c']:.3f} E {text['e']:.3f} letters {text['held_letters']}"]
    if "back" in text:
        words.insert(0, f"back {text['back']:.2f}")
    if "key_score" in text:
        score = text["key_score"]
        words.append(f"key {score['found']:.3f} planted {score['planted']:.3f}")
    words += [f"{kind} {c}/{e}" for kind, (c, e) in state["over"].items()]
    if "read" in state:
        words.append(f"READ {state['read']}")
    return " | ".join(words)


def table() -> None:
    rows = stored(OUT / "plant.jsonl")
    print(f"search {SEARCH}, seeds {SEEDS}; rule: {READ_RULE}; key found = letters back >= {FOUND}")
    print("per cell: letters back, C, E, held-out letters, key score found / planted, per null draws under C/E\n")
    counts = collections.Counter()
    for view in views():
        state, lines = state_of(view, rows)
        counts[view.fact, state] += 1
        print(f"{view.fact:<6}| {view.name:<72} {state}")
        for line in lines:
            print(f"        {line}")
    print("\nviews by reader and state")
    for (fact, state), count in sorted(counts.items()):
        print(f"   {fact:<6} {state:<20} {count}")


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def register() -> None:
    """
    The registration before the manuscript: the rule, the search, the unlocked views with their cells, the views
    that stay undecided with where they stopped, and the prints of the files and of the reading layer.

    Raises:
        ValueError: A registration is already there, or a view is still in a round.
    """
    if REGISTRATION.exists():
        raise ValueError(f"{REGISTRATION.name} exists: move it aside as void with its reason, then register again")

    rows = stored(OUT / "plant.jsonl")
    states = {view: state_of(view, rows)[0] for view in views()}
    open_views = [view.name for view, state in states.items() if state in ("not run", "in progress")]
    if open_views:
        raise ValueError(f"{len(open_views)} views are not through the gate: {open_views[:3]}")

    body = {
        "name": "undecided_views_staged_search",
        "origin": "re-run of undecided views with the staged search, I431",
        "question": "Do the views of the readers of 7 Dec 2026 (I422, I423, I428) whose plants were not read in every unit become decidable when the key is searched from a hot start, and do hand 2 and hand 3 read under them?",
        "readers": "the finished modules as they are (anchor_run, section_run, spoj_run, spoj_more_run): cells, plants with the same seeds, nulls, split and battery; only the search is exchanged (staged_common.searching)",
        "search": {
            "kind": SEARCH,
            "many_to_one": "many_to_one_groups.staged_search over the same chains, one group, the caller's budget with the start and end below and three times the temperatures",
            "additive_key": "the additive key annealed from a random key (Stream.climb) from the start to the end below, the ascent, the kicks, the best of the budget's restarts by the score; no stage of free letters",
            "hot": staged.HOT,
            "cold": staged.COLD,
            "heats_times": staged.HEATS_TIMES,
            "staged": dataclasses.asdict(staged.STAGED),
            "seeds": list(SEEDS),
            "seed_rule": "seed 1 searches with the reader's generator; seed 2 with a generator seeded by one draw of it and 2: the text and the draws of a null are the same",
            "draws": DRAWS,
        },
        "read": READ_RULE,
        "gate": f"rounds: text; `line` when letters back >= {FOUND} in every cell of the view under both seeds; the other nulls when every cell stands above every draw of `line`; unlocked = every cell READ under both seeds",
        "verdict": {
            "reads": "a registered view READ in every unit under both seeds",
            "no": "a registered view not READ so",
            "undecided": "a view that is not unlocked: not run on the manuscript",
            "views": "a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "manuscript": [
            {"fact": view.fact, "view": view.name, "cells": list(view.cells)}
            for view, state in states.items()
            if state == "unlocked"
        ],
        "undecided": {view.fact + " | " + view.name: state for view, state in states.items() if state != "unlocked"},
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(
        f"registered {rule.registration_sha(body)}: {len(body['manuscript'])} views, {len(body['undecided'])} undecided"
    )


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
        every = True
        words = []
        for name in entry["cells"]:
            cell = Part(entry["fact"], name, 1, "text", True).cell
            for seed in SEEDS:
                state = judged(rows, entry["fact"], cell, seed)
                every &= bool(state.get("read"))
                words.append(
                    f"{cell.unit} seed {seed}: {cell_words(rows, entry['fact'], cell, seed, state or {'over': {}})}"
                )
        reads += every
        print(f"{entry['fact']:<6}| {entry['view']:<60} {'reads' if every else 'no'}")
        for line in words:
            print(f"        {line}")
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print(f"undecided (not unlocked, not run): {len(registration['undecided'])}")


if __name__ == "__main__":
    main()
