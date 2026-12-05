"""
The many-to-one reader of homofon_common.py on planted texts and on the manuscript, cell by cell.

Question  does a stretch of one hand read as a language when every word carries one letter given by its class, the K
          most frequent classes many to one into seventeen letters?
Measure   the battery's C (Latin bits per letter after its solver) and E (share of letters inside Latin forms) of the
          held-out pages read with the key found on the learning pages; beside, the reader's own `order` (trigram
          minus unigram per held-out letter), which never decides.
Null      `line` (inner words of every line in a new order) and `deal` (classes dealt among word types), DRAWS draws
          each, every draw searched anew and put through the same battery; `all` (the whole text in a new order)
          beside. z = decrypt.z_against, as the battery's own.
Control   probe: planted Latin on the shapes of the manuscript at a ladder of lengths, search and `line` null only
          (which lengths and axes can pass at all). gate: the same through the battery with both nulls, the four
          forms of plant, other languages. A text is READ when C and E both stand above every one of the DRAWS
          draws of both nulls (READ_RULE). The rule coded first asked z >= Z_READ of both as well; on the planted
          texts, before any run on the manuscript, E turned out to stand above all draws with a small z (its
          draws spread widely), so that rule refused texts whose key came back; it is kept in every row as
          `read_z5`. The manuscript is run only after `register`, on the lengths and axes the gate passed.
Merged    what the axis says (homofon_common, Class).

Run from data/ (one cell after another, appended to the .jsonl; a cell already there is skipped; --minutes stops):
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py probe
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py gate
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py register
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py manuscript
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py table --file gate
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py verdict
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

import numpy as np

import homofon_common as homofon
from box import sources
from box.battery import decrypt
from box.control import rule
from box.control import streams
from box.plaintext import folded17

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "results" / "2026-12-05_homofon_reader"
REGISTRATION = OUT / "registration.json"
PROBE_PAGES = {"f57r+f66r": (2,), "hand 2": (3, 6, 12), "hand 3": (3, 6, 12)}
LANGUAGES = ("latin", "italian", "occitan", "mhg")
READ_RULE = f"C and E above all {homofon.DRAWS} draws of each of the two nulls"
MEASURES = ("c", "e")
FILES = (
    "workbench/b0/2026-12-05_homofon/homofon_common.py",
    "workbench/b0/2026-12-05_homofon/homofon_run.py",
    "workbench/b0/2026-12-04_kmen/stem_common.py",
    "scripts/box/battery/many_to_one.py",
    "scripts/box/battery/many_to_one_native.c",
    "scripts/box/battery/decrypt.py",
    "scripts/box/control/line_nulls.py",
    "scripts/box/plaintext/folded17.py",
)


@dataclasses.dataclass(frozen=True)
class Cell:
    stage: str
    unit: str
    pages: int
    axis: homofon.Axis
    language: str
    form: str = ""
    errors: float = 0.0
    seed: int = 1

    @property
    def name(self) -> str:
        plant = f" plant {self.form} errors {self.errors} seed {self.seed}" if self.form else " manuscript"
        return f"{self.stage} | {self.unit} {self.pages} pages | {self.axis} | {self.language} |{plant}"


def text_of(cell: Cell) -> tuple[homofon.Labelled, dict | None]:
    shape = homofon.manuscript(cell.unit, cell.pages)
    if not cell.form:
        return homofon.labelled(shape, cell.axis), None
    plant = homofon.planted(shape, cell.axis, cell.language, cell.form, cell.errors, cell.seed)
    return homofon.labelled(plant.text, cell.axis), plant.truth


def measured(cell: Cell, kinds: tuple[str, ...], battery: bool, whole: bool = False) -> dict:
    """One cell: the text and DRAWS draws of every null kind, each searched anew (module, Null)."""
    text, truth = text_of(cell)
    model = folded17.trained(cell.language, folded17.held_out_text(cell.language))
    found = homofon.read(text, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, "text"))
    row: dict = {
        "cell": cell.name,
        "words": sum(len(line) for page in text.labels for line in page),
        "learned_letters": found.learned_letters,
        "held_letters": int(sum(len(page) for page in found.letters)),
        "learned": round(found.learned, 4),
        "order": round(found.order, 4),
    }
    if truth is not None:
        row["back"] = round(homofon.letters_back(found, text, truth), 3)
    if battery:
        judged = homofon.judged(found)
        row |= {"c": round(judged.c, 4), "e": round(judged.e, 4), "latin": judged.latin}
    if whole:
        own = decrypt.measure(homofon.reading_of(found.letters), null="words", shifts=False)
        row["battery_words"] = {
            key: {"value": round(m.value, 4), "z": round(m.z, 2)} for key, m in own.measured.items() if key in ("A_best", "A_latin", "C_latin", "E_covered")
        } | {"best_language": own.best_language}

    row["nulls"] = {}
    for kind in kinds:
        values: dict[str, list[float]] = {"order": [], "c": [], "e": []}
        for draw in range(homofon.DRAWS):
            null = homofon.null_text(text, kind, cell.axis, streams.np_rng(homofon.SEED, cell.name, kind, draw))
            read = homofon.read(null, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, kind, draw, "search"))
            values["order"].append(round(read.order, 4))
            if battery:
                judged = homofon.judged(read)
                values["c"].append(round(judged.c, 4))
                values["e"].append(round(judged.e, 4))
        row["nulls"][kind] = {key: found for key, found in values.items() if found}
    return row | verdict_of(row)


def verdict_of(row: dict, main: tuple[str, ...] = ("line", "deal")) -> dict:
    """z and the number of draws under the text per value and null; `read` by READ_RULE over the nulls `main`."""
    out: dict = {"z": {}, "above": {}}
    for kind, values in row["nulls"].items():
        for key, nulls in values.items():
            out["z"][f"{key} {kind}"] = round(homofon.z_of(row[key], nulls), 2)
            out["above"][f"{key} {kind}"] = homofon.above(row[key], nulls)
    names = [f"{key} {kind}" for key in MEASURES for kind in main]
    if all(name in out["z"] for name in names):
        out["low_z"] = min(out["z"][name] for name in names)
        out["read"] = bool(all(out["above"][name] == homofon.DRAWS for name in names))
        out["read_z5"] = bool(out["read"] and all(out["z"][name] >= homofon.Z_READ for name in names))
    if "order line" in out["z"]:
        out["order_passes"] = bool(out["above"]["order line"] == homofon.DRAWS and out["z"]["order line"] >= homofon.Z_READ)
    return out


def probe_cells() -> list[Cell]:
    return [
        Cell("probe", unit, pages, axis, "latin", "free")
        for pages_at in (2, 3, 6, 12)
        for unit, ladder in PROBE_PAGES.items()
        for pages in ladder
        if pages == pages_at
        for axis in homofon.all_axes()
    ]


def gate_cells(pages: tuple[int, ...], short: bool) -> list[Cell]:
    """
    The gate through the battery: the base plant on every `drop` axis and on the plain K48 `class` axis, the three
    other forms and the three other languages on the two plain `drop` axes (pair, no merge); with `short`, the
    lengths under `pages` on the plain K48 axis, to show where the gate stops passing.
    """
    drops = [axis for axis in homofon.all_axes() if axis.other == "drop"]
    plain = [homofon.Axis(k, "pair", "drop", False) for k in homofon.KS]
    classes = [homofon.Axis(homofon.KS[0], "pair", "class", False)]
    out = []
    if short:
        out.append(Cell("gate", "f57r+f66r", 2, plain[0], "latin", "free"))
        out += [Cell("gate", unit, 3, plain[0], "latin", "free") for unit in ("hand 2", "hand 3")]
    for count in pages:
        for unit in ("hand 2", "hand 3"):
            out += [Cell("gate", unit, count, axis, "latin", "free") for axis in drops + classes]
            out += [Cell("gate", unit, count, axis, "latin", form, errors) for axis in plain for form, errors in (("near", 0.0), ("free", 0.05), ("near", 0.05))]
            out += [Cell("gate", unit, count, axis, language, "free") for axis in plain for language in LANGUAGES[1:]]
    return out


def manuscript_cells(registration: dict) -> list[Cell]:
    out = []
    for entry in registration["manuscript"]:
        axis = homofon.Axis(**entry["axis"])
        out += [Cell("manuscript", unit, entry["pages"], axis, entry["language"]) for unit in entry["units"]]
    return out


def done(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    return {row["cell"]: row for row in map(json.loads, path.read_text().splitlines())}


def run(cells: list[Cell], path: Path, kinds: tuple[str, ...], battery: bool, minutes: float, whole: bool = False) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    have = done(path)
    started = time.monotonic()
    left = [cell for cell in cells if cell.name not in have]
    print(f"{len(cells)} cells, {len(left)} to do", flush=True)
    for cell in left:
        if time.monotonic() - started > minutes * 60:
            print("out of time, run again to go on", flush=True)
            return
        began = time.monotonic()
        row = measured(cell, kinds, battery, whole)
        row["seconds"] = round(time.monotonic() - began, 1)
        with path.open("a") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(line_of(row), flush=True)
    print("all cells done", flush=True)


def line_of(row: dict) -> str:
    parts = [row["cell"], f"words {row['words']} held letters {row['held_letters']}"]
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
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in FILES}


def register(pages: int, note: str) -> None:
    """
    The registration before the manuscript: the rule, what the gate passed, the cells to run and the prints of the
    files. Refuses to overwrite one (a new one is a new file by hand, the old kept as void).
    """
    if REGISTRATION.exists():
        sys.exit(f"{REGISTRATION} exists: move it aside as void with its reason, then register again")

    gate = {name: row | verdict_of(row) for name, row in done(OUT / "gate.jsonl").items()}
    passed = {name: row for name, row in gate.items() if row.get("read")}
    weakest = {}
    for unit in ("hand 2", "hand 3"):
        mine = [row for name, row in passed.items() if f"| {unit} {pages} pages |" in name]
        weakest[unit] = {name: min(row["z"][name] for row in mine) for name in mine[0]["z"] if not name.startswith("order")} if mine else {}
    entries = []
    for axis in homofon.all_axes():
        for language in LANGUAGES:
            units = [unit for unit in ("hand 2", "hand 3") if Cell("gate", unit, pages, axis, language, "free").name in passed]
            if len(units) == 2:
                entries.append({"axis": dataclasses.asdict(axis), "language": language, "pages": pages, "units": units})

    body = {
        "name": "homofon_reader",
        "origin": "zadání převzaté přes vnější čtenářku, znění neověřeno",
        "question": "Does a stretch of one hand read as a language when every word carries one letter given by its class (stem N4 + adjustment, or the word type), the K most frequent classes many to one into 17 letters?",
        "note": note,
        "split": "pages of the text alternately: 1st, 3rd, ... learning, 2nd, 4th, ... held out; classes = the K most frequent of the learning pages; a held-out word of another class is outside K (dropped, or the common class, by the axis)",
        "search": dataclasses.asdict(homofon.BUDGET) | {"draws": homofon.DRAWS, "seed": homofon.SEED},
        "nulls": {
            "line": "inner words of every line in a new order, first and last word in place; main",
            "deal": "classes dealt among word types, class sizes kept",
            "all": "whole text in a new order; beside only (Latin cells), no verdict stands on it; it shows what the frequencies of the K classes give without any order",
            "same path": "every draw of every null: key searched anew on its learning pages, held-out pages read, battery solver and split",
        },
        "battery": "decrypt.Reading of the held-out pages (a section per page, every read word one place), decrypt.solve(shifts=False) and decrypt.segment: C_latin, E_covered; on the text also decrypt.measure(null='words', shifts=False). With one place per word the null `words` deals single letters, so it is not blind as in I386/I397 (no word of the plain text survives it) but lenient (any order passes it, I386 `dealt`); the verdict therefore stands on the nulls of this file, which keep the words of every line and go through the same solver.",
        "read": READ_RULE + " (`line` and `deal`)",
        "read_first": f"the rule coded before the gate asked also z >= {homofon.Z_READ} of C and E against each null; replaced after the gate on planted texts and before any run on the manuscript, because E stands above all draws at a small z; kept in the rows as read_z5",
        "weakest_plant_z": weakest,
        "verdict": {
            "reads": "an axis and language READ in both hands, and in each hand every z (C and E against `line` and `deal`) at least the lowest z a planted text read by the gate has there on that hand and length (weakest_plant_z)",
            "no": "the hands are not read and the gate read the plant of that axis, language, hand and length",
            "undecided": "the gate did not read the plant there; such axes, languages and lengths are not run on the manuscript",
            "views": f"{len(entries)} views (axis x language), each needs both hands; a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "gate_passed": sorted(passed),
        "gate_failed": sorted(name for name in gate if name not in passed),
        "manuscript": entries,
        "f57r+f66r": "run on the manuscript only if its gate cell is among gate_passed",
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n")
    print(f"registered {rule.registration_sha(body)}: {len(entries)} views -> {REGISTRATION}")


def registered() -> dict:
    """
    The registration, checked against the files as they are now.

    Raises:
        SystemExit: No registration, an edited one, or a file changed since.
    """
    if not REGISTRATION.exists():
        sys.exit("no registration: run `register` after the gate")
    stored = json.loads(REGISTRATION.read_text())
    if rule.registration_sha(stored["registration"]) != stored["sha256"]:
        sys.exit("the registration was edited after it was written")
    changed = [name for name, sha in file_shas().items() if stored["registration"]["files"].get(name) != sha]
    if changed:
        sys.exit(f"changed since the registration: {', '.join(changed)}")
    if stored["registration"]["sources"] != sources.fingerprint():
        sys.exit("the reading layer changed since the registration")
    return stored["registration"]


def table(path: Path) -> None:
    for row in done(path).values():
        print(line_of(row | verdict_of(row)))


def verdict() -> None:
    """The verdict by the registration, view by view, and what the frequencies alone give (null `all`)."""
    registration = registered()
    rows = done(OUT / "manuscript.jsonl")
    weakest = registration["weakest_plant_z"]
    print(f"registration {rule.registration_sha(registration)}; {len(registration['manuscript'])} views; rule: {registration['read']}")
    reads = 0
    for entry in registration["manuscript"]:
        axis = homofon.Axis(**entry["axis"])
        words = []
        both = True
        for unit in entry["units"]:
            row = rows.get(Cell("manuscript", unit, entry["pages"], axis, entry["language"]).name)
            if row is None:
                words.append(f"{unit}: not run")
                both = False
                continue
            over = all(row["z"][name] >= bound for name, bound in weakest[unit].items())
            both &= row["read"] and over
            cells = " ".join(f"{name} z {row['z'][name]:+.1f} over {row['above'][name]}" for name in weakest[unit])
            words.append(f"{unit}: READ {row['read']}, over the weakest plant {over} [{cells}]")
        reads += both
        print(f"{str(axis):<22}{entry['language']:<8} {'reads' if both else 'no'} | " + " | ".join(words))
    print(f"views that read: {reads} of {len(registration['manuscript'])}")
    print("\nwhat the frequencies of the K classes give without order (null `all`, median of its draws; Latin cells):")
    for name, row in rows.items():
        if "all" in row["nulls"]:
            found = row["nulls"]["all"]
            print(f"  {name}: C text {row['c']:.3f} all {np.median(found['c']):.3f} line {np.median(row['nulls']['line']['c']):.3f} | E text {row['e']:.3f} all {np.median(found['e']):.3f} line {np.median(row['nulls']['line']['e']):.3f}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("probe", "gate", "register", "manuscript", "table", "verdict"))
    parser.add_argument("--minutes", type=float, default=17.0)
    parser.add_argument("--pages", type=int, nargs="*", default=[6])
    parser.add_argument("--short", action="store_true")
    parser.add_argument("--note", default="")
    parser.add_argument("--file", default="gate")
    args = parser.parse_args()
    if args.what == "probe":
        print(sources.banner(sources.pages(language="B")))
        run(probe_cells(), OUT / "probe.jsonl", ("line",), False, args.minutes)
    elif args.what == "gate":
        print(sources.banner(sources.pages(language="B")))
        run(gate_cells(tuple(args.pages), args.short), OUT / "gate.jsonl", ("line", "deal"), True, args.minutes)
    elif args.what == "register":
        register(args.pages[0], args.note)
    elif args.what == "manuscript":
        registration = registered()
        print(sources.banner(sources.pages(language="B")))
        cells = manuscript_cells(registration)
        latin = [cell for cell in cells if cell.language == "latin"]
        began = time.monotonic()
        run(latin, OUT / "manuscript.jsonl", ("line", "deal", "all"), True, args.minutes, whole=True)
        others = [cell for cell in cells if cell.language != "latin"]
        left = args.minutes - (time.monotonic() - began) / 60
        if left > 0:
            run(others, OUT / "manuscript.jsonl", ("line", "deal"), True, left, whole=True)
    elif args.what == "verdict":
        verdict()
    else:
        table(OUT / f"{args.file}.jsonl")


if __name__ == "__main__":
    main()
