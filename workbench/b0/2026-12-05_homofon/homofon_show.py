"""
The show on words: line f66r.54 and the first paragraph of f57r (lines 1 to 5) word by word under the key of the
manuscript and, beside it, under the key of one null: word -> class -> letter.

Key       of a view of homofon_run.py's manuscript run, found again by the same search with the same seed on the
          learning pages of the hand; by default the view with the highest low z of that hand. The null is draw 0
          of `line` of the same cell (inner words of every line in a new order, searched anew).
Words     f66r and f57r are not pages of the hands the keys were found on: a key is class -> letter and reads any
          word whose class is one of its K; the other words are outside K (`.`). f57r + f66r as a text of their
          own are not read here: the gate does not pass at their length.
Letters   the seventeen of box.plaintext.folded17 as the search language laid them; the battery's solver relabels
          them, so they are classes of letters, not a claim that `a` is a.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_show.py > results/2026-12-05_homofon_reader/show_run.txt
"""

from __future__ import annotations

import argparse

import homofon_common as homofon
import homofon_run as runs
from box import sources
from box.control import streams
from box.plaintext import folded17

LINES = {"f66r": ("f66r.54",), "f57r": ("f57r.1", "f57r.2", "f57r.3", "f57r.4", "f57r.5")}


def best_cell(unit: str, rows: dict[str, dict], cells: list[runs.Cell]) -> runs.Cell:
    mine = [cell for cell in cells if cell.unit == unit and cell.name in rows]
    return max(mine, key=lambda cell: rows[cell.name].get("low_z", float("-inf")))


def keys_of(cell: runs.Cell) -> tuple[homofon.Read, homofon.Read]:
    """The key of the cell's text and of draw 0 of its `line` null, as homofon_run.measured finds them."""
    text, _ = runs.text_of(cell)
    model = folded17.trained(cell.language, folded17.held_out_text(cell.language))
    found = homofon.read(text, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, "text"))
    null = homofon.null_text(text, "line", cell.axis, streams.np_rng(homofon.SEED, cell.name, "line", 0))
    return found, homofon.read(null, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, "line", 0, "search"))


def letter(found: homofon.Read, label) -> str:
    number = found.letter_of(label)
    return "." if number is None else folded17.LETTERS[number]


def class_name(label) -> str:
    if isinstance(label[0], tuple):
        return f"{''.join(label[0])} + {label[1]}"
    return "".join(label)


def show(cell: runs.Cell, row: dict) -> None:
    found, null = keys_of(cell)
    print(f"\n== key of {cell.name}")
    print(f"   manuscript low z {row.get('low_z')}, read {row.get('read')}; the null is draw 0 of `line` of the same cell")
    for page, loci in LINES.items():
        for line in sources.page(page)[0].lines():
            if not line or line[0].locus not in loci:
                continue
            print(f"\n{line[0].locus}")
            print(f"  {'word':<14}{'class':<30}{'key':<5}null")
            mine, theirs = "", ""
            for word in line:
                label = homofon.label_of(tuple(word.readings()[0]), cell.axis)
                mine += letter(found, label)
                theirs += letter(null, label)
                print(f"  {word.written:<14}{class_name(label):<30}{letter(found, label):<5}{letter(null, label)}")
            print(f"  key : {mine}\n  null: {theirs}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.parse_args()
    registration = runs.registered()
    rows = runs.done(runs.OUT / "manuscript.jsonl")
    cells = runs.manuscript_cells(registration)
    print(sources.banner(sources.page("f66r"), sources.page("f57r")))
    for unit in ("hand 2", "hand 3"):
        cell = best_cell(unit, rows, cells)
        show(cell, rows[cell.name])


if __name__ == "__main__":
    main()
