"""
The additive reader of anchor_common.py on planted texts and on the manuscript, cell by cell.

Question  does a stretch of one hand read as a language when every word carries one letter, letter =
          alphabet[(pos(stem) + delta(adjustment)) mod 17], no word dropped? pos searched per stem (the envelope),
          or given by the place of a sign of the stem on the row of the wheel (anchor_common, Anchor).
Measure   the battery's C (Latin bits per letter after its solver) and E (share of letters inside Latin forms) of the
          held-out pages read with the key searched on the learning pages; beside, the reader's own `order`, which
          never decides, and the share of held-out words left unread.
Null      `line` (inner words of every line in a new order), `adjust` (adjustments dealt among the words of the same
          stem within the page) and, with an anchor from the wheel, `r2_order` (the places of the row in a random
          order before the sum); DRAWS draws each, every draw searched anew and put through the same battery; `all`
          (the whole text in a new order) beside. z = decrypt.z_against (in units of the nulls' sigma), shown
          beside only.
Control   plant: Latin written by the same rule on the shape of the manuscript (anchor_common, Plant), first with
          the null `line` only (the probe of power: which axes and lengths can pass at all), then with every null
          of the axis (the gate), with 5 % of local slips and in other languages. A text is READ when C and E both
          stand above every one of the DRAWS draws of every null of its axis (READ_RULE, the rule of the many-to-one
          reader of 5 Dec). Beside it, registered before the manuscript as the weaker reading and never the
          verdict: C alone above every draw of those nulls (C_RULE); on the planted texts E turned out to pass or
          fail by one or two draws while C stood above all of them. The manuscript is run only after `register`, on
          the axes and lengths the plant of which passed C_RULE in every unit of the length.
Merged    what the axis says (anchor_common, Word).

Rows are appended to the .jsonl, one per text and one per null of a cell; what is there is skipped; --minutes stops.
Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py plant --set probe
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py plant --set gate
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py register --note '...'
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py manuscript
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py table --file plant
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py verdict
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

import numpy as np

import anchor_common as anchor
from box import sources
from box.battery import additive_key
from box.control import rule
from box.control import streams
from box.control import dealt_values
from box.plaintext import folded17

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-07_anchor_shift_reader"
REGISTRATION = OUT / "registration.json"
HANDS = ("hand 2", "hand 3")
LANGUAGES = ("latin", "italian", "occitan", "mhg")
MAIN_NULLS = ("line", "adjust")
FIXED_NULLS = ("line", "adjust", "r2_order")
GROUPS = {12: HANDS, 6: HANDS, 3: HANDS, 2: ("f57r+f66r",)}
MEASURES = ("c", "e")
PLAIN_AXES = (anchor.Axis("whole", "free", False), anchor.Axis("sum", "near", False))
READ_RULE = f"C and E above all {anchor.DRAWS} draws of each of the nulls of the axis"
C_RULE = f"C above all {anchor.DRAWS} draws of each of the nulls of the axis"
ORDER_RULE = f"`order` above all {anchor.DRAWS} draws of each of the nulls of the axis"
SHORT_PAGES = 2
SHORT_FIXED = tuple(
    anchor.Axis(delta, "near", False, rule) for rule in anchor.ANCHOR_AXIS for delta in anchor.DELTA_AXIS
)
SIDE_AXES = (anchor.Axis("sum", "near", False), anchor.Axis("sum", "near", False, "tall"))
LATIN_SHOWN = 700
FILES = (
    "workbench/b0/2026-12-07_kotva/anchor_common.py",
    "workbench/b0/2026-12-07_kotva/anchor_run.py",
    "workbench/b0/2026-12-05_homofon/homofon_common.py",
    "workbench/b0/2026-12-04_kmen/stem_common.py",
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
    axis: anchor.Axis
    language: str
    plant: bool = False
    errors: float = 0.0
    seed: int = 1

    @property
    def name(self) -> str:
        what = f"plant errors {self.errors} seed {self.seed}" if self.plant else "manuscript"
        return f"{self.unit} {self.pages} pages | {self.axis} | {self.language} | {what}"


def text_of(cell: Cell) -> tuple[anchor.Marked, anchor.Plant | None]:
    shape = anchor.manuscript(cell.unit, cell.pages, cell.axis.merge)
    if not cell.plant:
        return shape, None
    plant = anchor.planted(shape, cell.axis, cell.language, cell.errors, cell.seed)
    return plant.text, plant


def model_of(cell: Cell) -> folded17.Model:
    return folded17.trained(cell.language, folded17.held_out_text(cell.language))


def text_row(cell: Cell) -> dict:
    """The text of a cell read and put through the battery."""
    text, plant = text_of(cell)
    found = anchor.read(text, cell.axis, model_of(cell), streams.np_rng(anchor.SEED, cell.name, "text"))
    judged = anchor.judged(found)
    row: dict = {
        "words": len(text.labels()),
        "parameters": len(found.numbering.number),
        "learned_letters": found.learned_letters,
        "held_words": int(sum(len(page) for page in found.letters)),
        "held_letters": judged.letters,
        "unread": round(found.unread, 4),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
        "c": round(judged.c, 4),
        "e": round(judged.e, 4),
        "latin": judged.latin[:LATIN_SHOWN],
        "movable_adjust": round(dealt_values.movable(anchor.adjust_groups(text)), 3),
        "profile": anchor.profile(text, cell.axis),
    }
    if plant is not None:
        shape = anchor.manuscript(cell.unit, cell.pages, cell.axis.merge)
        row["back"] = round(anchor.letters_back(found, plant.truth), 3)
        row["profile_manuscript"] = anchor.profile(shape, cell.axis)
        row["plant"] = {key: round(value, 3) for key, value in dataclasses.asdict(plant.knobs).items()} | {
            "balance": round(plant.balance, 4)
        }
    return row


def null_row(cell: Cell, kind: str, tick: Callable[[], None] | None = None) -> dict:
    """
    DRAWS draws of one null of a cell, each searched anew and put through the battery (module, Null); `tick` is
    called after every draw.
    """
    text, _ = text_of(cell)
    model = model_of(cell)
    values: dict[str, list[float]] = {"order": [], "c": [], "e": [], "unread": []}
    for draw in range(anchor.DRAWS):
        drawn = streams.np_rng(anchor.SEED, cell.name, kind, draw)
        search = streams.np_rng(anchor.SEED, cell.name, kind, draw, "search")
        if kind == "r2_order":
            found = anchor.read(text, cell.axis, model, search, order=drawn.permutation(additive_key.LETTERS))
        else:
            found = anchor.read(anchor.null_text(text, kind, drawn), cell.axis, model, search)
        judged = anchor.judged(found)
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


def part_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """One row of the file: the text of a cell or one of its nulls, with its name and the time it took."""
    began = time.monotonic()
    row = text_row(cell) if part == "text" else null_row(cell, part, tick)
    return {"cell": cell.name, "part": part} | row | {"seconds": round(time.monotonic() - began, 1)}


def worth_running(cell: Cell, part: str, have: dict[str, dict]) -> bool:
    """
    False for a null after `line` of a plant whose C does not stand above every draw of `line` (it passes neither
    READ_RULE nor C_RULE); the short stretch of SHORT_PAGES pages is always run whole, ORDER_RULE needs every null.
    """
    if not cell.plant or part in ("text", "line") or cell.pages == SHORT_PAGES:
        return True
    if "text" not in have or "line" not in have:
        return True
    return verdict_of(have, cell.name)["above"]["c line"] == anchor.DRAWS


def main_nulls(name: str) -> tuple[str, ...]:
    """The nulls the rule of a cell stands on: `r2_order` as well when the anchor is from the wheel."""
    return FIXED_NULLS if " anchor " in name else MAIN_NULLS


def parts_of(cell: Cell, mode: str) -> tuple[str, ...]:
    """The parts of a cell a mode runs: probe = `line` only; gate = the main nulls; manuscript = `all` beside."""
    if mode == "probe":
        return "text", "line"
    beside = ("all",) if mode == "manuscript" and cell.language == "latin" and cell.axis.anchor == "free" else ()
    return "text", *main_nulls(cell.name), *beside


def run(cells: list[Cell], path: Path, mode: str, minutes: float) -> None:
    """
    The parts of the cells that are not in the file yet, appended one by one. For a plant a null after `line` is
    run only when its C stands above every draw of `line`: one that does not passes neither rule.
    """
    OUT.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    todo = [
        (cell, part) for cell in cells for part in parts_of(cell, mode) if part not in stored(path).get(cell.name, {})
    ]
    print(f"{len(cells)} cells, {len(todo)} parts to do", flush=True)
    for cell, part in todo:
        if time.monotonic() - started > minutes * 60:
            print("out of time, run again to go on", flush=True)
            return
        have = stored(path).get(cell.name, {})
        if part in have:
            continue
        if not worth_running(cell, part, have):
            continue
        row = part_row(cell, part)
        with path.open("a") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        have = stored(path)[cell.name]
        if "text" in have:
            print(line_of(cell.name, have), flush=True)
    print("all parts done", flush=True)


def verdict_of(parts: dict[str, dict], name: str) -> dict:
    """Per value and null the number of draws under the text and z; `read` by READ_RULE once the main nulls are in."""
    text = parts["text"]
    out: dict = {"above": {}, "z": {}}
    for kind, nulls in parts.items():
        if kind == "text":
            continue
        for key in ("order", *MEASURES):
            out["above"][f"{key} {kind}"] = anchor.homofon.above(text[key], nulls[key])
            out["z"][f"{key} {kind}"] = round(anchor.homofon.z_of(text[key], nulls[key]), 2)
    names = [f"{key} {kind}" for key in MEASURES for kind in main_nulls(name)]
    if all(found in out["above"] for found in names):
        out["read"] = all(out["above"][found] == anchor.DRAWS for found in names)
        out["c_read"] = all(out["above"][f"c {kind}"] == anchor.DRAWS for kind in main_nulls(name))
        out["order_read"] = all(out["above"][f"order {kind}"] == anchor.DRAWS for kind in main_nulls(name))
    elif out["above"].get("c line", anchor.DRAWS) != anchor.DRAWS:
        out["read"] = out["c_read"] = out["order_read"] = False
    if all(f"{key} line" in out["above"] for key in MEASURES):
        out["over_line"] = all(out["above"][f"{key} line"] == anchor.DRAWS for key in MEASURES)
    return out


def line_of(name: str, parts: dict[str, dict]) -> str:
    text = parts["text"]
    found = verdict_of(parts, name)
    words = [name, f"held words {text['held_words']} unread {text['unread']:.3f}"]
    if "back" in text:
        words.append(f"back {text['back']:.2f}")
    for key in ("order", *MEASURES):
        nulls = " ".join(
            f"{kind} {np.median(parts[kind][key]):.3f} over {found['above'][f'{key} {kind}']} z {found['z'][f'{key} {kind}']:+.1f}"
            for kind in parts
            if kind != "text"
        )
        words.append(f"{key} {text[key]:.3f} [{nulls}]")
    for key in ("over_line", "c_read", "read"):
        if key in found:
            words.append(f"{key} {found[key]}")
    return " | ".join(words)


def plant_cells(which: str) -> list[Cell]:
    """
    probe and gate: the base plant in Latin, 12 pages on every axis; 6 and 3 pages on the two plain axes of the free
    anchor; f57r + f66r, 3 and 6 pages on SHORT_FIXED (the given anchor with a near reach). gate adds, on SIDE_AXES
    (set after the probe, before any of these cells is run), 5 % of slips and the three other languages.
    """
    base = [Cell(unit, 12, axis, "latin", True) for axis in anchor.all_axes() for unit in HANDS]
    short = [Cell(unit, pages, axis, "latin", True) for pages in (6, 3) for axis in PLAIN_AXES for unit in HANDS]
    short += [
        Cell(unit, pages, axis, "latin", True) for pages in (2, 3, 6) for axis in SHORT_FIXED for unit in GROUPS[pages]
    ]
    if which == "probe":
        return base + short
    slips = [Cell(unit, 12, axis, "latin", True, 0.05) for axis in SIDE_AXES for unit in HANDS]
    others = [
        Cell(unit, 12, axis, language, True) for language in LANGUAGES[1:] for axis in SIDE_AXES for unit in HANDS
    ]
    return base + short + slips + others


def manuscript_cells(registration: dict) -> list[Cell]:
    out = []
    for entry in registration["manuscript"]:
        axis = anchor.Axis(**entry["axis"])
        out += [Cell(unit, entry["pages"], axis, entry["language"]) for unit in entry["units"]]
    return out


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def register(note: str) -> None:
    """
    The registration before the manuscript: the rule, what the gate passed, the cells to run and the prints of the
    files and of the reading layer.

    Raises:
        ValueError: A registration is already there (a new one is a new file by hand, the old kept as void).
    """
    if REGISTRATION.exists():
        raise ValueError(f"{REGISTRATION} exists: move it aside as void with its reason, then register again")

    plants = stored(OUT / "plant.jsonl")
    judged = {name: verdict_of(parts, name) for name, parts in plants.items() if "text" in parts}
    passed = sorted(name for name, found in judged.items() if found.get("read"))
    c_passed = sorted(name for name, found in judged.items() if found.get("c_read"))
    order_passed = sorted(name for name, found in judged.items() if found.get("order_read"))
    short = {name: parts for name, parts in plants.items() if f" {SHORT_PAGES} pages |" in name and "text" in parts}
    entries = []
    for pages, units in GROUPS.items():
        for axis in anchor.all_axes():
            for language in LANGUAGES:
                names = [Cell(unit, pages, axis, language, True).name for unit in units]
                side = pages == SHORT_PAGES and all(name in order_passed for name in names)
                if all(name in c_passed for name in names) or side:
                    gate = all(name in passed for name in names)
                    entries.append(
                        {
                            "axis": dataclasses.asdict(axis),
                            "language": language,
                            "pages": pages,
                            "units": list(units),
                            "gate_read": gate,
                            "side_order": side,
                        }
                    )

    body = {
        "name": "anchor_shift_reader",
        "origin": "hypothesis of an outside reader, taken up on RemoteFox's word of 7 Dec 2026; not his sentence",
        "question": "Does a stretch of one hand read as a language when every word carries one letter, letter = alphabet[(pos(stem N4) + delta(adjustment)) mod 17], the order of the alphabet unknown, no word dropped?",
        "anchor": "pos(stem) is a searched value per stem (free: the envelope) or GIVEN by the place on the row of ring 2 of f57v (box.sources.wheel.row) of one sign of the stem: tall = its first tall sign, else its first sign on the row; first; last. A stem with no sign of the row: one common searched place (bare common) or unread (bare unread). Rules written before any run of them.",
        "sum": "the three parts of a summed shift are the edit of box.battery.edit_digits (prefix, number of e capped at 3, ending without e)",
        "note": note,
        "split": "pages of the text alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out; a held-out word is read when every parameter of it was seen in learning, else unread (a slip for the battery)",
        "search": dataclasses.asdict(anchor.BUDGET)
        | dataclasses.asdict(anchor.STAGES)
        | {"draws": anchor.DRAWS, "seed": anchor.SEED},
        "nulls": {
            "line": "inner words of every line in a new order, first and last word in place",
            "adjust": "adjustments dealt among the words of the same stem within the page, stems in place",
            "r2_order": "only for an anchor from the wheel: the text as it is, read with the seventeen places of the row in a random order before the sum",
            "all": "whole text in a new order; beside only (Latin cells of the free anchor), no verdict stands on it",
            "same path": "every draw of every null: key searched anew on its learning pages, held-out pages read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out pages (a section per page, a read word one place, an unread word a slip), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": READ_RULE
        + " (`line` and `adjust`); z (decrypt.z_against, in units of the nulls' sigma since ef029ab7, about 1.41 times the z of the results up to I420) is shown beside and decides nothing",
        "beside": C_RULE
        + ": the weaker reading, registered because on the planted texts E passes or fails by one or two draws; never the verdict",
        "verdict": {
            "reads": "a view (axis x language) READ in both hands whose plant the gate READ in both hands (gate_read)",
            "no": "a view with gate_read whose hands are not both READ",
            "undecided": "a view without gate_read: the gate did not read its plant in both hands by the rule. Such a view is run only for the weaker reading beside: `C stands` when C of both hands is above all draws of both nulls, `C does not stand` otherwise; its plant passed that in both hands",
            "views": f"{len(entries)} views (axis x language x length), each needs every unit of its length (both hands; f57r + f66r alone); a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "gate_passed": passed,
        "gate_failed": sorted(name for name, found in judged.items() if "read" in found and not found["read"]),
        "gate_c_passed": c_passed,
        "side_rule": {
            "what": f"only for f57r + f66r ({SHORT_PAGES} pages: the key and the alphabet are searched on f66r, f57r is read), named a SIDE rule: "
            + ORDER_RULE
            + ". It does not go through the battery (on the 87 held-out words of f57r the battery's solver does not read even a plant that is returned whole), so standing by it means `worth a second run`, never `reads`; under the main rule the stretch stays undecided. Run only on the axes whose plant it knows.",
            "plants_known": [name for name in order_passed if name in short],
            "false_pass": false_pass(short),
        },
        "manuscript": entries,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(f"registered {rule.registration_sha(body)}: {len(entries)} views -> {REGISTRATION}")


def false_pass(cells: dict[str, dict[str, dict]]) -> str:
    """
    How often ORDER_RULE passes a text with no order of its own: every draw of every null of the given cells taken
    as the text, against the other draws of its own null and all draws of the other nulls of its cell.
    """
    passed = total = 0
    for name, parts in cells.items():
        nulls = {kind: parts[kind]["order"] for kind in main_nulls(name) if kind in parts}
        for kind, values in nulls.items():
            for at, value in enumerate(values):
                others = [found for k, found in enumerate(values) if k != at]
                rest = [found for other, drawn in nulls.items() if other != kind for found in drawn]
                passed += all(value > found for found in others + rest)
                total += 1
    return f"{passed} of {total} draws"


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


def table(path: Path) -> None:
    for name, parts in stored(path).items():
        if "text" in parts:
            print(line_of(name, parts))


def summary(path: Path) -> None:
    """
    A line per cell: unread share, letters back (plants), C and E with the lowest number of draws under them over
    the main nulls of the cell and the lowest z, and the two rules.
    """
    print("cell | unread | back | C (draws under, lowest z) | E (draws under, lowest z) | C rule | read")
    for name, parts in stored(path).items():
        if "text" not in parts:
            continue
        text, found = parts["text"], verdict_of(parts, name)
        cells = []
        for key in MEASURES:
            have = [kind for kind in main_nulls(name) if f"{key} {kind}" in found["above"]]
            under = min((found["above"][f"{key} {kind}"] for kind in have), default=-1)
            z = min((found["z"][f"{key} {kind}"] for kind in have), default=float("nan"))
            cells.append(f"{text[key]:.3f} ({under}, {z:+.1f})")
        back = f"{text['back']:.2f}" if "back" in text else "-"
        rules = f"{found.get('c_read', '?')} | {found.get('read', '?')}"
        print(f"{name} | {text['unread']:.3f} | {back} | {cells[0]} | {cells[1]} | {rules}")


def profiles(path: Path) -> None:
    """How far every plant is from the manuscript it is written on."""
    keys = ("classes", "class_bits", "stem_bits", "adjustment_bits", "same_class", "same_stem", "unread")
    for name, parts in stored(path).items():
        text = parts.get("text", {})
        if "profile_manuscript" not in text:
            continue
        pairs = " ".join(f"{key} {text['profile_manuscript'][key]} / {text['profile'][key]}" for key in keys)
        print(f"{name}: manuscript / plant: {pairs} | {text['plant']}")


def verdict() -> None:
    """The verdict by the registration, view by view."""
    registration = registered()
    rows = stored(OUT / "manuscript.jsonl")
    print(
        f"registration {rule.registration_sha(registration)}; {len(registration['manuscript'])} views; rule: {registration['read']}"
    )
    reads = stands = 0
    for entry in registration["manuscript"]:
        axis = anchor.Axis(**entry["axis"])
        words = []
        both = c_both = order_both = True
        for unit in entry["units"]:
            cell = Cell(unit, entry["pages"], axis, entry["language"])
            parts = rows.get(cell.name, {})
            found = verdict_of(parts, cell.name) if "text" in parts else {}
            if "read" not in found:
                words.append(f"{unit}: not run")
                both = c_both = order_both = False
                continue
            both &= found["read"]
            c_both &= found["c_read"]
            order_both &= found["order_read"]
            cells = " ".join(
                f"{name} over {found['above'][name]} z {found['z'][name]:+.1f}"
                for name in found["above"]
                if not name.startswith("order") and not name.endswith("all")
            )
            words.append(f"{unit}: READ {found['read']} unread {parts['text']['unread']:.3f} [{cells}]")
        if entry["gate_read"]:
            said = "reads" if both else "no"
            reads += both
        else:
            said = "undecided (gate)"
        stands += c_both
        beside = "C stands" if c_both else "C does not stand"
        if entry.get("side_order"):
            beside += "; side rule: `order` " + ("stands" if order_both else "does not stand")
        print(
            f"{entry['pages']:>2} pages | {str(axis):<40}{entry['language']:<8} {said}; {beside} | " + " | ".join(words)
        )
    gated = sum(entry["gate_read"] for entry in registration["manuscript"])
    print(
        f"views that read: {reads} of {gated} the gate read; beside, C stands in {stands} of {len(registration['manuscript'])} views"
    )
    print("\nwhat the frequencies of the classes give without order (null `all`, median of its draws):")
    for name, parts in rows.items():
        if "all" in parts and "line" in parts and "text" in parts:
            text = parts["text"]
            print(
                f"  {name}: C text {text['c']:.3f} all {np.median(parts['all']['c']):.3f} line {np.median(parts['line']['c']):.3f}"
                f" | E text {text['e']:.3f} all {np.median(parts['all']['e']):.3f} line {np.median(parts['line']['e']):.3f}"
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("plant", "register", "manuscript", "table", "summary", "profiles", "verdict"))
    parser.add_argument("--set", choices=("probe", "gate"), default="probe")
    parser.add_argument("--units", nargs="*", default=list(HANDS))
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--note", default="")
    parser.add_argument("--file", default="plant")
    args = parser.parse_args()
    if args.what == "plant":
        print(sources.banner(sources.pages(language="B")))
        cells = [cell for cell in plant_cells(args.set) if cell.unit in args.units]
        run(cells, OUT / "plant.jsonl", args.set, args.minutes)
    elif args.what == "register":
        register(args.note)
    elif args.what == "manuscript":
        cells = [cell for cell in manuscript_cells(registered()) if cell.unit in args.units]
        print(sources.banner(sources.pages(language="B")))
        began = time.monotonic()
        run([cell for cell in cells if cell.language == "latin"], OUT / "manuscript.jsonl", "manuscript", args.minutes)
        left = args.minutes - (time.monotonic() - began) / 60
        if left > 0:
            run([cell for cell in cells if cell.language != "latin"], OUT / "manuscript.jsonl", "manuscript", left)
    elif args.what == "verdict":
        verdict()
    elif args.what == "summary":
        summary(OUT / f"{args.file}.jsonl")
    elif args.what == "profiles":
        profiles(OUT / f"{args.file}.jsonl")
    else:
        table(OUT / f"{args.file}.jsonl")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
