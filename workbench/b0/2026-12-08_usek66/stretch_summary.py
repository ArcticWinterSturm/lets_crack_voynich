"""
The tables of the result 2026-12-08_f66r_stretch_all_readers from its rows: per family and split where the plants
stopped, the ranges of the plants that were READ, the manuscript beside its nulls, the stretch laid several times,
and the seconds the stored rows took. Nothing is computed here but counts and ranges of what stretch_gate.py stored.

Question  none of its own.
Measure   counts of cells by state (stretch_gate.state_of); for plants not back the share where the found key
          scores under the planted one (search) or not (limit); ranges of C, E, letters back; for the manuscript
          per cell the draws of its first null (`line`; `stem` for grouped) under its C and E and their range.
Null      as stretch_gate.py.
Control   as stretch_gate.py.
Merged    what each reader merges.

Run from data/ (X as in stretch_gate.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_summary.py > results/2026-12-08_f66r_stretch_all_readers/summary_run.txt
"""

from __future__ import annotations

import collections

import numpy as np

import stretch_more  # noqa: F401
import stretch_gate as gate
import stretch_units as units
import stretch_families as families

LAID = (1, 2, 3)


def main() -> None:
    plants, manuscript = gate.stored(gate.PLANTS), gate.stored(gate.MANUSCRIPT)
    for split in units.SPLITS:
        unit = units.unit_of(split)
        print(f"== {unit}: the plants by family")
        print(
            f"{'family':<15}{'cells':>6}{'READ':>6}{'under a null':>14}{'under line':>12}{'not back':>10}{'open':>6}   not back: search / limit / no score"
        )
        for name in families.FAMILIES:
            counted(name, unit, plants)
        print()
    for split in units.SPLITS:
        unit = units.unit_of(split)
        print(
            f"== {unit}: the manuscript, cell by cell (C, E; draws of the first null of 20 under them; the range of the draws)"
        )
        for name in families.FAMILIES:
            judged_manuscript(name, unit, plants, manuscript)
        print()
    print("== the stretch laid K times (learn f57r + f88v): per family the cells that were sent, state by K")
    for name in families.FAMILIES:
        laid(name, plants)
    seconds = collections.Counter()
    for rows in (plants, manuscript):
        for row in rows.values():
            seconds[row["of"]] += row["seconds"]
    print(
        f"\nseconds of the stored rows: plants {seconds['plant'] / 3600:.1f} h, manuscript {seconds['manuscript'] / 3600:.1f} h"
    )


def states_of(name: str, unit: str, rows: dict) -> dict[str, tuple[str, list[dict]]]:
    family = families.FAMILIES[name]
    out = {}
    for cell, plant in gate.cells_of(name, unit).items():
        found = [gate.judged(rows, name, cell, seed, family.nulls(plant)) for seed in gate.SEEDS]
        out[cell] = gate.state_of(found), found
    return out


def counted(name: str, unit: str, rows: dict) -> None:
    states = states_of(name, unit, rows)
    counts = collections.Counter(state for state, _ in states.values())
    why = collections.Counter()
    for cell, (state, _) in states.items():
        if state != "plant not back":
            continue
        texts = [rows[name, cell, seed, "text"] for seed in gate.SEEDS]
        low = min(texts, key=lambda text: text.get("back", 1.0))
        why[gate.diagnosis(low)] += 1
    read = [
        rows[name, cell, seed, "text"] for cell, (state, _) in states.items() if state == "READ" for seed in gate.SEEDS
    ]
    ranges = ""
    if read:
        ranges = "   READ: " + ", ".join(
            f"{key} {min(text[key] for text in read):.2f} to {max(text[key] for text in read):.2f}"
            for key in ("back", "c", "e")
        )
    print(
        f"{name:<15}{len(states):>6}{counts['READ']:>6}{counts['under a null']:>14}{counts['under line']:>12}"
        f"{counts['plant not back']:>10}{counts['in progress'] + counts['not run']:>6}"
        f"   {why['search']} / {why['limit']} / {why['no key score']}{ranges}"
    )


def judged_manuscript(name: str, unit: str, plants: dict, manuscript: dict) -> None:
    family = families.FAMILIES[name]
    for cell, (state, _) in states_of(name, unit, plants).items():
        if state != "READ":
            continue
        plant = gate.cells_of(name, unit)[cell]
        real = family.manuscript(plant).name
        words = []
        for seed in gate.SEEDS:
            first = family.nulls(plant)[0]
            text, line = manuscript.get((name, real, seed, "text")), manuscript.get((name, real, seed, first))
            if text is None or line is None:
                words.append(f"seed {seed}: not run")
                continue
            over = gate.over_of(text, line)
            planted = plants[name, cell, seed, "text"]
            words.append(
                f"seed {seed}: C {text['c']:.3f} E {text['e']:.3f} over {over[0]}/{over[1]}"
                f" ({first} C {min(line['c']):.2f} to {max(line['c']):.2f}, E {min(line['e']):.2f} to {max(line['e']):.2f};"
                f" plant C {planted['c']:.2f} E {planted['e']:.2f})"
            )
        print(f"{name:<15}| {gate.shown_name(real):<82} {' | '.join(words)}")


def laid(name: str, rows: dict) -> None:
    by_axis: dict[str, dict[int, str]] = collections.defaultdict(dict)
    for times in LAID:
        unit = units.unit_of(gate.MAIN, times)
        for cell, (state, found) in states_of(name, unit, rows).items():
            if state == "not run":
                continue
            texts = [rows[name, cell, seed, "text"] for seed in gate.SEEDS if (name, cell, seed, "text") in rows]
            back = "/".join(f"{text.get('back', float('nan')):.2f}" for text in texts)
            learned = int(np.mean([text["learned_letters"] for text in texts]))
            by_axis[gate.shown_name(cell)][times] = f"{state} (back {back}, learned {learned})"
    for axis, states in by_axis.items():
        if len(states) > 1:
            print(f"{name:<15}| {axis}")
            for times, state in states.items():
                print(f"{'':<17}x{times}: {state}")


if __name__ == "__main__":
    main()
