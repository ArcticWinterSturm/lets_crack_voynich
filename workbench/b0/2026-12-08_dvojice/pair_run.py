"""
The readers of pair_common.py (two letters per word: family A, two free maps; family B, anchor and shift) on planted
texts and on the manuscript, cell by cell.

Question  does a stretch of one hand read as a language when every word carries two letters of one alphabet of
          seventeen, the first by its stem and the second by its adjustment, read as one interleaved stream?
Measure   the battery's C (Latin bits per letter after its solver) and E (share of letters inside Latin forms) of the
          held-out pages read with the key searched on the learning pages; beside, the reader's own `order`, the
          share of held-out letters left unread and the share of words the split does not decompose.
Null      `line`, `adjust`, `halves` and for family B `r2_order` (pair_common, Nulls); DRAWS draws each, every draw
          searched anew and put through the same battery. z = decrypt.z_against, beside only.
Control   plant: Latin written by the same rule on the shape of the manuscript with its own words (pair_common,
          Plant). First the probe of power (the text and the null `line`): a cell whose plant does not stand above
          every draw of `line` in C and in E is UNDECIDED and goes no further. Then the gate (every null of the
          axis). A text is READ when C and E both stand above every one of the DRAWS draws of every null of its
          axis (READ_RULE). A plant that is READ is searched once more from a second seed (`search 2`, text and
          nulls); a view passes when every unit of its length is READ under both. The manuscript is run only after
          `register`, once, on the views that passed, under both seeds.
          Cross check of the blind spot: (a) a plant written with ONE letter per word (K, anchor and shift) read by
          the readers of two letters, (b) a plant of two letters per word read by the readers of one letter (S: the
          stem alone, E: the adjustment alone, K: anchor and shift), each against `line`. Beside: plants with 5 %
          of local slips.
Merged    what pair_common says (the split, `cut`, `merge`).

Rows are appended to the .jsonl, one per text and one per null of a cell; what is there is skipped; --minutes stops.
Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_run.py entropy
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_run.py plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_run.py register --note '...'
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_run.py manuscript
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_run.py summary --file plant
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_run.py verdict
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
import spoj_common as spoj
from box import sources
from box.battery import decrypt
from box.control import rule
from box.control import streams
from box.plaintext import folded17

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-08_two_letters_per_word"
REGISTRATION = OUT / "registration.json"
HANDS = ("hand 2", "hand 3")
GROUPS = (
    ("12 pages", 12, HANDS),
    ("6 pages", 6, HANDS),
    ("3 pages", 3, HANDS),
    ("f66r+f57r", 2, ("f66r+f57r",)),
    ("f66r+f57r+f88v", 3, ("f66r+f57r+f88v",)),
)
MEASURES = ("c", "e")
SEARCHES = (1, 2)
READ_RULE = f"C and E above all {pair.DRAWS} draws of each of the nulls of the axis"
SLIPS = 0.05
LATIN_SHOWN = 700
WRITER_A = pair.Axis("A", "stem", "12")
WRITER_K = pair.Axis("K", rule="tall")
FILES = (
    "workbench/b0/2026-12-08_dvojice/pair_common.py",
    "workbench/b0/2026-12-08_dvojice/pair_run.py",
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
    """A text read by an axis: the manuscript (no writer) or a plant written by the rule of `writer`."""

    unit: str
    pages: int
    axis: pair.Axis
    writer: pair.Axis | None = None
    errors: float = 0.0
    seed: int = 1
    search: int = 1
    language: str = "latin"

    @property
    def name(self) -> str:
        what = "manuscript"
        if self.writer is not None:
            what = f"plant by {self.writer} errors {self.errors} seed {self.seed}"
        return f"{self.unit} {self.pages} pages | {self.axis} | {self.language} | {what} | search {self.search}"

    @property
    def crossed(self) -> bool:
        return self.writer is not None and self.writer != self.axis


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "what", choices=("entropy", "plant", "register", "manuscript", "table", "summary", "profiles", "verdict")
    )
    parser.add_argument("--minutes", type=float, default=25.0)
    parser.add_argument("--note", default="")
    parser.add_argument("--file", default="plant")
    parser.add_argument("--only", default="", help="run only the cells whose name holds this text")
    args = parser.parse_args()
    if args.what == "entropy":
        print(sources.banner(sources.pages(language="B")))
        entropies()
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
    elif args.what == "summary":
        summary(OUT / f"{args.file}.jsonl")
    elif args.what == "profiles":
        profiles(OUT / f"{args.file}.jsonl")
    else:
        table(OUT / f"{args.file}.jsonl")


def axes_a() -> list[pair.Axis]:
    return [
        pair.Axis("A", split, order, merge=merge, cut=cut)
        for split in pair.SPLITS
        for order in pair.ORDERS
        for merge in (False, True)
        for cut in (False, True)
    ]


def axes_b() -> list[pair.Axis]:
    """Family B: every rule of the anchor, order and `merge`; `cut` on the rule tall."""
    out = [
        pair.Axis("B", "stem", order, rule, merge)
        for rule in ("tall", "first", "last")
        for order in pair.ORDERS
        for merge in (False, True)
    ]
    return out + [pair.Axis("B", "stem", order, "tall", cut=True) for order in pair.ORDERS]


def short_axes() -> list[pair.Axis]:
    """The axes run on the short stretches and with slips: every split of family A, both orders of the split by the stem, and the rule tall of family B."""
    out = [pair.Axis("A", split, "12") for split in pair.SPLITS]
    return out + [pair.Axis("A", "stem", "21"), pair.Axis("B", "stem", "12", "tall")]


def view_axes() -> list[tuple[str, int, tuple[str, ...], pair.Axis]]:
    """Every view: a length (GROUPS) and an axis that is run on it."""
    out = []
    for label, pages, units in GROUPS:
        axes = axes_a() + axes_b() if label == "12 pages" else short_axes()
        out += [(label, pages, units, axis) for axis in axes]
    return out


def plant_cells() -> list[Cell]:
    """
    The plants of every view; on the short axes, 12 pages with SLIPS of local slips; the cross check (module); and
    the second search of every plant the file says is READ.
    """
    base = [Cell(unit, pages, axis, axis) for _, pages, units, axis in view_axes() for unit in units]
    slips = [Cell(unit, 12, axis, axis, SLIPS) for axis in short_axes() for unit in HANDS]
    one_by_two = [
        Cell(unit, 12, axis, WRITER_K) for axis in (WRITER_A, pair.Axis("B", "stem", "12", "tall")) for unit in HANDS
    ]
    two_by_one = [
        Cell(unit, 12, axis, WRITER_A)
        for axis in (pair.Axis("S"), pair.Axis("E"), pair.Axis("K", rule="tall"))
        for unit in HANDS
    ]
    have = stored(OUT / "plant.jsonl")
    again = [
        dataclasses.replace(cell, search=2)
        for cell in base
        if verdict_of(have.get(cell.name, {}), cell.name).get("read")
    ]
    return base + slips + one_by_two + two_by_one + again


def manuscript_cells(registration: dict) -> list[Cell]:
    out = []
    for entry in registration["manuscript"]:
        axis = pair.Axis(**entry["axis"])
        out += [Cell(unit, entry["pages"], axis, search=search) for unit in entry["units"] for search in SEARCHES]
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
    return "text", *(("line",) if cell.crossed else pair.NULLS[cell.axis.family])


def worth_running(cell: Cell, part: str, have: dict[str, dict]) -> bool:
    """
    The probe of power: for a plant a null after `line` is run only when its C and E stand above every draw of
    `line` (one that does not is undecided whatever the other nulls say).
    """
    if cell.writer is None or part in ("text", "line"):
        return True
    if "text" not in have or "line" not in have:
        return False
    return all(above(have["text"][key], have["line"][key]) == pair.DRAWS for key in MEASURES)


def part_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """One row of the file: the text of a cell or one of its nulls, with its name and the time it took."""
    began = time.monotonic()
    row = text_row(cell) if part == "text" else null_row(cell, part, tick)
    return {"cell": cell.name, "part": part} | row | {"seconds": round(time.monotonic() - began, 1)}


def text_row(cell: Cell) -> dict:
    """The text of a cell read and put through the battery."""
    text, plant = text_of(cell)
    found = pair.read(text, cell.axis, model_of(cell), streams.np_rng(pair.SEED, cell.name, "text"))
    judged = spoj.judged(found)
    row: dict = {
        "words": len(text),
        "held_letters": judged.letters,
        "learned_letters": found.learned_letters,
        "unread": round(found.unread, 4),
        "undecomposed": round(found.undecomposed, 4),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
        "c": round(judged.c, 4),
        "e": round(judged.e, 4),
        "latin": judged.latin[:LATIN_SHOWN],
        "profile": pair.profile(text),
    }
    if plant is not None:
        row["back"] = round(pair.letters_back(found, plant.truth), 3)
        shape = pair.manuscript(cell.unit, cell.pages, cell.axis.cut, cell.axis.merge)
        row["profile_manuscript"] = pair.profile(pair.halved(shape, cell.axis.split))
        row["plant"] = {key: round(value, 3) for key, value in dataclasses.asdict(plant.knobs).items()} | {
            "balance": round(plant.balance, 4),
            "skipped": round(plant.skipped, 4),
        }
    return row


def null_row(cell: Cell, kind: str, tick: Callable[[], None] | None = None) -> dict:
    """DRAWS draws of one null of a cell, each searched anew and put through the battery; `tick` after every draw."""
    text, _ = text_of(cell)
    model = model_of(cell)
    values: dict[str, list[float]] = {"order": [], "c": [], "e": [], "unread": []}
    for draw in range(pair.DRAWS):
        drawn = streams.np_rng(pair.SEED, cell.name, kind, draw)
        search = streams.np_rng(pair.SEED, cell.name, kind, draw, "search")
        found = pair.null_read(text, cell.axis, kind, model, drawn, search)
        judged = spoj.judged(found)
        values["order"].append(round(found.order, 4))
        values["c"].append(round(judged.c, 4))
        values["e"].append(round(judged.e, 4))
        values["unread"].append(round(found.unread, 4))
        if tick is not None:
            tick()
    return values


def text_of(cell: Cell) -> tuple[pair.Halved, pair.Plant | None]:
    shape = pair.manuscript(cell.unit, cell.pages, cell.axis.cut, cell.axis.merge)
    if cell.writer is None:
        return pair.halved(shape, cell.axis.split), None

    plant = planted(
        cell.unit, cell.pages, cell.axis.cut, cell.axis.merge, cell.writer, cell.language, cell.errors, cell.seed
    )
    return pair.halved(plant.text, cell.axis.split), plant


@functools.cache
def planted(
    unit: str, pages: int, cut: bool, merge: bool, writer: pair.Axis, language: str, errors: float, seed: int
) -> pair.Plant:
    return pair.planted(pair.manuscript(unit, pages, cut, merge), writer, language, errors, seed)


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


def nulls_of(name: str) -> tuple[str, ...]:
    """The nulls a cell is judged by, from its name: those of its family, `line` alone for a cross check."""
    fields = name.split(" | ")
    family = fields[1].split()[0]
    crossed = fields[3].startswith("plant by ") and not fields[3].startswith(f"plant by {fields[1]} errors")
    return ("line",) if crossed else pair.NULLS[family]


def verdict_of(parts: dict[str, dict], name: str) -> dict:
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
        out["probe"] = all(out["above"][f"{key} line"] == pair.DRAWS for key in MEASURES)
    names = [f"{key} {kind}" for key in MEASURES for kind in nulls_of(name)]
    if all(found in out["above"] for found in names):
        out["read"] = all(out["above"][found] == pair.DRAWS for found in names)
    elif out.get("probe") is False:
        out["read"] = False
    return out


def line_of(name: str, parts: dict[str, dict]) -> str:
    text = parts["text"]
    found = verdict_of(parts, name)
    words = [
        name,
        f"held letters {text['held_letters']} unread {text['unread']:.3f} undecomposed {text['undecomposed']:.3f}",
    ]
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
    A line per cell: unread and undecomposed shares, letters back (plants), C and E with the lowest number of draws
    under them over the nulls of the cell and the lowest z, the probe and the rule.
    """
    print("cell | unread | undecomposed | back | C (draws under, lowest z) | E (draws under, lowest z) | probe | read")
    for name, parts in stored(path).items():
        if "text" not in parts:
            continue

        text, found = parts["text"], verdict_of(parts, name)
        cells = []
        for key in MEASURES:
            have = [kind for kind in nulls_of(name) if f"{key} {kind}" in found["above"]]
            under = min((found["above"][f"{key} {kind}"] for kind in have), default=-1)
            z = min((found["z"][f"{key} {kind}"] for kind in have), default=float("nan"))
            cells.append(f"{text[key]:.3f} ({under}, {z:+.1f})")
        back = f"{text['back']:.2f}" if "back" in text else "-"
        rules = f"{found.get('probe', '?')} | {found.get('read', '?')}"
        print(
            f"{name} | {text['unread']:.3f} | {text['undecomposed']:.3f} | {back} | {cells[0]} | {cells[1]} | {rules}"
        )


def profiles(path: Path) -> None:
    """How far every plant is from the manuscript it is written on."""
    keys = ("classes", "first_bits", "second_bits", "second_given_first_bits", "same_class", "same_first")
    for name, parts in stored(path).items():
        text = parts.get("text", {})
        if "profile_manuscript" not in text:
            continue

        pairs = " ".join(f"{key} {text['profile_manuscript'][key]} / {text['profile'][key]}" for key in keys)
        print(f"{name}: manuscript / plant: {pairs} | {text['plant']}")


def entropies() -> None:
    """
    Per text and way to cut a word: the entropy in bits of both halves, of the second given the first, and the share
    of words not decomposed; a split with a half under WEAK_BITS is marked weak before any reader is run.
    """
    print(f"the aim: both halves near 3.5 to 4 bits; a half under {pair.WEAK_BITS} bits = weak")
    print(
        "text | split | merge cut | words | undecomposed | classes first second | bits first second second-given-first | mark"
    )
    for _, pages, units in GROUPS:
        for unit in units:
            for split in pair.SPLITS:
                for merge, cut in ((False, False), (True, False), (False, True)):
                    found = pair.profile(pair.halved(pair.manuscript(unit, pages, cut, merge), split))
                    weak = min(found["first_bits"], found["second_bits"]) < pair.WEAK_BITS
                    print(
                        f"{unit} {pages} pages | {split} | {'merge' if merge else '-'} {'cut' if cut else '-'} | "
                        f"{found['words']} | {found['undecomposed']:.3f} | {found['first_classes']} {found['second_classes']} | "
                        f"{found['first_bits']:.2f} {found['second_bits']:.2f} {found['second_given_first_bits']:.2f} | "
                        f"{'weak' if weak else ''}"
                    )


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def passed_views(judged: dict[str, dict]) -> tuple[list[dict], list[str]]:
    """The views whose plant is READ in every unit under both searches, and the others that were run."""
    entries, undecided = [], []
    for label, pages, units, axis in view_axes():
        names = [Cell(unit, pages, axis, axis, search=search).name for unit in units for search in SEARCHES]
        if not any(name in judged for name in names):
            continue
        if all(judged.get(name, {}).get("read") for name in names):
            entries.append({"axis": dataclasses.asdict(axis), "pages": pages, "units": list(units), "length": label})
        else:
            undecided.append(f"{label} | {axis}")
    return entries, undecided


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
    judged = {name: verdict_of(parts, name) for name, parts in plants.items() if "text" in parts}
    entries, undecided = passed_views(judged)
    body = {
        "name": "two_letters_per_word",
        "origin": "the hypothesis of an outside reader of 8 Dec 2026 and the task as it was added to; not a thesis of RemoteFox. His own words on how many signs a word carries, verbatim (remotefox/remotefox_loupani_obalky_skrtani.md, 10 Nov 2026, ~19:45): 'me se zda jeden znak hrozne malo, to by byl cely voynich realne par stranek textu. cekal bych spis 2-4'",
        "question": "Does a stretch of one hand read as a language when every word carries two letters of one alphabet of seventeen, L1 by the class of its first half (the stem) and L2 by the class of its second half (the adjustment), the plain text being the interleaved stream L1(w1) L2(w1) L1(w2) L2(w2) ...?",
        "family A": "two free many-to-one maps, class of the first half -> letter and class of the second half -> letter, searched together on the learning pages (box.battery.many_to_one_groups.staged_search, a channel of homophones per half); splits stem / head_p1 / head_p2 / mask, order 12 or 21, axes merge and cut (pair_common)",
        "family B": "L1 = alphabet[pos], L2 = alphabet[(pos + delta(edit)) mod 17], pos the place on the row of ring 2 of the anchor of the stem N4 without the y of its ending (box.battery.stem_runs: tall / first / last), a bare stem a searched place of its own; shifts, those places and the order of the alphabet searched (pair_common.wheel_search over box.battery.additive_key)",
        "note": note,
        "split": "pages of the text alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out; a held-out half with a class the learning pages did not have is unread, a word the split does not decompose is unread (both a slip for the battery)",
        "search": {
            "budget": dataclasses.asdict(pair.BUDGET),
            "staged": dataclasses.asdict(pair.STAGED),
            "additive": dataclasses.asdict(pair.STAGES),
            "draws": pair.DRAWS,
            "seed": pair.SEED,
            "searches": list(SEARCHES),
        },
        "nulls": {
            "line": "inner words of every line in a new order, first and last word in place",
            "adjust": "second halves dealt among the words with the same first half within the page",
            "halves": "second halves moved on by one decomposed word within the page: the second half of word i with the first half of word i + 1",
            "r2_order": "family B only: the text as it is, read with the seventeen places of the row in a random order",
            "same path": "every draw of every null: key searched anew on its learning pages, held-out pages read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out pages (a section per page, a letter one place, an unread letter a slip), decrypt.solve(shifts=False), decrypt.segment: C_latin, E_covered",
        "read": READ_RULE + "; z (decrypt.z_against, in units of the nulls' sigma) is shown beside and decides nothing",
        "verdict": {
            "reads": "a view (axis x length) READ in every unit of its length (both hands; the stretch with f66r alone) under both searches",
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
        axis = pair.Axis(**entry["axis"])
        words = []
        every = True
        for unit in entry["units"]:
            for search in SEARCHES:
                cell = Cell(unit, entry["pages"], axis, search=search)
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
        print(f"{entry['length']:<15} | {axis!s:<40} {'reads' if every else 'no'} | " + " | ".join(words))
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print(f"undecided (plant not read, not run): {len(registration['undecided'])}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
