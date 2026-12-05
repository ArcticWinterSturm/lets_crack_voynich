"""
The sieve of sieve_common.py on planted texts and on the manuscript, cell by cell. An axis AGAINST the project's
standing assumption that the cipher has no filler: only a subset of the words is read.

Question  is only a subset of the words read (words on `qo`, with a tall sign, with a bench, on `dy`, or right after
          `daiin dal ol ar aiin`), each carrying one letter by its class as in homofon_run.py, the rest being steps?
Measure   as homofon_run.py: the battery's C and E of the held-out pages of the stream of chosen words.
Null      `order` (the chosen words of every line in a new order) and `subset` (a random set of types of the same
          number of types and profile of counts, same mode), DRAWS draws each, every draw read anew.
Control   gate: the held-out Latin written only into the chosen words, every other word the manuscript's.
Family    five filters x the axes run x two hands are one family: a member reads only when it is READ by the rule
          of homofon_run.py against both nulls in BOTH hands and its lowest z is an outlier of the whole family
          (median / MAD of the members' lowest z, FAMILY_Z); the best member against its own null is no verdict.
Merged    what the axis says (homofon_common, Class).

Run from data/ (cells appended to the .jsonl, a cell already there is skipped, --minutes stops):
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py gate
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py register
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py manuscript
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py table --file manuscript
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

import sieve_common as sieve
import homofon_run as runs
import homofon_common as homofon
from box import sources
from box.control import rule
from box.control import streams
from box.plaintext import folded17

OUT = runs.REPO / "data" / "results" / "2026-12-05_selection_sieve"
REGISTRATION = OUT / "registration.json"
PAGES = 12
AXES = tuple(homofon.Axis(k, "pair", "drop", False) for k in homofon.KS)
UNITS = ("hand 2", "hand 3")
NULLS = ("order", "subset")
FAMILY_Z = 3.5
FILES = (*runs.FILES, "workbench/b0/2026-12-05_homofon/sieve_common.py", "workbench/b0/2026-12-05_homofon/sieve_run.py")


@dataclasses.dataclass(frozen=True)
class Cell:
    stage: str
    unit: str
    filter: str
    axis: homofon.Axis
    plant: bool

    @property
    def name(self) -> str:
        return f"{self.stage} | {self.unit} {PAGES} pages | {self.filter} | {self.axis} | latin | {'plant free' if self.plant else 'manuscript'}"


def measured(cell: Cell) -> dict:
    """One cell: the stream of the filter and DRAWS draws of both nulls, each read anew (module, Null)."""
    marks = sieve.marked(cell.unit, PAGES)
    truth = None
    if cell.plant:
        marks, truth = sieve.planted(marks, sieve.filter_of(cell.filter, marks.text), cell.axis, "latin", "free", 0.0, 1)
    found = sieve.filter_of(cell.filter, marks.text)
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    text = homofon.labelled(sieve.stream(marks.text, sieve.chosen(marks, found)), cell.axis)
    read = homofon.read(text, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, "text"))
    judged = homofon.judged(read)
    row: dict = {
        "cell": cell.name,
        **sieve.sizes(marks, found),
        "learned_letters": read.learned_letters,
        "held_letters": judged.letters,
        "order": round(read.order, 4),
        "c": round(judged.c, 4),
        "e": round(judged.e, 4),
        "latin": judged.latin,
    }
    if truth is not None:
        row["back"] = round(homofon.letters_back(read, text, truth), 3)

    values: dict[str, dict[str, list[float]]] = {kind: {"order": [], "c": [], "e": []} for kind in NULLS}
    moved, chosen = [], []
    for draw in range(homofon.DRAWS):
        rng = streams.np_rng(homofon.SEED, cell.name, "null", draw)
        shuffled, share = sieve.order_null(text, rng)
        moved.append(share)
        other = sieve.subset_null(marks, found, rng)
        chosen.append(sieve.sizes(marks, other)["chosen"])
        picked = homofon.labelled(sieve.stream(marks.text, sieve.chosen(marks, other)), cell.axis)
        for kind, null in (("order", shuffled), ("subset", picked)):
            again = homofon.read(null, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, kind, draw, "search"))
            seen = homofon.judged(again)
            values[kind]["order"].append(round(again.order, 4))
            values[kind]["c"].append(round(seen.c, 4))
            values[kind]["e"].append(round(seen.e, 4))
    row["nulls"] = values
    row["order_null_moved"] = round(float(np.mean(moved)), 3)
    row["subset_null_chosen"] = [int(min(chosen)), int(np.median(chosen)), int(max(chosen))]
    return row | runs.verdict_of(row, NULLS)


def cells(stage: str, plant: bool, only: list[dict] | None = None) -> list[Cell]:
    out = [Cell(stage, unit, name, axis, plant) for name in sieve.FILTERS for axis in AXES for unit in UNITS]
    if only is None:
        return out
    kept = {(entry["filter"], entry["k"]) for entry in only}
    return [cell for cell in out if (cell.filter, cell.axis.k) in kept]


def run(todo: list[Cell], path: Path, minutes: float) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    have = runs.done(path)
    started = time.monotonic()
    left = [cell for cell in todo if cell.name not in have]
    print(f"{len(todo)} cells, {len(left)} to do", flush=True)
    for cell in left:
        if time.monotonic() - started > minutes * 60:
            print("out of time, run again to go on", flush=True)
            return
        began = time.monotonic()
        row = measured(cell)
        row["seconds"] = round(time.monotonic() - began, 1)
        with path.open("a") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"chosen {row['chosen']} types {row['types']} moved {row['order_null_moved']} | " + runs.line_of(row), flush=True)
    print("all cells done", flush=True)


def file_shas() -> dict[str, str]:
    return {name: hashlib.sha256((runs.REPO / name).read_bytes()).hexdigest() for name in FILES}


def register(note: str) -> None:
    if REGISTRATION.exists():
        sys.exit(f"{REGISTRATION} exists: move it aside as void with its reason, then register again")

    gate = runs.done(OUT / "gate.jsonl")
    passed = {name for name, row in gate.items() if row.get("read")}
    views = []
    for name in sieve.FILTERS:
        for axis in AXES:
            if all(Cell("gate", unit, name, axis, True).name in passed for unit in UNITS):
                views.append({"filter": name, "k": axis.k})
    family = len(sieve.FILTERS) * len(AXES)
    body = {
        "name": "selection_sieve",
        "origin": "zadání převzaté přes vnější čtenářku, znění neověřeno",
        "axis": "against the standing assumption `no filler`: only a subset of the words is read, the rest are guiding steps",
        "question": "Is only a subset of the words read, each chosen word carrying one letter by its class (K most frequent classes many to one into 17 letters)?",
        "note": note,
        "filters": {"qo": "starts with q o", "gallows": "has k t p f, the paragraph's first tall sign cut", "bench": "has ch sh cth ckh cph cfh", "dy": "ends on d y", "after": "right after daiin dal ol ar aiin in the line"},
        "texts": f"the first {PAGES} pages of each hand of homofon_common.UNITS, split by pages alternately",
        "axes": [str(axis) for axis in AXES],
        "axes_note": "narrowed to the two plain `drop` axes: the gate of the reader passed only with `drop`; unit pair and type give nearly the same classes, merge moves nothing among the K most frequent",
        "search": dataclasses.asdict(homofon.BUDGET) | {"draws": homofon.DRAWS, "seed": homofon.SEED},
        "nulls": {"order": "the chosen words of every line in a new order", "subset": "a random set of types with as many types and the same profile of counts, in the same mode; read anew"},
        "read": runs.READ_RULE,
        "verdict": {
            "family": f"{family} views (filter x K), {family * len(UNITS)} cells; said before the run",
            "reads": f"a view READ against both nulls in both hands AND the lower of its two hands' lowest z at least {FAMILY_Z} robust sd (median / MAD) above the family of all views run",
            "no": "not so, and the gate read the plant of that view in both hands",
            "undecided": "the gate did not read the plant of the view in both hands; such views are not run on the manuscript",
            "not picked": "the best filter is not chosen after looking; one reading view among the family is reported with the size of the family",
        },
        "gate_passed": sorted(passed),
        "gate_failed": sorted(name for name in gate if name not in passed),
        "manuscript": views,
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n")
    print(f"registered {rule.registration_sha(body)}: {len(views)} views -> {REGISTRATION}")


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


def family(rows: dict[str, dict]) -> None:
    """Per view the lower of its hands' lowest z and where it stands in the family (module, Family)."""
    views: dict[str, list[dict]] = {}
    for name, row in rows.items():
        views.setdefault(name.split(" | ", 2)[2].rsplit(" | ", 2)[0], []).append(row)
    lows = {view: min(row["low_z"] for row in found) for view, found in views.items()}
    values = np.array(list(lows.values()))
    centre = float(np.median(values))
    spread = 1.4826 * float(np.median(np.abs(values - centre)))
    print(f"family of {len(lows)} views: median lowest z {centre:+.2f}, robust sd {spread:.2f}")
    for view, low in sorted(lows.items(), key=lambda pair: -pair[1]):
        both = all(row["read"] for row in views[view])
        outlier = (low - centre) / spread if spread > 0 else float("nan")
        print(f"  {view:<28} lowest z {low:+6.2f}  family z {outlier:+5.2f}  READ in both hands {both}  reads {both and outlier >= FAMILY_Z}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("gate", "register", "manuscript", "table"))
    parser.add_argument("--minutes", type=float, default=15.0)
    parser.add_argument("--note", default="")
    parser.add_argument("--file", default="gate")
    args = parser.parse_args()
    if args.what == "gate":
        print(sources.banner(sources.pages(language="B")))
        run(cells("gate", True), OUT / "gate.jsonl", args.minutes)
    elif args.what == "register":
        register(args.note)
    elif args.what == "manuscript":
        registration = registered()
        print(sources.banner(sources.pages(language="B")))
        run(cells("manuscript", False, registration["manuscript"]), OUT / "manuscript.jsonl", args.minutes)
    else:
        rows = runs.done(OUT / f"{args.file}.jsonl")
        for row in rows.values():
            print(f"chosen {row['chosen']} types {row['types']} moved {row['order_null_moved']} | " + runs.line_of(row))
        if args.file == "manuscript" and rows:
            family(rows)


if __name__ == "__main__":
    main()
