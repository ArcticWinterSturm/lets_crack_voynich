"""
The stretch f57r + f66r + f88v under every reader of 5 to 8 Dec 2026 with a key of a few tens of numbers, in the split
that passed the gate on 8 Dec (learn f57r + f88v, read f66r): the probe of power, the gate, a registration per family
before the manuscript, the manuscript once, the verdict. Beside it the other split (learn f66r, read f57r + f88v)
and the stretch laid several times (how much text a plant that fails would need).

Question  the stretch is where the text itself shows the switch `-eody` / `-edy`, and until 8 Dec every reader was
          undecided on it because the held-out page was short. Which readers can decide it when f66r is the held-out
          page, and does the manuscript read under them?
Families  stretch_families.py (C, R, A, B, S of I428; pair of I430; section of I423; grouped of I421), on the units
          of stretch_units.py. A cell is a family's plant of one axis on one unit.
Measure   C (Latin bits per letter after the battery's solver) and E (the share of letters inside dictionary forms of
          three letters and more) on the held-out part; for a plant also the letters back and the score of the found
          key beside the planted one on the learning part (stretch_families, Key score).
Null      the nulls of the axis in the finished reader, DRAWS draws each, every draw searched anew.
Control   the plant of the same axis and unit, written the way the reader's own probe writes it, under both seeds
          of the search. READ = C and E above all 20 draws of every null of the axis. Rounds:
            probe       the text of every plant under both seeds; its null `line` when at least LEAST_BACK of the
                        held-out letters came back under both (a plant under it is not read whatever `line` says)
            gate        the other nulls of a cell that stands above every draw of `line` under both seeds
            manuscript  after `register`, only the cells whose plant is READ under both seeds, by the same rule
          A plant is not run further once it does not stand above every draw of a null under one seed (the cell
          cannot be READ any more); the manuscript stops so seed by seed, so `line` is there under both seeds.
          A job computes its texts again (the search is seeded, so they are the same rows).
Machines  the rows are computed on the pool. A text row comes out the same on another machine; single draws of a
          null do not (a trial part: 2 of 40 draws of `line` differed by 0.02 to 0.09 in C between two machines).
          So `texts` computes the text row of every registered manuscript cell again here and compares it with
          the row of the pool, and a manuscript cell that reads, or stands above 19 of 20 draws of `line` in both C
          and E, is to be computed again here whole (`run --round manuscript --only ...` into a file of its own).
Merged    what each reader merges.

Run from data/ (W=../workbench/b0):
    X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_skupiny:$W/2026-12-07_kotva:$W/2026-12-07_usek:$W/2026-12-07_spoj:$W/2026-12-08_dvojice:$W/2026-12-08_hledani:$W/2026-12-08_usek66"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_gate.py run --round probe --minutes 25
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_gate.py table > results/2026-12-08_f66r_stretch_all_readers/gate_run.txt
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_gate.py register
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_gate.py run --round manuscript
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_gate.py verdict > results/2026-12-08_f66r_stretch_all_readers/verdict_run.txt
The rounds are cut for the pool by stretch_pool.py.
"""

from __future__ import annotations

import json
import time
import hashlib
import argparse
import datetime
import collections
import dataclasses
from pathlib import Path
from collections.abc import Callable
from collections.abc import Iterator

import stretch_units as units
import stretch_families as families
from box import sources
from box.control import rule

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = Path("results/2026-12-08_f66r_stretch_all_readers")
PLANTS = OUT / "plant.jsonl"
MANUSCRIPT = OUT / "manuscript.jsonl"
SEEDS = families.SEEDS
DRAWS = families.DRAWS
MEASURES = ("c", "e")
LEAST_BACK = 0.5
FOUND = 0.9
SEARCH_GAP = 0.02
MAIN = units.LEARN_SIDES
ROUNDS = ("probe", "gate", "manuscript")
READ_RULE = f"C and E above all {DRAWS} draws of every null of the axis, under both seeds of the search"
ORIGIN = "the stretch with f66r in the split that passed the gate on 8 Dec"
WORKBENCH_FILES = (
    "2026-11-25_poradi/order_common.py",
    "2026-12-04_kmen/stem_common.py",
    "2026-12-05_homofon/homofon_common.py",
    "2026-12-05_homofon/homofon_run.py",
    "2026-12-07_skupiny/grouped_run.py",
    "2026-12-07_kotva/anchor_common.py",
    "2026-12-07_kotva/anchor_run.py",
    "2026-12-07_usek/section_common.py",
    "2026-12-07_usek/section_run.py",
    "2026-12-07_spoj/spoj_text.py",
    "2026-12-07_spoj/spoj_common.py",
    "2026-12-07_spoj/spoj_run.py",
    "2026-12-07_spoj/spoj_more.py",
    "2026-12-07_spoj/spoj_more_run.py",
    "2026-12-08_dvojice/pair_common.py",
    "2026-12-08_dvojice/pair_run.py",
    "2026-12-08_hledani/staged_common.py",
    "2026-12-08_hledani/staged_readers.py",
    "2026-12-08_usek66/stretch_units.py",
    "2026-12-08_usek66/stretch_families.py",
    "2026-12-08_usek66/stretch_gate.py",
)
BOX_FILES = (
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
    "scripts/box/control/section_nulls.py",
    "scripts/box/control/line_nulls.py",
    "scripts/box/control/dealt_values.py",
    "scripts/box/plaintext/folded17.py",
    "scripts/box/wheel/rays.py",
    "scripts/box/wheel/dealt_items.py",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("run", "table", "register", "verdict", "texts"))
    parser.add_argument("--round", choices=ROUNDS, default="probe")
    parser.add_argument("--split", choices=units.SPLITS, default=MAIN)
    parser.add_argument("--times", type=int, default=1, help="the stretch laid that many times (plants only)")
    parser.add_argument("--families", nargs="*", default=list(families.FAMILIES))
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    parser.add_argument("--minutes", type=float, default=25.0)
    args = parser.parse_args()
    if args.what == "run":
        print(sources.banner([sources.page(name)[0] for name in ("f57r", "f66r", "f88v")]))
        jobs = [job for job in jobs_of(args.round, args.split, args.times, args.families) if args.only in job.cell]
        run(jobs, args.minutes)
    elif args.what == "table":
        table(args.split, args.times, args.families)
    elif args.what == "texts":
        texts(args.families, args.split)
    elif args.what == "register":
        for name in args.families:
            register(name, args.split)
    else:
        verdict(args.families, args.split)


@dataclasses.dataclass(frozen=True)
class Job:
    """A cell under the seeds: its texts, then the nulls in order, seed by seed (module, Control)."""

    family: str
    unit: str
    cell: str
    nulls: tuple[str, ...]
    manuscript: bool = False
    least_back: float | None = None
    seeds: tuple[int, ...] = SEEDS

    @property
    def readings(self) -> int:
        return len(self.seeds) * (1 + DRAWS * len(self.nulls))


def cells_of(family: str, unit: str) -> dict[str, object]:
    return {cell.name: cell for cell in families.FAMILIES[family].cells(unit)}


def unit_named(unit: str) -> str:
    """Enters the unit of a name (a split, laid or under a text variant: stretch_units.parsed) into the readers."""
    return units.unit_of(*units.parsed(unit))


def stored(path: Path) -> dict[tuple[str, str, int, str], dict]:
    if not path.exists():
        return {}
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    return {(row["family"], row["cell"], row["seed"], row["part"]): row for row in rows}


def above(value: float, nulls: list[float]) -> int:
    return int(sum(value > null for null in nulls))


def over_of(text: dict, null: dict) -> tuple[int, int]:
    return above(text["c"], null["c"]), above(text["e"], null["e"])


def judged(rows: dict, family: str, name: str, seed: int, nulls: tuple[str, ...]) -> dict:
    """
    A cell under a seed by the rows there are: `over` per null the draws under the text's C and E; `probe` (above
    every draw of `line`) and `read` (above every draw of every null) once they can be said.
    """
    text = rows.get((family, name, seed, "text"))
    if text is None:
        return {}

    out: dict = {"over": {}}
    for kind in nulls:
        null = rows.get((family, name, seed, kind))
        if null is not None:
            out["over"][kind] = over_of(text, null)
    under = any(found != (DRAWS, DRAWS) for found in out["over"].values())
    if "line" in out["over"]:
        out["probe"] = out["over"]["line"] == (DRAWS, DRAWS)
    elif text.get("back", 1.0) < LEAST_BACK:
        out["probe"] = False
    if under or out.get("probe") is False:
        out["read"] = False
    elif len(out["over"]) == len(nulls):
        out["read"] = True
    return out


def jobs_of(mode: str, split: str, times: int, names: list[str]) -> list[Job]:
    """
    The jobs a round still needs.

    Raises:
        ValueError: The manuscript on a stretch laid several times.
    """
    if mode == "manuscript" and times != 1:
        raise ValueError("a stretch laid several times is a check of the tool, not a text of the manuscript")

    unit = units.unit_of(split, times)
    out = []
    for name in names:
        family = families.FAMILIES[name]
        if mode == "manuscript":
            rows = stored(MANUSCRIPT)
            for cell in registered(name, split)["manuscript"]:
                plant = cells_of(name, unit)[cell]
                real = family.manuscript(plant).name
                nulls = family.nulls(plant)
                if any("read" not in judged(rows, name, real, seed, nulls) for seed in SEEDS):
                    out.append(Job(name, unit, cell, nulls, True))
            continue

        rows = stored(PLANTS)
        for cell, plant in cells_of(name, unit).items():
            nulls = family.nulls(plant)
            states = [judged(rows, name, cell, seed, nulls) for seed in SEEDS]
            probed = any(state.get("probe") is False for state in states) or all(state.get("probe") for state in states)
            if mode == "probe" and not probed:
                out.append(Job(name, unit, cell, ("line",), False, LEAST_BACK))
            through = all(state.get("probe") for state in states)
            decided = any(state.get("read") is False for state in states) or all("read" in state for state in states)
            if mode == "gate" and through and not decided:
                out.append(Job(name, unit, cell, tuple(kind for kind in nulls if kind != "line")))
    return out


def rows_of(job: Job, tick: Callable[[], None] | None = None) -> Iterator[dict]:
    """The rows of a job as they are computed: the texts, then null by null, seed by seed (module, Control)."""
    family = families.FAMILIES[job.family]
    plant = cells_of(job.family, unit_named(job.unit))[job.cell]
    cell = family.manuscript(plant) if job.manuscript else plant
    head = {
        "family": job.family,
        "of": "manuscript" if job.manuscript else "plant",
        "unit": job.unit,
        "cell": cell.name,
    }
    texts = {}
    for seed in job.seeds:
        began = time.monotonic()
        texts[seed] = family.text(cell, seed)
        yield head | {"seed": seed, "part": "text"} | texts[seed] | {"seconds": round(time.monotonic() - began, 1)}

        if tick is not None:
            tick()
    done = len(job.seeds)
    back = min(text.get("back", 1.0) for text in texts.values())
    alive = set(job.seeds) if job.least_back is None or back >= job.least_back else set()
    for kind in job.nulls:
        for seed in job.seeds:
            if seed not in alive:
                continue

            began = time.monotonic()
            null = family.null(cell, kind, seed, tick)
            done += DRAWS
            yield head | {"seed": seed, "part": kind} | null | {"seconds": round(time.monotonic() - began, 1)}

            if over_of(texts[seed], null) != (DRAWS, DRAWS):
                alive = alive - {seed} if job.manuscript else set()
    for _ in range(job.readings - done if tick is not None else 0):
        tick()


def target(row: dict) -> Path:
    return MANUSCRIPT if row["of"] == "manuscript" else PLANTS


def kept(row: dict) -> bool:
    """Appends a row to its file unless the file has it; says whether it was new."""
    path = target(row)
    if (row["family"], row["cell"], row["seed"], row["part"]) in stored(path):
        return False

    OUT.mkdir(parents=True, exist_ok=True)
    with path.open("a") as out:
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
    return True


def run(jobs: list[Job], minutes: float) -> None:
    started = time.monotonic()
    print(f"{len(jobs)} jobs to do", flush=True)
    for job in jobs:
        if time.monotonic() - started > minutes * 60:
            print("out of time, run again to go on", flush=True)
            return

        for row in rows_of(job):
            kept(row)
            print(
                f"{job.family} | {row['cell']} | seed {row['seed']} | {row['part']} | {row['seconds']:.0f} s",
                flush=True,
            )
    print("all jobs of this round done", flush=True)


def texts(names: list[str], split: str) -> None:
    """The text row of every registered manuscript cell computed here, beside the row the file has (module, Machines)."""
    unit = units.unit_of(split)
    rows = stored(MANUSCRIPT)
    same = other = 0
    for name in names:
        family = families.FAMILIES[name]
        for cell in registered(name, split)["manuscript"]:
            real = family.manuscript(cells_of(name, unit)[cell])
            for seed in SEEDS:
                here = family.text(real, seed)
                there = rows.get((name, real.name, seed, "text"))
                agree = there is not None and all(here[key] == there[key] for key in MEASURES)
                same += agree
                other += not agree
                had = "not in the file" if there is None else f"C {there['c']:.4f} E {there['e']:.4f}"
                print(
                    f"{name:<15}| {shown_name(real.name):<96} seed {seed} | here C {here['c']:.4f} E {here['e']:.4f}"
                    f" | file {had} | {'same' if agree else 'OTHER'}",
                    flush=True,
                )
    print(f"text rows the same here and in the file: {same}; other: {other}")


def diagnosis(text: dict) -> str:
    """For a plant whose key did not come back: `search` (the found key scores under the planted one) or `limit`."""
    if "key" not in text:
        return "no key score"
    found, planted = text["key"]
    return "search" if found < planted - SEARCH_GAP else "limit"


def cell_words(rows: dict, family: str, name: str, seed: int, state: dict) -> str:
    text = rows.get((family, name, seed, "text"))
    if text is None:
        return "not run"

    words = [f"C {text['c']:.3f} E {text['e']:.3f} held {text['held_letters']} learned {text['learned_letters']}"]
    if "back" in text:
        words.insert(0, f"back {text['back']:.2f}")
    if "hit_held" in text:
        words.append(f"settings hit {text['hit_learning']:.2f} / {text['hit_held']:.2f}")
    if "key" in text:
        why = f" ({diagnosis(text)})" if text.get("back", 1.0) < FOUND else ""
        words.append(f"key {text['key'][0]:.3f} planted {text['key'][1]:.3f}{why}")
    words += [f"{kind} {c}/{e}" for kind, (c, e) in state["over"].items()]
    if "read" in state:
        words.append(f"READ {state['read']}")
    return " | ".join(words)


def state_of(states: list[dict]) -> str:
    """Where a cell stands by its seeds: READ, the round it stopped at, or not through yet."""
    if any(not state for state in states):
        return "not run"
    if all(state.get("read") for state in states):
        return "READ"
    if any(state.get("probe") is False and "line" not in state["over"] for state in states):
        return "plant not back"
    if any(state.get("probe") is False for state in states):
        return "under line"
    if any(state.get("read") is False for state in states):
        return "under a null"
    return "in progress"


def table(split: str, times: int, names: list[str]) -> None:
    unit = units.unit_of(split, times)
    rows = stored(PLANTS)
    print(f"unit {unit}; search {families.SEARCH} (pair: its own), seeds {SEEDS}; rule: {READ_RULE}")
    print(
        "per cell and seed: letters back, C, E, held-out and learning letters, key score found / planted; where "
        f"under {FOUND} of the letters came back: search = found under planted by more than {SEARCH_GAP}, limit = "
        "not so; per null the draws under C / E\n"
    )
    counts = collections.Counter()
    for name in names:
        family = families.FAMILIES[name]
        for cell, plant in cells_of(name, unit).items():
            nulls = family.nulls(plant)
            states = [judged(rows, name, cell, seed, nulls) for seed in SEEDS]
            state = state_of(states)
            counts[name, state] += 1
            print(f"{name:<15}| {shown_name(cell):<100} {state}")
            for seed, found in zip(SEEDS, states):
                print(f"          seed {seed}: {cell_words(rows, name, cell, seed, found or {'over': {}})}")
    print("\ncells by family and state")
    for (name, state), count in sorted(counts.items()):
        print(f"   {name:<8} {state:<16} {count}")


def shown_name(cell: str) -> str:
    """The name of a cell without its unit, the text variant of the unit kept: "[merge] axis | ..."."""
    head, _, rest = cell.partition(" pages | ")
    words = head.split(" | ")[-1].rsplit(" ", 1)[0]
    variant = units.parsed(words)[2]
    return (f"[{variant}] " if variant else "") + rest


def file_shas() -> dict[str, str]:
    names = [f"workbench/b0/{name}" for name in WORKBENCH_FILES] + list(BOX_FILES)
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in names}


def registration_path(family: str, split: str) -> Path:
    side = "" if split == MAIN else "_learn_f66r"
    return OUT / f"registration_{family}{side}.json"


def register(name: str, split: str) -> None:
    """
    The registration of a family on a split before its manuscript run: the rule, the search, the cells whose plant
    is READ under both seeds, every other cell with where it stopped, the prints of the files and of the reading
    layer. A family with no cell that is READ gets no registration and no manuscript run.

    Raises:
        ValueError: A registration is already there, or a cell is still in a round.
    """
    path = registration_path(name, split)
    if path.exists():
        raise ValueError(f"{path.name} exists: move it aside as void with its reason, then register again")

    family = families.FAMILIES[name]
    unit = units.unit_of(split)
    rows = stored(PLANTS)
    states = {
        cell: state_of([judged(rows, name, cell, seed, family.nulls(plant)) for seed in SEEDS])
        for cell, plant in cells_of(name, unit).items()
    }
    unfinished = [cell for cell, state in states.items() if state in ("not run", "in progress")]
    if unfinished:
        raise ValueError(f"{name}: {len(unfinished)} cells are not through the gate: {unfinished[:2]}")

    passed = [cell for cell, state in states.items() if state == "READ"]
    if not passed:
        print(f"{name} on {unit}: no plant is READ, nothing to register")
        return

    body = {
        "name": f"f66r_stretch_all_readers, family {name}",
        "origin": ORIGIN,
        "fact_of_the_reader": family.fact,
        "reader": family.what + "; the finished modules as they are (stretch_families.py)",
        "question": f"Does the stretch read under this reader in the split {unit}?",
        "unit": {"name": unit, "pages": list(units.NAMES[unit]), "numbers": list(units.NUMBERS[unit])},
        "split": "the key is searched on the pages numbered 0, 2, ... and the pages numbered 1, 3, ... are read with it",
        "search": (
            "its own staged search, `search n` of its cell"
            if name == "pair"
            else f"staged_common, kind {families.SEARCH}; seed n searches with a generator seeded by one draw of the reader's and n"
        ),
        "seeds": list(SEEDS),
        "draws": DRAWS,
        "nulls": {cell: list(family.nulls(cells_of(name, unit)[cell])) for cell in passed},
        "read": READ_RULE,
        "machines": "the rows of the manuscript are computed on the pool; the text row of every cell is computed again on the building machine and compared (`texts`); a cell that reads or stands above 19 of 20 draws of `line` in both C and E is computed again there whole and both are reported (single draws of a null differ between machines)",
        "gate": f"a cell is run on the manuscript only when its plant is READ under both seeds; `line` of a plant is run when at least {LEAST_BACK} of its held-out letters came back under both seeds; under a seed a null is not run after one the text does not stand above",
        "verdict": {
            "reads": "a registered cell READ under both seeds",
            "no": "a registered cell not READ so",
            "undecided": "a cell whose plant is not READ: not run on the manuscript",
            "count": "every registered cell is reported, with the number of cells run; none is picked as the best",
        },
        "manuscript": passed,
        "undecided": {cell: state for cell, state in states.items() if state != "READ"},
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    path.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(f"{name}: registered {rule.registration_sha(body)}: {len(passed)} cells, {len(body['undecided'])} undecided")


def registered(name: str, split: str) -> dict:
    """
    The registration of a family, checked against the files as they are now; no cells when the family has none.

    Raises:
        ValueError: An edited registration, or a file or the reading layer changed since.
    """
    path = registration_path(name, split)
    if not path.exists():
        return {"manuscript": []}

    found = json.loads(path.read_text())
    if rule.registration_sha(found["registration"]) != found["sha256"]:
        raise ValueError(f"{path.name} was edited after it was written")

    changed = [file for file, sha in file_shas().items() if found["registration"]["files"].get(file) != sha]
    if changed:
        raise ValueError(f"changed since {path.name}: {', '.join(changed)}")
    if found["registration"]["sources"] != sources.fingerprint():
        raise ValueError("the reading layer changed since the registration")
    return found["registration"]


def verdict(names: list[str], split: str) -> None:
    """The verdict by the registrations, cell by cell."""
    unit = units.unit_of(split)
    rows = stored(MANUSCRIPT)
    plants = stored(PLANTS)
    print(f"unit {unit}; rule: {READ_RULE}\n")
    total = reads = 0
    for name in names:
        family = families.FAMILIES[name]
        registration = registered(name, split)
        if not registration["manuscript"]:
            print(f"{name}: no registered cell (no plant READ)\n")
            continue

        print(f"{name}: registration {rule.registration_sha(registration)}, {len(registration['manuscript'])} cells")
        for cell in registration["manuscript"]:
            plant = cells_of(name, unit)[cell]
            real = family.manuscript(plant).name
            nulls = family.nulls(plant)
            states = [judged(rows, name, real, seed, nulls) for seed in SEEDS]
            read = all(state.get("read") for state in states)
            total += 1
            reads += read
            print(f"   {real:<96} {'reads' if read else 'no'}")
            for seed, found in zip(SEEDS, states):
                print(f"        seed {seed}: {cell_words(rows, name, real, seed, found or {'over': {}})}")
                print(
                    f"        plant  : {cell_words(plants, name, cell, seed, judged(plants, name, cell, seed, nulls))}"
                )
        print()
    print(f"cells that read: {reads} of {total}")


if __name__ == "__main__":
    main()
