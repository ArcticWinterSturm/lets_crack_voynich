"""
The reader with a setting per section (section_common.py) on planted texts and on the manuscript, cell by cell.

Question  does a stretch of one hand read as a language when a word carries one letter at the place (pos(stem) +
          delta(adjustment)) mod 17 of the row and the meaning of the adjustment is governed by a setting of the
          section (a shift of the row, one of a few tables of delta), searched, given by the inserted `o` of the
          section, or read from the first word of the section (the word of the margin on f66r)?
Measure   the battery's C (Latin bits per letter after its solver) and E (share of letters inside Latin forms) of the
          held-out sections; beside: the reader's own `order`, the share of unread words, and what settings the
          sections got (how many distinct, whether neighbouring sections share one more often than drawn ones).
Null      `line`, `adjust`, `r2_order`, `sections` and, where a sign of the section is read, `signs`
          (section_common, Nulls); DRAWS draws each, every draw with its own search and its own run of the solver.
Control   plant: Latin written by the same rule with the settings switched (section_common, Plant). `probe` reads the
          text of every plant cell only (does the reader find the planted key and settings at all: letters back,
          settings hit); `gate` runs every null on the cells whose plant came back (FOUND of the letters). Crossed
          plants: one written with one key read with a setting per section, and the reverse. A text is READ when C
          and E both stand above every one of the DRAWS draws of every null of its cell (READ_RULE); z is beside.
          The manuscript is run after `register`, on the views whose plant the gate READ in every unit.
          Beside, registered before the manuscript: THE CUT CARRIES when C of the text stands at least CUT_GAP bits
          above the median C of the draws of `sections`. A plant written with ONE key is read whole by the readers
          with a setting per section and its `sections` draws come out within 0.015 bits of it, yet a hair under
          (the turn leaves a seam), so the rank against `sections` alone passed 1 of 4 such plants; the plants with
          switched settings that the gate READ stand 0.17 bits and more above that median.
Merged    nothing (section_common, Merged).

Rows are appended to the .jsonl, one per text and one per null of a cell; what is there is skipped; --minutes stops.
Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva:../workbench/b0/2026-12-07_usek"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py plant --set probe
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py plant --set gate
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py register --note '...'
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py manuscript
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py summary --file plant
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py verdict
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
import section_common as section
from box import sources
from box.control import rule
from box.control import streams
from box.battery import additive_key

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-07_section_setting_reader"
REGISTRATION = OUT / "registration.json"
HANDS = ("hand 2", "hand 3")
SPECIAL = "special"
MEASURES = ("c", "e")
FOUND = 0.5
CUT_GAP = 0.1
READ_RULE = f"C and E above all {section.DRAWS} draws of each of the nulls of the cell"
LATIN_SHOWN = 500
TALL = anchor.Axis("sum", "near", False, "tall")
WHOLE = anchor.Axis("whole", "near", False, "tall")
NARROW = (anchor.Axis("sum", "near", False, "first"), anchor.Axis("sum", "near", False, "last"))
NONE = section.Setting()
SHIFT = section.Setting("shift")
REGIME2 = section.Setting("regime", modes=2)
SIGN_CHAR = section.Setting("sign_shift", sign="char")
O_ANY = section.Setting("o_regime", sign="any")
PARAGRAPH = (
    SHIFT,
    REGIME2,
    section.Setting("regime", modes=3),
    section.Setting("regime", modes=4),
    section.Setting("o_regime", sign="half"),
    O_ANY,
    SIGN_CHAR,
    section.Setting("sign_shift", sign="anchor"),
    section.Setting("sign_place"),
    section.Setting("sign_regime"),
)
OTHER_GRAINS = (
    section.Setting("shift", "line"),
    section.Setting("shift", "page"),
    section.Setting("regime", "line", 2),
    section.Setting("regime", "page", 2),
)
FILES = (
    "workbench/b0/2026-12-07_usek/section_common.py",
    "workbench/b0/2026-12-07_usek/section_run.py",
    "workbench/b0/2026-12-07_kotva/anchor_common.py",
    "workbench/b0/2026-12-05_homofon/homofon_common.py",
    "workbench/b0/2026-12-04_kmen/stem_common.py",
    "scripts/box/battery/section_key.py",
    "scripts/box/battery/additive_key.py",
    "scripts/box/battery/edit_digits.py",
    "scripts/box/battery/additive_key_native.c",
    "scripts/box/battery/many_to_one.py",
    "scripts/box/battery/many_to_one_native.c",
    "scripts/box/battery/decrypt.py",
    "scripts/box/control/section_nulls.py",
    "scripts/box/control/line_nulls.py",
    "scripts/box/control/dealt_values.py",
    "scripts/box/plaintext/folded17.py",
)


@dataclasses.dataclass(frozen=True)
class Cell:
    unit: str
    pages: int
    axis: anchor.Axis
    setting: section.Setting
    language: str = "latin"
    plant: bool = False
    planted: section.Setting | None = None
    errors: float = 0.0
    seed: int = 1

    @property
    def written(self) -> section.Setting:
        """The setting the plant is written under: the reader's own unless the cell crosses them."""
        return self.setting if self.planted is None else self.planted

    @property
    def grain(self) -> str:
        return self.written.grain if self.setting.kind == "none" else self.setting.grain

    @property
    def name(self) -> str:
        crossed = "" if self.planted is None else f" written {self.planted}"
        what = f"plant{crossed} errors {self.errors} seed {self.seed}" if self.plant else "manuscript"
        return f"{self.unit} {self.pages} pages | {self.axis} | {self.setting} | {self.language} | {what}"

    @classmethod
    def of(cls, fields: dict) -> Cell:
        planted = fields.get("planted")
        return cls(
            **fields
            | {
                "axis": anchor.Axis(**fields["axis"]),
                "setting": section.Setting(**fields["setting"]),
                "planted": None if planted is None else section.Setting(**planted),
            }
        )


def nulls_of(cell: Cell) -> tuple[str, ...]:
    """The nulls the rule of a cell stands on (module, Null)."""
    cut = () if cell.setting.kind == "none" else ("sections",)
    return "line", "adjust", "r2_order", *cut, *(("signs",) if cell.setting.kind in section.SIGNED else ())


def text_of(cell: Cell) -> tuple[section.Cut, section.Plant | None]:
    shape = section.manuscript(cell.unit, cell.pages, cell.grain)
    if not cell.plant:
        return shape, None
    plant = section.planted(shape, cell.axis, cell.written, cell.language, cell.errors, cell.seed)
    return plant.cut, plant


def text_row(cell: Cell) -> dict:
    """The text of a cell read and put through the battery."""
    cut, plant = text_of(cell)
    model = section.latin_model(cell.language)
    found = section.read(cut, cell.axis, cell.setting, model, streams.np_rng(section.SEED, cell.name, "text"))
    judged = anchor.judged(found)
    row: dict = {
        "words": len(cut.text.labels()),
        "sections": len(cut.sections),
        "parameters": found.parameters,
        "learned_letters": found.learned_letters,
        "held_words": int(sum(len(run) for run in found.letters)),
        "held_letters": judged.letters,
        "unread": round(found.unread, 4),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
        "c": round(judged.c, 4),
        "e": round(judged.e, 4),
        "latin": judged.latin[:LATIN_SHOWN],
        "together": section.held_together(found.state, cut, cell.setting),
        "settings": " ".join(map(str, section.setting_of(found.state, cell.setting))),
        "profile": anchor.profile(cut.text, cell.axis),
    }
    if plant is not None:
        shape = section.manuscript(cell.unit, cell.pages, cell.grain)
        row["back"] = round(section.letters_back(found, plant.truth), 3)
        if cell.planted is None and cell.setting.kind != "none":
            learned, held = section.settings_hit(found.state, plant.state, cut, cell.setting)
            row["hit_learning"], row["hit_held"] = round(learned, 3), round(held, 3)
        row["profile_manuscript"] = anchor.profile(shape.text, cell.axis)
        row["plant"] = {key: round(value, 3) for key, value in dataclasses.asdict(plant.knobs).items()} | {
            "balance": round(plant.balance, 4)
        }
    return row


def null_row(cell: Cell, kind: str, tick: Callable[[], None] | None = None) -> dict:
    """DRAWS draws of one null of a cell, each searched anew and put through the battery; `tick` after every draw."""
    cut, _ = text_of(cell)
    model = section.latin_model(cell.language)
    values: dict[str, list[float]] = {"order": [], "c": [], "e": [], "unread": [], "same_next": [], "distinct": []}
    for draw in range(section.DRAWS):
        drawn = streams.np_rng(section.SEED, cell.name, kind, draw)
        search = streams.np_rng(section.SEED, cell.name, kind, draw, "search")
        if kind == "r2_order":
            order = drawn.permutation(additive_key.LETTERS)
            found = section.read(cut, cell.axis, cell.setting, model, search, order=order)
        else:
            null = section.null_cut(cut, kind, cell.grain, drawn)
            found = section.read(null, cell.axis, cell.setting, model, search)
        judged = anchor.judged(found)
        together = section.held_together(found.state, cut, cell.setting)
        values["order"].append(round(found.order, 4))
        values["c"].append(round(judged.c, 4))
        values["e"].append(round(judged.e, 4))
        values["unread"].append(round(found.unread, 4))
        values["same_next"].append(together["same_next"])
        values["distinct"].append(together["distinct"])
        if tick is not None:
            tick()
    return values


def part_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """One row of the file: the text of a cell or one of its nulls, with its name and the time it took."""
    began = time.monotonic()
    row = text_row(cell) if part == "text" else null_row(cell, part, tick)
    return {"cell": cell.name, "part": part} | row | {"seconds": round(time.monotonic() - began, 1)}


def stored(path: Path) -> dict[str, dict[str, dict]]:
    """Per cell its rows by part (`text` or the name of a null)."""
    out: dict[str, dict[str, dict]] = {}
    if path.exists():
        for row in map(json.loads, path.read_text().splitlines()):
            out.setdefault(row["cell"], {})[row["part"]] = row
    return out


def worth_running(cell: Cell, part: str, have: dict[str, dict]) -> bool:
    """False for a null of a plant whose text did not come back (under FOUND of the letters): it cannot be READ."""
    if not cell.plant or part == "text":
        return True
    return "text" in have and have["text"]["back"] >= FOUND


def parts_of(cell: Cell, mode: str) -> tuple[str, ...]:
    return ("text",) if mode == "probe" else ("text", *nulls_of(cell))


def run(cells: list[Cell], path: Path, mode: str, minutes: float) -> None:
    """The parts of the cells that are not in the file yet, appended one by one."""
    OUT.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    print(f"{len(cells)} cells", flush=True)
    for cell in cells:
        for part in parts_of(cell, mode):
            if time.monotonic() - started > minutes * 60:
                print("out of time, run again to go on", flush=True)
                return
            have = stored(path).get(cell.name, {})
            if part in have or not worth_running(cell, part, have):
                continue
            row = part_row(cell, part)
            with path.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(line_of(cell.name, stored(path)[cell.name]), flush=True)
    print("all parts done", flush=True)


def verdict_of(parts: dict[str, dict], cell: Cell) -> dict:
    """Per value and null the number of draws under the text and z; `read` by READ_RULE once every null is in."""
    text = parts["text"]
    out: dict = {"above": {}, "z": {}}
    for kind, nulls in parts.items():
        if kind == "text":
            continue
        for key in ("order", *MEASURES):
            out["above"][f"{key} {kind}"] = anchor.homofon.above(text[key], nulls[key])
            out["z"][f"{key} {kind}"] = round(anchor.homofon.z_of(text[key], nulls[key]), 2)
    names = [f"{key} {kind}" for key in MEASURES for kind in nulls_of(cell)]
    if all(found in out["above"] for found in names):
        out["read"] = all(out["above"][found] == section.DRAWS for found in names)
    elif cell.plant and text.get("back", 1.0) < FOUND:
        out["read"] = False
    if "sections" in parts:
        out["cut_gap"] = round(text["c"] - float(np.median(parts["sections"]["c"])), 3)
    return out


def line_of(name: str, parts: dict[str, dict]) -> str:
    text = parts["text"]
    words = [name, f"held {text['held_words']} unread {text['unread']:.3f}"]
    if "back" in text:
        hit = f" settings {text['hit_learning']:.2f}/{text['hit_held']:.2f}" if "hit_held" in text else ""
        words.append(f"back {text['back']:.2f}{hit}")
    together = text["together"]
    words.append(f"distinct {together['distinct']} next {together['same_next']} chance {together['by_chance']}")
    for key in ("order", *MEASURES):
        nulls = " ".join(
            f"{kind} {np.median(found[key]):.3f} over {anchor.homofon.above(text[key], found[key])}"
            f" z {anchor.homofon.z_of(text[key], found[key]):+.1f}"
            for kind, found in parts.items()
            if kind != "text"
        )
        words.append(f"{key} {text[key]:.3f} [{nulls}]")
    return " | ".join(words)


def units_of(setting: section.Setting) -> tuple[str, ...]:
    """The hands a setting is run on: `o_regime` not on hand 2, whose twelve pages have no inserted `o` at all."""
    return ("hand 3",) if setting.kind == "o_regime" else HANDS


def plant_cells() -> list[Cell]:
    """
    Every plant cell (module, Control): the main axis (summed near delta, anchor `tall`) on 12 pages with every
    setting; the whole near delta and the anchors `first` and `last` on a narrower choice; 6 and 3 pages; the unit
    `special`; the crossed plants; 5 % of local slips.
    """

    def cells(settings, axis=TALL, pages=12, **more) -> list[Cell]:
        return [
            Cell(unit, pages, axis, setting, plant=True, **more) for setting in settings for unit in units_of(setting)
        ]

    out = cells((*PARAGRAPH, *OTHER_GRAINS))
    out += cells((SHIFT, REGIME2, SIGN_CHAR, O_ANY), WHOLE)
    for axis in NARROW:
        out += cells((SHIFT, REGIME2), axis)
    for pages in (6, 3):
        out += cells((SHIFT, REGIME2, SIGN_CHAR), pages=pages)
    out += [Cell(SPECIAL, 3, TALL, setting, plant=True) for setting in PARAGRAPH]
    out += [Cell(unit, 12, TALL, setting, plant=True, planted=NONE) for setting in (SHIFT, REGIME2) for unit in HANDS]
    out += [Cell(unit, 12, TALL, NONE, plant=True, planted=setting) for setting in (SHIFT, REGIME2) for unit in HANDS]
    out += cells((SHIFT, REGIME2), errors=0.05)
    return out


def views() -> list[tuple[int, anchor.Axis, section.Setting, tuple[str, ...]]]:
    """The views of the manuscript: a length, an axis and a setting, each with the units it needs."""
    out = []
    for cell in plant_cells():
        if cell.planted is not None or cell.errors:
            continue
        units = (SPECIAL,) if cell.unit == SPECIAL else units_of(cell.setting)
        view = (cell.pages, cell.axis, cell.setting, units)
        if view not in out:
            out.append(view)
    return out


def manuscript_cells(registration: dict) -> list[Cell]:
    out = []
    for entry in registration["manuscript"]:
        axis, setting = anchor.Axis(**entry["axis"]), section.Setting(**entry["setting"])
        out += [Cell(unit, entry["pages"], axis, setting) for unit in entry["units"]]
    return out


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
    cells = {cell.name: cell for cell in plant_cells()}
    judged = {name: verdict_of(parts, cells[name]) for name, parts in plants.items() if name in cells}
    entries, undecided = [], []
    for pages, axis, setting, units in views():
        names = [Cell(unit, pages, axis, setting, plant=True).name for unit in units]
        entry = {
            "pages": pages,
            "axis": dataclasses.asdict(axis),
            "setting": dataclasses.asdict(setting),
            "units": list(units),
        }
        if all(judged.get(name, {}).get("read") for name in names):
            entries.append(entry)
        else:
            undecided.append(entry | {"plants": {name: judged.get(name, {}).get("read") for name in names}})

    body = {
        "name": "section_setting_reader",
        "origin": "hypothesis of an outside reader of 4 Dec 2026 (the meaning of the adjustment is not constant, a setting of the section governs it), taken up on RemoteFox's word of 7 Dec 2026; not his sentence",
        "question": "Does a stretch of one hand read as a language when a word carries one letter at the place (pos(stem N4) + delta(adjustment)) mod 17, pos given by the row of ring 2 of f57v, and a setting of the section (a shift of the row, or one of a few tables of delta) is searched, given by the inserted o of the section, or read from its first word?",
        "settings": section.__doc__.split("Setting   ")[1].split("Key       ")[0],
        "o_rule": "a word has the sign when it ends on `e d y` (no o) or `e o d y` (with o); `half`: the section has a word with the o and at least half of its words with the sign have it; `any`: at least one word has it. Written before any run. Hand 2 (f75r to f80v) has no word with the o, the rule gives one table there, so `o_regime` is run on hand 3 and on the unit `special` only",
        "split": "hands: pages alternately, 1st, 3rd, ... learning, 2nd, 4th, ... held out. Unit `special` (f66r, f57r, f88v; hands and languages as box.sources has them): SECTIONS alternately over the three pages (the fifteen blocks of f66r, then the paragraphs of f57r and f88v), 1st, 3rd, ... learning",
        "held_out": "the setting of a held-out section is found from the section itself with the key frozen (shift, regime), looked up by its sign (sign_shift; an unseen sign = unread), or given; never taken from the plant or from the learning part",
        "note": note,
        "search": dataclasses.asdict(anchor.BUDGET)
        | dataclasses.asdict(anchor.STAGES)
        | {
            "draws": section.DRAWS,
            "seed": section.SEED,
            "rounds": section.ROUNDS,
            "mode_starts": section.MODE_STARTS,
            "profile_starts": section.PROFILE_STARTS,
            "cluster_starts": section.CLUSTER_STARTS,
            "cluster_tries": section.CLUSTER_TRIES,
        },
        "nulls": {
            "line": "inner words of every line in a new order, first and last word in place",
            "adjust": "adjustments dealt among the words of the same stem within the page, stems in place",
            "r2_order": "the text as it is, read with the seventeen places of the row in a random order before the sum",
            "sections": "the words of every page turned along its sections by a number of words that leaves the sections least like they were (box.control.section_nulls.turned; of the whole text when the sections are pages): sizes and places of the sections kept, order of the words kept, gone is which words stand in which section. The only null that says whether the cut into sections carries",
            "signs": "kinds that read a sign of the section: the signs (first word or word of the margin, the counts of the o) dealt among the sections, the words in place",
            "same path": "every draw of every null: key and settings searched anew on its learning part, held-out sections settled and read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out runs of sections (a read word one place, an unread word a slip), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": READ_RULE + "; z (decrypt.z_against, in units of the nulls' sigma) is shown beside and decides nothing",
        "cut": f"beside the rule, written before the manuscript: THE CUT CARRIES in a cell when C of the text is at least {CUT_GAP} bits above the median C of the draws of `sections`. On the planted texts: written with one key and read with a setting per section 0.005 to 0.015 bits (and READ_RULE passed 1 of the 4, by a hair over every draw); written with switched settings and READ by the gate 0.17 bits and more. A view that is READ without the cut carrying in every unit reads as a one-key text would: it says nothing for a setting of the section",
        "verdict": {
            "reads": "a view (length x axis x setting) READ in every unit it needs (both hands; hand 3 alone for o_regime; the unit special alone); `with the cut` when the cut carries in every unit as well",
            "no": "a registered view not READ in every unit",
            "undecided": "a view left out of `manuscript` here: its plant was not found by the reader or not READ by the gate in every unit; it is not run on the manuscript",
            "views": f"{len(entries)} views run; a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "manuscript": entries,
        "undecided": undecided,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(
        f"registered {rule.registration_sha(body)}: {len(entries)} views, {len(undecided)} undecided -> {REGISTRATION}"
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


def summary(path: Path, cells: list[Cell]) -> None:
    """A line per cell: letters back and settings hit (plants), C and E with the fewest draws under them, the rule."""
    print(
        "cell | unread | back, settings learning/held | distinct, same next / by chance (nulls' median) | C | E | read"
    )
    have = stored(path)
    for cell in cells:
        parts = have.get(cell.name, {})
        if "text" not in parts:
            continue
        text, found = parts["text"], verdict_of(parts, cell)
        values = []
        for key in MEASURES:
            mine = [kind for kind in nulls_of(cell) if f"{key} {kind}" in found["above"]]
            under = min((found["above"][f"{key} {kind}"] for kind in mine), default=-1)
            z = min((found["z"][f"{key} {kind}"] for kind in mine), default=float("nan"))
            weakest = min(mine, key=lambda kind: found["above"][f"{key} {kind}"], default="-")
            values.append(f"{text[key]:.3f} ({under} {weakest}, z {z:+.1f})")
        back = "-"
        if "back" in text:
            back = f"{text['back']:.2f}"
            if "hit_held" in text:
                back += f", {text['hit_learning']:.2f}/{text['hit_held']:.2f}"
        together = text["together"]
        beside = [float(np.nanmedian(parts[kind]["same_next"])) for kind in ("sections", "line") if kind in parts]
        nulls = "/".join(f"{value:.2f}" for value in beside) or "-"
        kept = f"{together['distinct']}, {together['same_next']} / {together['by_chance']} ({nulls})"
        print(
            f"{cell.name} | {text['unread']:.3f} | {back} | {kept} | {values[0]} | {values[1]} | {found.get('read', '?')}"
        )


def profiles(path: Path) -> None:
    """How far every plant is from the manuscript it is written on."""
    keys = ("classes", "class_bits", "stem_bits", "adjustment_bits", "same_class", "same_stem")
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
    print(f"registration {rule.registration_sha(registration)}; rule: {registration['read']}")
    reads = 0
    for entry in registration["manuscript"]:
        axis, setting = anchor.Axis(**entry["axis"]), section.Setting(**entry["setting"])
        words, every, cut = [], True, True
        for unit in entry["units"]:
            cell = Cell(unit, entry["pages"], axis, setting)
            parts = rows.get(cell.name, {})
            found = verdict_of(parts, cell) if "text" in parts else {}
            if "read" not in found:
                words.append(f"{unit}: not run")
                every = False
                continue
            every &= found["read"]
            cut &= found.get("cut_gap", 0.0) >= CUT_GAP
            cells = " ".join(
                f"{name} over {found['above'][name]} z {found['z'][name]:+.1f}"
                for name in found["above"]
                if not name.startswith("order")
            )
            together = parts["text"]["together"]
            kept = f"settings {together['distinct']} next {together['same_next']} chance {together['by_chance']}"
            kept += f" cut gap {found.get('cut_gap', float('nan')):+.3f}"
            words.append(f"{unit}: READ {found['read']} unread {parts['text']['unread']:.3f} {kept} [{cells}]")
        reads += every
        said = ("reads with the cut" if cut else "reads, the cut does not carry") if every else "no"
        print(f"{entry['pages']:>2} pages | {str(axis):<34} | {str(setting):<30} {said} | " + " | ".join(words))
    print(
        f"views that read: {reads} of {len(registration['manuscript'])}; undecided (not run): {len(registration['undecided'])}"
    )
    for entry in registration["undecided"]:
        axis, setting = anchor.Axis(**entry["axis"]), section.Setting(**entry["setting"])
        print(f"  undecided: {entry['pages']} pages | {axis} | {setting} | {', '.join(entry['units'])}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("plant", "register", "manuscript", "summary", "profiles", "verdict"))
    parser.add_argument("--set", choices=("probe", "gate"), default="probe")
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--note", default="")
    parser.add_argument("--file", default="plant")
    args = parser.parse_args()
    if args.what == "plant":
        print(sources.banner(sources.pages(language="B")))
        run(plant_cells(), OUT / "plant.jsonl", args.set, args.minutes)
    elif args.what == "register":
        register(args.note)
    elif args.what == "manuscript":
        print(sources.banner(sources.pages(language="B")))
        run(manuscript_cells(registered()), OUT / "manuscript.jsonl", "manuscript", args.minutes)
    elif args.what == "verdict":
        verdict()
    elif args.what == "summary":
        cells = plant_cells() if args.file == "plant" else manuscript_cells(registered())
        summary(OUT / f"{args.file}.jsonl", cells)
    else:
        profiles(OUT / f"{args.file}.jsonl")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
