"""
The registration of staged_gate.py for a PART of the undecided views (the families whose gate is through), written
before their run on the manuscript; the views outside the part, and those the gate did not finish, are written down
with where they stand and are not run. staged_gate.py reads this registration as its own (manuscript, verdict).

Question  none of its own; it carries staged_gate.py.
Measure   as staged_gate.py.
Null      as staged_gate.py.
Control   as staged_gate.py: only a view whose plant is READ in every unit under both seeds is registered.
Merged    what each reader merges.

Run from data/ (W=../workbench/b0, X as in staged_gate.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_scope.py register --families A C R Q
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_scope.py register --families B S --file registration_b_s.json
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_scope.py bundle --file registration_b_s.json --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_scope.py verdict --file registration_b_s.json > results/2026-12-08_undecided_views_staged_search/verdict_b_s_run.txt
A second part gets a registration file of its own (--file); `bundle` and `verdict` are those of staged_pool.py and
staged_gate.py read with that file.
"""

from __future__ import annotations

import json
import argparse
import datetime
import dataclasses
from pathlib import Path

import staged_pool
import staged_gate as gate
import staged_common as staged
from box import sources
from box.control import rule

SCOPE_FACTS = ("I428", "I428+")
OPEN = ("not run", "in progress")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("register", "bundle", "verdict"))
    parser.add_argument("--families", nargs="+", help="the families of I428 the registration is for")
    parser.add_argument("--file", default=gate.REGISTRATION.name, help="the registration file of the part")
    parser.add_argument("--out", type=Path, help="bundle: the folder of the packed script")
    parser.add_argument("--name", default="hledani_rukopis_2", help="bundle: the name of the packed script")
    parser.add_argument("--minutes", type=float, default=40.0)
    args = parser.parse_args()
    gate.REGISTRATION = gate.OUT / args.file
    if args.what == "register":
        register(tuple(args.families))
    elif args.what == "bundle":
        staged_pool.bundle("manuscript", args.minutes, "", list(gate.FACTS), [], args.out / f"{args.name}.py", None)
    else:
        gate.verdict()


def family_of(view: gate.View) -> str:
    return view.name.split(" | ")[1].split()[0]


def register(families: tuple[str, ...]) -> None:
    """
    The registration of the views of `families` before the manuscript.

    Raises:
        ValueError: A registration is already there, or a view of the families is still in a round.
    """
    if gate.REGISTRATION.exists():
        raise ValueError(f"{gate.REGISTRATION.name} exists: move it aside as void with its reason, then register again")

    rows = gate.stored(gate.OUT / "plant.jsonl")
    states = {view: gate.state_of(view, rows)[0] for view in gate.views()}
    mine = {view for view in states if view.fact in SCOPE_FACTS and family_of(view) in families}
    waiting = [view.name for view in mine if states[view] in OPEN]
    if waiting:
        raise ValueError(f"{len(waiting)} views of the families are not through the gate: {waiting[:3]}")

    body = {
        "name": "undecided_views_staged_search",
        "origin": "re-run of undecided views with the staged search, I431",
        "question": "Do the views of the anchor-over-words readers (I428) whose plants were not read in every unit become decidable when the key is searched from a hot start, and do hand 2 and hand 3 read under them?",
        "scope": f"families {' '.join(families)} of I428 and its addition; the other undecided views are listed under `undecided` with where they stand and are not run under this registration",
        "readers": "the finished modules as they are (spoj_run, spoj_more_run): cells, plants with the same seeds, nulls, split and battery; only the search is exchanged (staged_common.searching)",
        "search": {
            "kind": gate.SEARCH,
            "many_to_one": "many_to_one_groups.staged_search over the same chains, one group, the caller's budget with the start and end below and three times the temperatures",
            "additive_key": "the additive key annealed from a random key (Stream.climb) from the start to the end below, the ascent, the kicks, the best of the budget's restarts by the score; no stage of free letters",
            "hot": staged.HOT,
            "cold": staged.COLD,
            "heats_times": staged.HEATS_TIMES,
            "staged": dataclasses.asdict(staged.STAGED),
            "seeds": list(gate.SEEDS),
            "seed_rule": "seed 1 searches with the reader's generator; seed 2 with a generator seeded by one draw of it and 2: the text and the draws of a null are the same",
            "draws": gate.DRAWS,
        },
        "read": gate.READ_RULE,
        "gate": f"rounds: text; `line` when letters back >= {gate.FOUND} in every cell of the view under both seeds; the other nulls when every cell stands above every draw of `line`; unlocked = every cell READ under both seeds",
        "verdict": {
            "reads": "a registered view READ in every unit under both seeds",
            "no": "a registered view not READ so",
            "undecided": "a view that is not unlocked: not run on the manuscript",
            "views": "a view that reads is reported with the count of views beside it, not picked as the best",
        },
        "manuscript": [
            {"fact": view.fact, "view": view.name, "cells": list(view.cells)}
            for view in sorted(mine, key=lambda one: (one.fact, one.name))
            if states[view] == "unlocked"
        ],
        "undecided": {
            f"{view.fact} | {view.name}": state
            for view, state in states.items()
            if view not in mine or state != "unlocked"
        },
        "files": gate.file_shas(),
        "sources": sources.fingerprint(),
        "time_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }
    gate.REGISTRATION.write_text(
        json.dumps({"sha256": rule.registration_sha(body), "registration": body}, ensure_ascii=False, indent=1) + "\n"
    )
    print(
        f"registered {rule.registration_sha(body)}: {len(body['manuscript'])} views, {len(body['undecided'])} undecided"
    )


if __name__ == "__main__":
    main()
