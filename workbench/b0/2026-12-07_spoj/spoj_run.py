"""
The readers of spoj_common.py (family B: anchor and group; family C: which ring) on planted texts and on the
manuscript, cell by cell.

Question  does a stretch of one hand read as a language when (B) k neighbouring words are one letter at the place
          "anchor of the stem + shift said by the k digits of their edits", or (C) every word is the sign on the ray
          of its stem's anchor on the ring its edit names, on the wheel as drawn?
Measure   the battery's C (Latin bits per letter after its solver) and E (share of letters inside Latin forms) of the
          held-out pages read with the key searched on the learning pages; beside, the reader's own `order`, the
          share of held-out units left unread and the share of words that carry nothing by the rule.
Null      `line`, `adjust`, `r2_order` and for family C `matched` (spoj_common, Nulls); DRAWS draws each, every draw
          searched anew and put through the same battery. z = decrypt.z_against (in units of the nulls' sigma),
          beside only.
Control   plant: Latin written by the same rule on the shape of the manuscript with its own words (spoj_common,
          Plant). First the probe of power (the text and the null `line`): an axis whose plant does not stand above
          every draw of `line` is UNDECIDED and goes no further. Then the gate (every null of the axis). A text is
          READ when C and E both stand above every one of the DRAWS draws of every null of its axis (READ_RULE).
          The manuscript is run only after `register`, once, on the axes and lengths whose plant was READ in every
          unit of the length. Beside: the plant with 5 % of local slips on a few axes.
Merged    what spoj_common says (the stem N4, the edit, `ain` and `aiin` in family C).

Rows are appended to the .jsonl, one per text and one per null of a cell; what is there is skipped; --minutes stops.
Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py register --note '...'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py manuscript
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py summary --file plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py verdict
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

import spoj_text
import spoj_common as spoj
from box import sources
from box.battery import decrypt
from box.battery import edit_digits
from box.control import rule
from box.control import streams
from box.plaintext import folded17

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-07_anchor_over_words"
REGISTRATION = OUT / "registration.json"
HANDS = ("hand 2", "hand 3")
GROUPS = {12: HANDS, 6: HANDS, 3: HANDS, 2: ("f57r+f66r",)}
MEASURES = ("c", "e")
READ_RULE = f"C and E above all {spoj.DRAWS} draws of each of the nulls of the axis"
SHORT_B = (
    spoj.Axis("B", "tall", "k2s4", "line", "first"),
    spoj.Axis("B", "tall", "k2s4", "line", "sum"),
    spoj.Axis("B", "tall", "k3e", "line", "first"),
    spoj.Axis("B", "tall", "k3sum", "line", "first"),
)
SHORT_C = tuple(spoj.Axis("C", "tall", part=part) for part in spoj.RING_VALUES)
SLIPS = 0.05
LATIN_SHOWN = 700
FILES = (
    "workbench/b0/2026-12-07_spoj/spoj_text.py",
    "workbench/b0/2026-12-07_spoj/spoj_common.py",
    "workbench/b0/2026-12-07_spoj/spoj_run.py",
    "workbench/b0/2026-12-07_kotva/anchor_common.py",
    "workbench/b0/2026-12-05_homofon/homofon_common.py",
    "workbench/b0/2026-12-04_kmen/stem_common.py",
    "scripts/box/battery/stem_runs.py",
    "scripts/box/wheel/rays.py",
    "scripts/box/wheel/dealt_items.py",
    "scripts/box/battery/additive_key.py",
    "scripts/box/battery/edit_digits.py",
    "scripts/box/battery/additive_key_native.c",
    "scripts/box/battery/many_to_one.py",
    "scripts/box/battery/many_to_one_native.c",
    "scripts/box/battery/decrypt.py",
    "scripts/box/control/line_nulls.py",
    "scripts/box/control/dealt_values.py",
    "scripts/box/plaintext/folded17.py",
)


@dataclasses.dataclass(frozen=True)
class Cell:
    unit: str
    pages: int
    axis: spoj.Axis
    plant: bool = False
    errors: float = 0.0
    seed: int = 1
    language: str = "latin"

    @property
    def name(self) -> str:
        what = f"plant errors {self.errors} seed {self.seed}" if self.plant else "manuscript"
        return f"{self.unit} {self.pages} pages | {self.axis} | {self.language} | {what}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("plant", "register", "manuscript", "table", "summary", "profiles", "verdict"))
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--note", default="")
    parser.add_argument("--file", default="plant")
    parser.add_argument("--only", default="", help="run only the cells whose name holds this text")
    args = parser.parse_args()
    if args.what == "plant":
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
    elif args.what == "summary":
        summary(OUT / f"{args.file}.jsonl")
    elif args.what == "profiles":
        profiles(OUT / f"{args.file}.jsonl")
    else:
        table(OUT / f"{args.file}.jsonl")


def plant_cells() -> list[Cell]:
    """
    The plants: 12 pages of both hands on every axis; 6 and 3 pages and f57r + f66r on SHORT_B and SHORT_C; and on
    those, 12 pages with SLIPS of local slips.
    """
    axes = spoj.axes_b() + spoj.axes_c()
    base = [Cell(unit, 12, axis, True) for axis in axes for unit in HANDS]
    short = [
        Cell(unit, pages, axis, True) for pages in (6, 3, 2) for axis in SHORT_B + SHORT_C for unit in GROUPS[pages]
    ]
    slips = [Cell(unit, 12, axis, True, SLIPS) for axis in SHORT_B + SHORT_C for unit in HANDS]
    return base + short + slips


def manuscript_cells(registration: dict) -> list[Cell]:
    out = []
    for entry in registration["manuscript"]:
        axis = spoj.Axis(**entry["axis"])
        out += [Cell(unit, entry["pages"], axis) for unit in entry["units"]]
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
            print(line_of(cell.name, have), flush=True)
    print("all parts done", flush=True)


def parts_of(cell: Cell) -> tuple[str, ...]:
    return "text", *spoj.NULLS[cell.axis.family]


def worth_running(cell: Cell, part: str, have: dict[str, dict]) -> bool:
    """
    The probe of power: for a plant a null after `line` is run only when its C stands above every draw of `line`
    (one that does not is undecided whatever the other nulls say).
    """
    if not cell.plant or part in ("text", "line"):
        return True
    if "text" not in have or "line" not in have:
        return False
    return above(have["text"]["c"], have["line"]["c"]) == spoj.DRAWS


def part_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """One row of the file: the text of a cell or one of its nulls, with its name and the time it took."""
    began = time.monotonic()
    row = text_row(cell) if part == "text" else null_row(cell, part, tick)
    return {"cell": cell.name, "part": part} | row | {"seconds": round(time.monotonic() - began, 1)}


def text_row(cell: Cell) -> dict:
    """The text of a cell read and put through the battery."""
    text, plant = text_of(cell)
    views = views_of(cell.unit)
    found = spoj.read(text, cell.axis, views, model_of(cell), streams.np_rng(spoj.SEED, cell.name, "text"))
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
        "latin": judged.latin[:LATIN_SHOWN],
        "profile": spoj.profile(text, cell.axis, views),
    }
    if cell.axis.family == "C":
        row["found"] = found.found
    if plant is not None:
        row["back"] = round(spoj.letters_back(found, plant.truth), 3)
        row["profile_manuscript"] = spoj.profile(spoj_text.manuscript(cell.unit, cell.pages), cell.axis, views)
        row["plant"] = {key: round(value, 3) for key, value in dataclasses.asdict(plant.knobs).items()} | {
            "balance": round(plant.balance, 4)
        }
        if cell.axis.family == "C":
            row["plant"]["secret"] = plant.secret
    return row


def null_row(cell: Cell, kind: str, tick: Callable[[], None] | None = None) -> dict:
    """DRAWS draws of one null of a cell, each searched anew and put through the battery; `tick` after every draw."""
    text, _ = text_of(cell)
    views = views_of(cell.unit)
    model = model_of(cell)
    values: dict[str, list[float]] = {"order": [], "c": [], "e": [], "unread": []}
    for draw in range(spoj.DRAWS):
        drawn = streams.np_rng(spoj.SEED, cell.name, kind, draw)
        search = streams.np_rng(spoj.SEED, cell.name, kind, draw, "search")
        found = spoj.null_read(text, cell.axis, kind, views, model, drawn, search)
        judged = spoj.judged(found)
        values["order"].append(round(found.order, 4))
        values["c"].append(round(judged.c, 4))
        values["e"].append(round(judged.e, 4))
        values["unread"].append(round(found.unread, 4))
        if tick is not None:
            tick()
    return values


def text_of(cell: Cell) -> tuple[spoj_text.Text, spoj.Plant | None]:
    shape = spoj_text.manuscript(cell.unit, cell.pages)
    if not cell.plant:
        return shape, None

    plant = spoj.planted(shape, cell.axis, views_of(cell.unit), cell.language, cell.errors, cell.seed)
    return plant.text, plant


@functools.cache
def views_of(unit: str) -> dict[str, edit_digits.View]:
    return spoj.hand_views(unit)


def model_of(cell: Cell) -> folded17.Model:
    return folded17.trained(cell.language, folded17.held_out_text(cell.language))


def stored(path: Path) -> dict[str, dict[str, dict]]:
    """Per cell its rows by part (`text` or the name of a null)."""
    out: dict[str, dict[str, dict]] = {}
    if path.exists():
        for row in map(json.loads, path.read_text().splitlines()):
            out.setdefault(row["cell"], {})[row["part"]] = row
    return out


def above(value: float, nulls: list[float]) -> int:
    return int(sum(value > null for null in nulls))


def family_of(name: str) -> str:
    return name.split(" | ")[1][0]


def verdict_of(parts: dict[str, dict], name: str) -> dict:
    """
    Per value and null the number of draws under the text and z; `probe` (C above every draw of `line`) and, once
    every null of the axis is in or the probe failed, `read` by READ_RULE.
    """
    text = parts["text"]
    out: dict = {"above": {}, "z": {}}
    for kind, nulls in parts.items():
        if kind == "text":
            continue
        for key in ("order", *MEASURES):
            out["above"][f"{key} {kind}"] = above(text[key], nulls[key])
            out["z"][f"{key} {kind}"] = round(decrypt.z_against(text[key], np.array(nulls[key])), 2)
    if "c line" in out["above"]:
        out["probe"] = out["above"]["c line"] == spoj.DRAWS
    names = [f"{key} {kind}" for key in MEASURES for kind in spoj.NULLS[family_of(name)]]
    if all(found in out["above"] for found in names):
        out["read"] = all(out["above"][found] == spoj.DRAWS for found in names)
    elif out.get("probe") is False:
        out["read"] = False
    return out


def line_of(name: str, parts: dict[str, dict]) -> str:
    text = parts["text"]
    found = verdict_of(parts, name)
    words = [name, f"held units {text['held_units']} unread {text['unread']:.3f} idle {text['idle']:.3f}"]
    if "back" in text:
        words.append(f"back {text['back']:.2f}")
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


def table(path: Path) -> None:
    for name, parts in stored(path).items():
        if "text" in parts:
            print(line_of(name, parts))


def summary(path: Path) -> None:
    """
    A line per cell: unread and idle shares, letters back (plants), C and E with the lowest number of draws under
    them over the nulls of the cell and the lowest z, the probe and the rule.
    """
    print("cell | unread | idle | back | C (draws under, lowest z) | E (draws under, lowest z) | probe | read")
    for name, parts in stored(path).items():
        if "text" not in parts:
            continue

        text, found = parts["text"], verdict_of(parts, name)
        cells = []
        for key in MEASURES:
            have = [kind for kind in spoj.NULLS[family_of(name)] if f"{key} {kind}" in found["above"]]
            under = min((found["above"][f"{key} {kind}"] for kind in have), default=-1)
            z = min((found["z"][f"{key} {kind}"] for kind in have), default=float("nan"))
            cells.append(f"{text[key]:.3f} ({under}, {z:+.1f})")
        back = f"{text['back']:.2f}" if "back" in text else "-"
        rules = f"{found.get('probe', '?')} | {found.get('read', '?')}"
        print(f"{name} | {text['unread']:.3f} | {text['idle']:.3f} | {back} | {cells[0]} | {cells[1]} | {rules}")


def profiles(path: Path) -> None:
    """How far every plant is from the manuscript it is written on."""
    keys = ("classes", "class_bits", "edit_given_stem_bits", "unit_bits", "same_class", "same_anchor")
    for name, parts in stored(path).items():
        text = parts.get("text", {})
        if "profile_manuscript" not in text:
            continue

        pairs = " ".join(f"{key} {text['profile_manuscript'][key]} / {text['profile'][key]}" for key in keys)
        print(f"{name}: manuscript / plant: {pairs} | {text['plant']}")


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def register(note: str) -> None:
    """
    The registration before the manuscript: the rule, what the probe and the gate said, the cells to run and the
    prints of the files and of the reading layer.

    Raises:
        ValueError: A registration is already there (a new one is a new file by hand, the old kept as void).
    """
    if REGISTRATION.exists():
        raise ValueError(f"{REGISTRATION} exists: move it aside as void with its reason, then register again")

    plants = stored(OUT / "plant.jsonl")
    judged = {name: verdict_of(parts, name) for name, parts in plants.items() if "text" in parts}
    passed = sorted(name for name, found in judged.items() if found.get("read"))
    entries, undecided = [], []
    for pages, units in GROUPS.items():
        for axis in spoj.axes_b() + spoj.axes_c():
            names = [Cell(unit, pages, axis, True).name for unit in units]
            if not all(name in judged for name in names):
                continue
            if all(name in passed for name in names):
                entries.append({"axis": dataclasses.asdict(axis), "pages": pages, "units": list(units)})
            else:
                undecided.append(f"{pages} pages | {axis}")

    body = {
        "name": "anchor_over_words",
        "origin": "the picture of an outside reader of 7 Dec 2026 (remotefox/remotefox_otoceni_a_uprava.md, section 7), taken up on RemoteFox's word of 7 Dec 2026; not his sentence",
        "question": "Does a stretch of one hand read as a language when (B) k neighbouring words are one letter, letter = alphabet[(pos(anchor) + shift(k digits of their edits)) mod 17], or (C) every word is the sign on the ray of its stem's anchor on the ring its edit names, on the wheel of f57v as drawn?",
        "family A": "runs of neighbouring words on one anchor as the unit: not built. Neighbouring words of a line share the anchor no more often than the same words of the line in another order in hand 2 (run_lengths_run.txt), so the unit has nothing to stand on; written before any reader was run",
        "family B": "segments = lines or paragraphs, phase zero at the start of the segment, k = 2 or 3 words a letter, the words left at the end of a segment carry nothing; digits by the views of box.battery.edit_digits built from the learning pages of the 12 pages of the hand; pos = the place on the row of ring 2 of the anchor (box.battery.stem_runs: tall / first / last) of the first word, or the sum mod 17 of the places of all k words; the shift of every symbol, the place of a bare stem and the order of the alphabet are searched (box.battery.additive_key)",
        "family C": "the place of the anchor says the ray, one part of the edit (prefix / number of e / ending with ain = aiin) says the ring 1..4, the word is the sign under the ray (box.wheel.rays, ring 2 = the row); the table value -> ring (24) and the quarter (4) are searched with a key sign -> letter (box.battery.many_to_one); a bare stem is a sign of its own per ring",
        "note": note,
        "split": "pages of the text alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out; a held-out unit with a symbol or sign the learning pages did not have is unread (a slip for the battery)",
        "search": {
            "B": dataclasses.asdict(spoj.anchor.BUDGET) | dataclasses.asdict(spoj.anchor.STAGES),
            "C quick": dataclasses.asdict(spoj.QUICK_BUDGET),
            "C full": dataclasses.asdict(spoj.RING_BUDGET) | {"searches": spoj.FULL_SEARCHES},
            "draws": spoj.DRAWS,
            "seed": spoj.SEED,
        },
        "nulls": {
            "line": "inner words of every line in a new order, first and last word in place",
            "adjust": "edits dealt among the words of the same stem within the page, stems in place",
            "r2_order": "the text as it is, read with the seventeen places of the row in a random order",
            "matched": "family C only: the text as it is, read over a wheel whose items of rings 1, 3, 4 are dealt among the places of items with as many signs",
            "same path": "every draw of every null: key searched anew on its learning pages, held-out pages read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out pages (a section per page, a read unit one place, an unread unit a slip), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": READ_RULE + "; z (decrypt.z_against, in units of the nulls' sigma) is shown beside and decides nothing",
        "verdict": {
            "reads": "a view (axis x length) READ in every unit of its length (both hands; f57r + f66r alone)",
            "no": "a registered view whose units are not all READ",
            "undecided": "a view whose plant the probe or the gate did not read in every unit of its length: not run on the manuscript",
            "views": f"{len(entries)} views; a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "gate_passed": passed,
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
        axis = spoj.Axis(**entry["axis"])
        words = []
        every = True
        for unit in entry["units"]:
            cell = Cell(unit, entry["pages"], axis)
            parts = rows.get(cell.name, {})
            found = verdict_of(parts, cell.name) if "text" in parts else {}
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
        print(f"{entry['pages']:>2} pages | {axis!s:<44} {'reads' if every else 'no'} | " + " | ".join(words))
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print(f"undecided (plant not read, not run): {len(registration['undecided'])}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
