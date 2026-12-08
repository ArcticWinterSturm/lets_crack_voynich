"""
The plants of five finished readers (results of 5 and 7 Dec 2026) that their gates did not read: how many letters
the reader gave back, how many searched numbers the key has, how long the stretch is and which search the view uses.
An inventory of files of data/results, no reader runs here.

Question  were those plants unread because the key was not found (letters back low), or with the key found (letters
          back high and the battery still under its nulls)?
Measure   per unread plant: `back` (the share of held-out letters read as planted), the searched numbers (symbols /
          parameters) and classes, the learning and the held-out letters, the draws of `line` under the plant's C
          and E; a plant counts as read when C and E are above all 20 draws of every null written beside it.
Null      none (the nulls are those of the results).
Control   none: a listing.
Merged    nothing.

Run from data/:
    PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_hledani/inventory.py > results/2026-12-08_undecided_views_staged_search/inventory_run.txt
"""

from __future__ import annotations

import re
import json
import collections
from pathlib import Path
from dataclasses import dataclass

RESULTS = Path("results")
FOUND_FROM = 0.9
DRAWS = 20
SOURCES = (
    ("I419", "2026-12-05_homofon_reader", ("probe.jsonl", "gate.jsonl")),
    ("I421", "2026-12-07_grouped_edit_reader", ("probe.jsonl", "gate.jsonl")),
    ("I422", "2026-12-07_anchor_shift_reader", ("plant.jsonl", "plant_sum_doubled_e.jsonl")),
    ("I423", "2026-12-07_section_setting_reader", ("plant.jsonl",)),
    ("I428", "2026-12-07_anchor_over_words", ("plant.jsonl", "plant_addition.jsonl")),
)
RING_FAMILIES = ("C", "Q", "R")


def main() -> None:
    print("unread plants of the readers of 5 and 7 Dec 2026; back = share of held-out letters read as planted")
    print(f"key found = back >= {FOUND_FROM}; `over` = draws of `line` (of 20) under the plant's C / E\n")
    every = []
    for fact, folder, files in SOURCES:
        plants = [plant for name in files for plant in plants_of(fact, RESULTS / folder / name)]
        unread = [plant for plant in plants if not plant.read]
        every += unread
        print(f"== {fact} {folder}: {len(plants)} plants, {len(unread)} unread")
        for plant in sorted(unread, key=lambda one: (one.stretch(), one.cell)):
            print("   " + plant.line())
        print()

    print("== summary: unread plants by fact, stretch and whether the key was found")
    table = collections.Counter((plant.fact, plant.stretch(), plant.search, plant.cause()) for plant in every)
    for (fact, stretch, search, cause), count in sorted(table.items()):
        print(f"   {fact} | {stretch:<16} | {search:<34} | {cause:<22} | {count}")


def plants_of(fact: str, path: Path) -> list[Plant]:
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    if fact in ("I419", "I421"):
        return [staged_plant(fact, path.name, row) for row in rows]

    nulls = collections.defaultdict(dict)
    for row in rows:
        if row["part"] != "text":
            nulls[row["cell"]][row["part"]] = row
    return [parted_plant(fact, path.name, row, nulls[row["cell"]]) for row in rows if row["part"] == "text"]


def staged_plant(fact: str, file: str, row: dict) -> Plant:
    """
    A row of probe.jsonl / gate.jsonl (I419, I421), the nulls in the row: read by C and E over all draws of every
    null (the rule of the registrations; the stored `read` of I419 is the rule its gate replaced); a probe row has
    only the reader's own order.
    """
    stage, cell = row["cell"].split(" | ", 1)
    above = row["above"]
    numbers = row.get("symbols") or int(re.search(r"K(\d+)", cell).group(1))
    judged = [count for name, count in above.items() if name.split()[0] in ("c", "e")]
    read = all(count == DRAWS for count in judged) if judged else bool(row["order_passes"])
    return Plant(
        fact, file, f"{stage} | {cell}", "many_to_one.search", numbers, None, row["learned_letters"],
        row["held_letters"], row["back"], read, above.get("c line"), above.get("e line"),
    )  # fmt: skip


def parted_plant(fact: str, file: str, row: dict, nulls: dict[str, dict]) -> Plant:
    """A text row of plant*.jsonl (I422, I423, I428) with the null rows of its cell."""
    over = {
        name: (sum(row["c"] > one for one in null["c"]), sum(row["e"] > one for one in null["e"]))
        for name, null in nulls.items()
    }
    read = bool(over) and all(c == len(nulls[name]["c"]) == e for name, (c, e) in over.items())
    line = over.get("line", (None, None))
    profile = row.get("profile", {})
    return Plant(
        fact, file, row["cell"], search_of(fact, row["cell"]), row.get("parameters", profile.get("parameters")),
        profile.get("classes"), row["learned_letters"], row["held_letters"], row.get("back"), read, line[0], line[1],
    )  # fmt: skip


def search_of(fact: str, cell: str) -> str:
    if fact == "I423":
        return "additive_key.search + settings"

    family = cell.split(" | ")[1].split()[0]
    if fact == "I428" and family in RING_FAMILIES:
        return "many_to_one.search x ring tables"
    return "additive_key.search"


@dataclass(frozen=True)
class Plant:
    fact: str
    file: str
    cell: str
    search: str
    numbers: int | None
    classes: int | None
    learned: int
    held: int
    back: float | None
    read: bool
    c_over: int | None
    e_over: int | None

    def stretch(self) -> str:
        return re.search(r"(hand \d \d+ pages|f57r\+f66r|special|hand \d \d+ words)", self.cell).group(1)

    def cause(self) -> str:
        if self.back is None:
            return "back not written"
        return "key found, unread" if self.back >= FOUND_FROM else "key not found"

    def line(self) -> str:
        back = "  -  " if self.back is None else f"{self.back:.3f}"
        return (
            f"back {back} | numbers {self.numbers!s:>4} classes {self.classes!s:>4} | learned {self.learned:>4} "
            f"held {self.held:>4} | over C {self.c_over!s:>4} E {self.e_over!s:>4} | {self.search} | {self.cell}"
        )


if __name__ == "__main__":
    main()
