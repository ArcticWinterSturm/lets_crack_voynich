"""
The show of the sieve on words: three lines of f66r with the words a filter reads marked, and what comes out of them
under the key of a hand; beside it the key of one null (draw 0 of `order` of the same cell).

Key       of a view of sieve_run.py's manuscript run, found again by the same search with the same seed on the
          stream of the filter over the learning pages of the hand. f66r is not a page of that hand: the key is
          class -> letter and reads any chosen word whose class is one of its K (`.` = chosen, outside K;
          `-` = not chosen by the filter, a guiding step under this axis).
Letters   classes of letters as the search language laid them (homofon_show.py).

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_show.py > results/2026-12-05_selection_sieve/show_run.txt
"""

from __future__ import annotations

import sieve_run
import sieve_common as sieve
import homofon_common as homofon
import homofon_show as shows
from box import sources
from box.control import streams
from box.plaintext import folded17

LOCI = ("f66r.54", "f66r.55", "f66r.56")


def keys_of(cell: sieve_run.Cell) -> tuple[homofon.Read, homofon.Read]:
    """The key of the cell's stream and of draw 0 of its `order` null, as sieve_run.measured finds them."""
    marks = sieve.marked(cell.unit, sieve_run.PAGES)
    found = sieve.filter_of(cell.filter, marks.text)
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    text = homofon.labelled(sieve.stream(marks.text, sieve.chosen(marks, found)), cell.axis)
    read = homofon.read(text, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, "text"))
    null, _ = sieve.order_null(text, streams.np_rng(homofon.SEED, cell.name, "null", 0))
    return read, homofon.read(null, cell.axis, model, streams.np_rng(homofon.SEED, cell.name, "order", 0, "search"))


def show(cell: sieve_run.Cell, row: dict) -> None:
    read, null = keys_of(cell)
    page = sieve.marked("f57r+f66r", 1)
    found = sieve.filter_of(cell.filter, sieve.marked(cell.unit, sieve_run.PAGES).text) if cell.filter != "after" else sieve.filter_of("after", page.text)
    print(f"\n== key of {cell.name}")
    print(f"   manuscript lowest z {row.get('low_z')}, READ {row.get('read')}; the null is draw 0 of `order` of the same cell")
    for line, opens in zip(page.text.pages[0].lines, page.opens[0]):
        if line[0].locus not in LOCI:
            continue
        print(f"\n{line[0].locus}")
        print(f"  {'word':<14}{'read by the filter':<20}{'class':<30}{'key':<5}null")
        mine, theirs = "", ""
        for at, (token, opened) in enumerate(zip(line, opens)):
            if found.mode == "after":
                picked = at > 0 and line[at - 1].units in found.types
            else:
                picked = sieve.holds(cell.filter, sieve.judged_units(token, opened, cell.filter))
            label = homofon.label_of(token.units, cell.axis)
            a = shows.letter(read, label) if picked else "-"
            b = shows.letter(null, label) if picked else "-"
            mine += a
            theirs += b
            print(f"  {token.written:<14}{'yes' if picked else 'no (step)':<20}{shows.class_name(label):<30}{a:<5}{b}")
        print(f"  key : {mine}\n  null: {theirs}")


def main() -> None:
    registration = sieve_run.registered()
    rows = sieve_run.runs.done(sieve_run.OUT / "manuscript.jsonl")
    print(sources.banner(sources.page("f66r")))
    for cell in sieve_run.cells("manuscript", False, registration["manuscript"]):
        if cell.unit == "hand 2" and cell.name in rows:
            show(cell, rows[cell.name])


if __name__ == "__main__":
    main()
