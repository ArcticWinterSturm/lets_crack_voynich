"""
The stretch f66r + f57r + f88v under the anchor-and-shift reader (I422, axis `sum near`, the anchor from the wheel)
in other splits than the one that left 87 held-out letters: more held-out text without inventing any.

Question  the key of a plant on f66r comes back whole and 87 letters of f57r are too few for the battery; does a
          split with more held-out letters let the plant be read, and then, does the manuscript read?
Splits    the reader learns on the 1st and 3rd page of a unit and reads the 2nd (anchor_common, Split):
            f66r>f88v        learn f66r, read f88v
            f57r+f88v>f66r   learn f57r and f88v, read f66r
            f66r+f57r>f88v   learn f66r and f57r, read f88v
            f66r+f88v>f57r   learn f66r and f88v, read f57r
          A key learned and read on the same pages is not a held-out reading and is not here.
Measure   letters back (plants), C and E of the battery on the held-out page, the draws (of 20) of every null of
          the axis under them. READ = C and E above all 20 draws of every null, under both seeds of the search.
Null      `line`, `adjust`, `r2_order` of anchor_run.py, every draw searched anew with the same search; the nulls
          after `line` are run only when C and E stand above every draw of `line`.
Control   the plant of the same split and axis, before the manuscript: a split is run on the manuscript only when
          its plant is READ under both seeds (staged_special.py register writes that down first).
Merged    what anchor_common says.

Run from data/ (W=../workbench/b0, X as in staged_gate.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_special.py plant --split "f57r+f88v>f66r" >> results/2026-12-08_undecided_views_staged_search/special_plant_run.txt
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_special.py register
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_special.py manuscript > results/2026-12-08_undecided_views_staged_search/special_manuscript_run.txt
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_special.py show --split "f57r+f88v>f66r" --rules tall > results/2026-12-08_undecided_views_staged_search/special_show_tall_run.txt
`register` reads the plants from special_plant_run.txt and writes registration_special.json; `manuscript` runs the
registered cells and nothing else; `show` lists the held-out page and f57r line by line under the key of seed 1.
"""

from __future__ import annotations

import re
import json
import hashlib
import argparse
import datetime
import collections

import anchor_run
import anchor_show
import staged_gate as gate
import staged_common as staged
import anchor_common as anchor
import homofon_common as homofon
from box import sources
from box.control import rule
from box.plaintext import folded17

SPLITS = {
    "f66r>f88v": ("f66r", "f88v"),
    "f57r+f88v>f66r": ("f57r", "f66r", "f88v"),
    "f66r+f57r>f88v": ("f66r", "f88v", "f57r"),
    "f66r+f88v>f57r": ("f66r", "f57r", "f88v"),
}
AXES = {rule: anchor.Axis("sum", "near", False, rule) for rule in ("tall", "first", "last")}
NULLS = ("line", "adjust", "r2_order")
PLANTS = gate.OUT / "special_plant_run.txt"
REGISTRATION = gate.OUT / "registration_special.json"
OWN_FILES = ("workbench/b0/2026-12-08_hledani/staged_special.py", "workbench/b0/2026-12-07_kotva/anchor_show.py")
PLANT_LINE = re.compile(
    r"^(\S+) \d pages \| sum near anchor (\w+) bare common \| latin \| plant .* \| seed (\d) .* READ (True|False)$"
)
SHOWN_PAGES = ("f66r", "f57r")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("plant", "register", "manuscript", "show"))
    parser.add_argument("--split", choices=tuple(SPLITS))
    parser.add_argument("--rules", nargs="*", default=list(AXES))
    parser.add_argument("--banner", action="store_true")
    args = parser.parse_args()
    if args.what == "register":
        register()
        return

    if args.banner or args.what != "plant":
        print(sources.banner([sources.page(name)[0] for name in ("f66r", "f57r", "f88v")]))
        print("over = draws (of 20) under the text's C / E, null by null\n")
    if args.what == "manuscript":
        registration = registered()
        print(f"registration {rule.registration_sha(registration)}; rule: {registration['read']}")
        for entry in registration["manuscript"]:
            for seed in gate.SEEDS:
                print(measured(cell_of(entry["split"], entry["rule"], False), seed), flush=True)
    elif args.what == "show":
        for name in args.rules:
            show(cell_of(args.split, name, False))
    else:
        for name in args.rules:
            for seed in gate.SEEDS:
                print(measured(cell_of(args.split, name, True), seed), flush=True)


def cell_of(split: str, name: str, plant: bool) -> anchor_run.Cell:
    homofon.UNITS[split] = SPLITS[split]
    return anchor_run.Cell(split, len(SPLITS[split]), AXES[name], "latin", plant)


def measured(cell: anchor_run.Cell, seed: int) -> str:
    """One cell under one seed: the text, `line`, and the other nulls when the text stands above every draw of it."""
    over = {}
    with staged.searching(gate.SEARCH, seed):
        text = anchor_run.text_row(cell)
        for kind in NULLS:
            null = anchor_run.null_row(cell, kind)
            over[kind] = tuple(gate.above(text[key], null[key]) for key in gate.MEASURES)
            if over[kind] != (gate.DRAWS, gate.DRAWS):
                break
    read = len(over) == len(NULLS) and all(found == (gate.DRAWS, gate.DRAWS) for found in over.values())
    back = f" | back {text['back']:.2f}" if "back" in text else ""
    nulls = " ".join(f"{kind} {c}/{e}" for kind, (c, e) in over.items())
    return (
        f"{cell.name} | seed {seed} | letters {text['learned_letters']} learned {text['held_letters']} held{back}"
        f" | C {text['c']:.3f} E {text['e']:.3f} unread {text['unread']:.3f} | over {nulls} | READ {read}"
    )


if __name__ == "__main__":
    main()


def plants() -> dict[tuple[str, str], dict[int, bool]]:
    """Per split and rule of the anchor, per seed, whether special_plant_run.txt says the plant was READ."""
    out: dict = collections.defaultdict(dict)
    for line in PLANTS.read_text().splitlines():
        found = PLANT_LINE.match(line)
        if found is not None:
            out[found.group(1), found.group(2)][int(found.group(3))] = found.group(4) == "True"
    return dict(out)


def file_shas() -> dict[str, str]:
    return gate.file_shas() | {name: hashlib.sha256((gate.REPO / name).read_bytes()).hexdigest() for name in OWN_FILES}


def register() -> None:
    """
    The registration of the splits before the manuscript.

    Raises:
        ValueError: A registration is already there.
    """
    if REGISTRATION.exists():
        raise ValueError(f"{REGISTRATION.name} exists: move it aside as void with its reason, then register again")

    judged = plants()
    passed = {key: seeds for key, seeds in judged.items() if set(seeds) == set(gate.SEEDS) and all(seeds.values())}
    body = {
        "name": "undecided_views_staged_search, the stretch f66r + f57r + f88v",
        "origin": "re-run of undecided views with the staged search, I431",
        "question": "Does the stretch f66r + f57r + f88v read under the anchor-and-shift reader (I422, axis `sum near`, the anchor from the wheel, rules tall / first / last) in a split that holds out enough text for the battery?",
        "splits": {name: f"learn on the 1st and 3rd of {pages}, read the 2nd" for name, pages in SPLITS.items()},
        "search": "staged_common, kind "
        + gate.SEARCH
        + ": the additive key annealed from a hot start; seeds "
        + str(list(gate.SEEDS)),
        "nulls": list(NULLS),
        "read": f"C and E above all {gate.DRAWS} draws of every null (line, adjust, r2_order), under both seeds of the search",
        "cells": "a cell is a split and a rule of the anchor; the splits stand for the two hands of the longer stretches: a split is another choice of the learning pages, not another text",
        "gate": "a cell is run on the manuscript only when its plant is READ under both seeds",
        "verdict": {
            "reads": "a registered cell READ under both seeds; a rule of the anchor reads on the stretch only when every registered split of it reads",
            "no": "a registered cell not READ so",
            "count": "every registered cell is reported, with the number of cells run; none is picked as the best",
            "tight": "a cell that passes with the lowest draw of a null within the spread of the plant's own margin is said to pass narrowly",
        },
        "plants": {f"{split} | {name}": seeds for (split, name), seeds in sorted(judged.items())},
        "manuscript": [{"split": split, "rule": name} for split, name in sorted(passed)],
        "files": file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(f"registered {rule.registration_sha(body)}: {len(body['manuscript'])} cells of {len(judged)} plants")


def registered() -> dict:
    """
    The registration, checked against the files as they are now.

    Raises:
        ValueError: No registration, an edited one, or a file or the reading layer changed since.
    """
    if not REGISTRATION.exists():
        raise ValueError("no registration: run `register` after the plants")

    kept = json.loads(REGISTRATION.read_text())
    if rule.registration_sha(kept["registration"]) != kept["sha256"]:
        raise ValueError("the registration was edited after it was written")

    changed = [name for name, sha in file_shas().items() if kept["registration"]["files"].get(name) != sha]
    if changed:
        raise ValueError(f"changed since the registration: {', '.join(changed)}")
    if kept["registration"]["sources"] != sources.fingerprint():
        raise ValueError("the reading layer changed since the registration")
    return kept["registration"]


def show(cell: anchor_run.Cell) -> None:
    """
    Every line of f66r and f57r word by word under the key of seed 1 of a registered cell, beside the key of draw
    0 of the null `line` (anchor_show.shown). The page the split learns on is read with its own key there.
    """
    registration = registered()
    if {"split": cell.unit, "rule": cell.axis.anchor} not in registration["manuscript"]:
        raise ValueError(f"{cell.name} is not a registered cell")

    with staged.searching(gate.SEARCH, 1):
        found, null = anchor_show.key_of(cell, False), anchor_show.key_of(cell, True)
        latin = anchor_show.solver_letters(found)
    print(f"cell: {cell.name}; learned on {found.learned_letters} words, {len(found.numbering.number)} parameters")
    print("alphabet on the row, places 1..17: " + " ".join(folded17.LETTERS[letter] for letter in found.key.sigma))
    held = SPLITS[cell.unit][1]
    for page in SHOWN_PAGES:
        print(f"\n{page} ({'HELD OUT' if page == held else 'a learning page: read with the key searched on it'})")
        for tokens in anchor_show.lines_of(page, None, 10**6):
            anchor_show.shown(tokens, cell, found, null, latin)
