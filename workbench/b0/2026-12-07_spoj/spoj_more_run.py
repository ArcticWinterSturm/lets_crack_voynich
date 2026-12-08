"""
The readers of spoj_more.py (the addition: families A, S, Q, R) on planted texts and on the manuscript, cell by cell,
with a registration of their own. spoj_run.py and the first registration stay as they are.

Question  does a stretch of one hand read as a language when (A) a run of neighbouring words on one anchor is one
          letter at the place "anchor + shift said by the edits of the run", the runs cut in the line, over the
          page, or inside two interleaved streams of words; (S) the words i and i + 2 are one letter as in family
          B; (Q) a word is the sign on the ray of its anchor, the ring and the quarter of the wheel both named by
          parts of its edit? (R) is family C of the first run again, for its gate with a corrected plant.
Measure   as spoj_run.py: the battery's C and E of the held-out pages; beside, `order`, unread and idle shares.
Null      `line`, `adjust`, `r2_order`, for Q and R `matched`; DRAWS draws each, each searched anew.
Control   as spoj_run.py: the probe of power (the text of a plant and the null `line`), then the gate (every null);
          READ = C and E above every draw of every null of the axis. The manuscript is run after `register`, once,
          on the views whose plant was READ in every unit of the length. A view of R is run on the manuscript only
          when the first registration did not have it as a view of C (the reader is the same; what the first run
          read stays read once).
Merged    what spoj_common says.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_run.py plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_run.py register --note '...'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_run.py manuscript
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_run.py summary --file plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_run.py verdict
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import datetime
import dataclasses
from pathlib import Path
from collections.abc import Callable

import spoj_run
import spoj_text
import spoj_more as more
import spoj_common as spoj
from box import sources
from box.control import rule
from box.control import streams

OUT = spoj_run.OUT
REGISTRATION = OUT / "registration_addition.json"
FILE_OF = {"plant": OUT / "plant_addition.jsonl", "manuscript": OUT / "manuscript_addition.jsonl"}
SHORT = (
    more.Axis("A", "tall", "first", "line"),
    more.Axis("A", "tall", "digits_e", "line"),
    more.Axis("A", "tall", "length", "line"),
    more.Axis("A", "tall", "first", "line", 2, "shared"),
    more.Axis("S", "tall", segment="line", streams=2, view="k2s4", anchors="first"),
    more.Axis("Q", "tall", part="prefix", quarter="e"),
    *(more.Axis("R", "tall", part=part) for part in spoj.RING_VALUES),
)
FILES = (
    *spoj_run.FILES,
    "workbench/b0/2026-12-07_spoj/spoj_more.py",
    "workbench/b0/2026-12-07_spoj/spoj_more_run.py",
)

# spoj_run's rows, rule and printouts look the nulls of a family up in this table; the families of the addition are
# entered here so that those functions serve them as they are.
spoj.NULLS.update(more.NULLS)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("plant", "register", "manuscript", "table", "summary", "profiles", "verdict"))
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--note", default="")
    parser.add_argument("--file", default="plant", choices=tuple(FILE_OF))
    parser.add_argument("--only", default="", help="run only the cells whose name holds this text")
    args = parser.parse_args()
    if args.what == "plant":
        print(sources.banner(sources.pages(language="B")))
        run([cell for cell in plant_cells() if args.only in cell.name], FILE_OF["plant"], args.minutes)
    elif args.what == "register":
        register(args.note)
    elif args.what == "manuscript":
        print(sources.banner(sources.pages(language="B")))
        cells = manuscript_cells(registered())
        run([cell for cell in cells if args.only in cell.name], FILE_OF["manuscript"], args.minutes)
    elif args.what == "verdict":
        verdict()
    elif args.what == "summary":
        spoj_run.summary(FILE_OF[args.file])
    elif args.what == "profiles":
        spoj_run.profiles(FILE_OF[args.file])
    else:
        spoj_run.table(FILE_OF[args.file])


def plant_cells() -> list[spoj_run.Cell]:
    """The plants: 12 pages of both hands on every axis; 6 and 3 pages and f57r + f66r on SHORT."""
    base = [spoj_run.Cell(unit, 12, axis, True) for axis in more.all_axes() for unit in spoj_run.HANDS]
    short = [
        spoj_run.Cell(unit, pages, axis, True)
        for pages in (6, 3, 2)
        for axis in SHORT
        for unit in spoj_run.GROUPS[pages]
    ]
    return base + short


def manuscript_cells(registration: dict) -> list[spoj_run.Cell]:
    out = []
    for entry in registration["manuscript"]:
        axis = more.Axis(**entry["axis"])
        out += [spoj_run.Cell(unit, entry["pages"], axis) for unit in entry["units"]]
    return out


def run(cells: list[spoj_run.Cell], path: Path, minutes: float) -> None:
    """The parts of the cells that are not in the file yet and are worth running, appended one by one."""
    started = time.monotonic()
    have = spoj_run.stored(path)
    todo = [(cell, part) for cell in cells for part in spoj_run.parts_of(cell) if part not in have.get(cell.name, {})]
    print(f"{len(cells)} cells, {len(todo)} parts to do", flush=True)
    for cell, part in todo:
        if time.monotonic() - started > minutes * 60:
            print("out of time, run again to go on", flush=True)
            return

        mine = spoj_run.stored(path).get(cell.name, {})
        if part in mine or not spoj_run.worth_running(cell, part, mine):
            continue

        with path.open("a") as out:
            out.write(json.dumps(part_row(cell, part), ensure_ascii=False) + "\n")
        mine = spoj_run.stored(path)[cell.name]
        if "text" in mine:
            print(spoj_run.line_of(cell.name, mine), flush=True)
    print("all parts done", flush=True)


def part_row(cell: spoj_run.Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """One row of the file: the text of a cell or one of its nulls, with its name and the time it took."""
    began = time.monotonic()
    row = text_row(cell) if part == "text" else null_row(cell, part, tick)
    return {"cell": cell.name, "part": part} | row | {"seconds": round(time.monotonic() - began, 1)}


def text_row(cell: spoj_run.Cell) -> dict:
    """The text of a cell read and put through the battery."""
    text, plant = text_of(cell)
    views = spoj_run.views_of(cell.unit)
    model = spoj_run.model_of(cell)
    found = more.read(text, cell.axis, views, model, streams.np_rng(spoj.SEED, cell.name, "text"))
    judged = spoj.judged(found)
    row: dict = {
        "words": len(text),
        "held_units": int(sum(len(page) for page in found.letters)),
        "held_letters": judged.letters,
        "learned_letters": found.learned_letters,
        "unread": round(found.unread, 4),
        "idle": round(found.idle, 4),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
        "c": round(judged.c, 4),
        "e": round(judged.e, 4),
        "latin": judged.latin[: spoj_run.LATIN_SHOWN],
        "profile": more.profile(text, cell.axis, views),
    }
    if cell.axis.family in ("Q", "R"):
        row["found"] = found.found
    if plant is not None:
        shape = more.varied(spoj_text.manuscript(cell.unit, cell.pages), cell.axis.variant)
        row["back"] = round(more.letters_back(found, plant, cell.axis, views), 3)
        row["profile_manuscript"] = more.profile(shape, cell.axis, views)
        secret = {key: value for key, value in plant.secret.items() if key not in ("theta", "sigma")}
        row["plant"] = {key: round(value, 3) for key, value in dataclasses.asdict(plant.knobs).items()} | {
            "balance": round(plant.balance, 4),
            "secret": secret,
        }
    return row


def null_row(cell: spoj_run.Cell, kind: str, tick: Callable[[], None] | None = None) -> dict:
    """DRAWS draws of one null of a cell, each searched anew and put through the battery; `tick` after every draw."""
    text, _ = text_of(cell)
    views = spoj_run.views_of(cell.unit)
    model = spoj_run.model_of(cell)
    values: dict[str, list[float]] = {"order": [], "c": [], "e": [], "unread": []}
    for draw in range(spoj.DRAWS):
        drawn = streams.np_rng(spoj.SEED, cell.name, kind, draw)
        search = streams.np_rng(spoj.SEED, cell.name, kind, draw, "search")
        found = more.null_read(text, cell.axis, kind, views, model, drawn, search)
        judged = spoj.judged(found)
        values["order"].append(round(found.order, 4))
        values["c"].append(round(judged.c, 4))
        values["e"].append(round(judged.e, 4))
        values["unread"].append(round(found.unread, 4))
        if tick is not None:
            tick()
    return values


def text_of(cell: spoj_run.Cell) -> tuple[spoj_text.Text, spoj.Plant | None]:
    shape = more.varied(spoj_text.manuscript(cell.unit, cell.pages), cell.axis.variant)
    if not cell.plant:
        return shape, None

    plant = more.planted(shape, cell.axis, spoj_run.views_of(cell.unit), cell.language, cell.seed)
    return plant.text, plant


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((spoj_run.REPO / name).read_bytes()).hexdigest() for name in FILES}


def first_ring_views() -> set[tuple[int, str, str]]:
    """The views of family C the first registration ran on the manuscript, as (pages, part, rule)."""
    first = json.loads(spoj_run.REGISTRATION.read_text())["registration"]
    return {
        (entry["pages"], entry["axis"]["part"], entry["axis"]["rule"])
        for entry in first["manuscript"]
        if entry["axis"]["family"] == "C"
    }


def register(note: str) -> None:
    """
    The registration of the addition before its run on the manuscript.

    Raises:
        ValueError: A registration is already there.
    """
    if REGISTRATION.exists():
        raise ValueError(f"{REGISTRATION} exists: move it aside as void with its reason, then register again")

    plants = spoj_run.stored(FILE_OF["plant"])
    judged = {name: spoj_run.verdict_of(parts, name) for name, parts in plants.items() if "text" in parts}
    passed = sorted(name for name, found in judged.items() if found.get("read"))
    already = first_ring_views()
    entries, undecided, ring_again, ring_lost = [], [], [], []
    for pages, units in spoj_run.GROUPS.items():
        for axis in more.all_axes():
            names = [spoj_run.Cell(unit, pages, axis, True).name for unit in units]
            if not all(name in judged for name in names):
                continue

            every = all(name in passed for name in names)
            ran = axis.family == "R" and not axis.variant and (pages, axis.part, axis.rule) in already
            if every and ran:
                ring_again.append(f"{pages} pages | {axis}")
            elif every:
                entries.append({"axis": dataclasses.asdict(axis), "pages": pages, "units": list(units)})
            else:
                undecided.append(f"{pages} pages | {axis}")
                if ran:
                    ring_lost.append(f"{pages} pages | {axis}")

    body = {
        "name": "anchor_over_words, addition",
        "origin": "the same picture of an outside reader of 7 Dec 2026 as the first registration; family A on the coordinator's word that its condition (runs above shuffled lines) was hers and wrongly put; the streams from anchor_lags_run.txt; not RemoteFox's sentences",
        "question": "Does a stretch of one hand read as a language when (A) a run of neighbouring words on one anchor is one letter, letter = alphabet[(place of the anchor + shift(symbol of the run)) mod 17], with the runs cut in the line, over the page or inside two interleaved streams; (S) the words i and i + 2 are one letter as in family B; (Q) a word is the sign on the ray of its anchor with the ring and the quarter both named by parts of its edit?",
        "families": more.__doc__,
        "family R": "family C of the first registration with the same reader; only its plant is corrected (every letter has a sign, the finger stays on the anchor). A view of R the first registration ran as C is not run again (r_views_already_run); a view it did not have is run here; a view it had whose corrected plant the gate does not read is listed in r_views_no_longer_gated: its `no` of the first run stands on a gate with the first plant only",
        "note": note,
        "split": "pages of the text alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out; a held-out unit with a symbol or sign the learning pages did not have is unread",
        "search": {
            "A, S": dataclasses.asdict(spoj.anchor.BUDGET) | dataclasses.asdict(spoj.anchor.STAGES),
            "Q, R quick": dataclasses.asdict(spoj.QUICK_BUDGET),
            "Q, R full": dataclasses.asdict(spoj.RING_BUDGET),
            "Q": {"sweeps": more.SWEEPS, "full searches": more.FULL_SEARCHES},
            "R": {"full searches": spoj.FULL_SEARCHES},
            "draws": spoj.DRAWS,
            "seed": spoj.SEED,
        },
        "nulls": "line, adjust, r2_order and for Q and R matched, as in the first registration; every draw searched anew and put through the battery",
        "battery": "decrypt.Reading of the held-out pages (a section per page and stream, a read unit one place, an unread unit a slip), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": spoj_run.READ_RULE + "; z is shown beside and decides nothing",
        "verdict": {
            "reads": "a view (axis x length) READ in every unit of its length (both hands; f57r + f66r alone)",
            "no": "a registered view whose units are not all READ",
            "undecided": "a view whose plant the probe or the gate did not read in every unit of its length: not run",
            "views": f"{len(entries)} views; a view that reads is reported with the count of views beside it",
        },
        "gate_passed": passed,
        "gate_failed": sorted(name for name, found in judged.items() if found.get("read") is False),
        "undecided": undecided,
        "r_views_already_run": ring_again,
        "r_views_no_longer_gated": ring_lost,
        "manuscript": entries,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(
        f"registered {rule.registration_sha(body)}: {len(entries)} views, {len(undecided)} undecided, "
        f"{len(ring_again)} views of R already run as C, {len(ring_lost)} of them no longer gated"
    )


def registered() -> dict:
    """
    The registration of the addition, checked against the files as they are now.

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
    """The verdict by the registration of the addition, view by view."""
    registration = registered()
    rows = spoj_run.stored(FILE_OF["manuscript"])
    print(
        f"registration {rule.registration_sha(registration)}; {len(registration['manuscript'])} views; rule: {registration['read']}"
    )
    reads = 0
    for entry in registration["manuscript"]:
        axis = more.Axis(**entry["axis"])
        words = []
        every = True
        for unit in entry["units"]:
            cell = spoj_run.Cell(unit, entry["pages"], axis)
            parts = rows.get(cell.name, {})
            found = spoj_run.verdict_of(parts, cell.name) if "text" in parts else {}
            if "read" not in found:
                words.append(f"{unit}: not run")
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
                f"{unit}: READ {found['read']} C {text['c']:.3f} E {text['e']:.3f} unread {text['unread']:.3f} [{cells}]"
            )
        reads += every
        print(f"{entry['pages']:>2} pages | {axis!s:<58} {'reads' if every else 'no'} | " + " | ".join(words))
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print(f"undecided (plant not read, not run): {len(registration['undecided'])}")
    print(f"views of R the first registration ran as C: {len(registration['r_views_already_run'])} still gated, "
          f"{len(registration['r_views_no_longer_gated'])} no longer gated")  # fmt: skip


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
