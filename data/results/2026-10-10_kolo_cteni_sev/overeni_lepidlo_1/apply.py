"""
Does the same come out as the proposal 'lepidlo' says, when its table and steps are applied by other hands?

Parts    built on: f66r.51 and the first half of ring 3; unseen, named by the proposal: f66r.50, the second half
         of ring 3, ring 1, f86v5.7, the other 30 lines of f66r, f8r, f78r, f108v; mine: the other faces of the
         two leaves (f57r, f66v), the rest of hand 5, the text of hand 4 and f115r (none of them in the table).
Tables   the full table of cells (what the reader's script used) and the nine lines the proposal words.
Printed  my line next to the claimed one wherever they differ; how many words carry the named start or rightly
         none, of how many checked; for the three ordinary pages the same with the table counted without the
         page; for the nine lines the words they judge otherwise than the cells.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > apply_run.txt
"""

from __future__ import annotations

import own
import claimed
import label_pages
from collections import Counter

MINE = (("f57r, f66v", ("f57r", "f66v")), ("hand 5 without f66r, f57r, f66v", ("f41r", "f41v", "f48r", "f48v")), ("hand 4, text", None), ("f115r", ("f115r",)))
ORDINARY = ("f8r", "f78r", "f108v")


def main() -> None:
    table = own.seam_table()
    cells = lambda end, first: own.named_by_cells(table, end, first)
    nine = own.named_by_nine_lines
    pages = label_pages.read()
    print_table_size(table)

    print("\n########## 1. the leaf f66r and f86v5.7, cells: my line and the claimed one where they differ")
    leaf = {line.locus: ["".join(word) for word in line.words] for line in pages["f66r"].lines if line.kind.startswith("P")}
    leaf["f86v5.7"] = next(["".join(word) for word in line.words] for line in pages["f86v5"].lines if line.locus == "f86v5.7")
    differing = 0
    for locus, words in leaf.items():
        mine = " ".join(one.shown() for one in own.undo_line(cells, words))
        if mine != claimed.LINES[locus]:
            differing += 1
            print(f"   {locus:8} mine    {mine}\n   {'':8} claimed {claimed.LINES[locus]}")
            print(f"   {'':8} with the paragraph letter taken off by hand: {' '.join(one.shown() for one in own.undo_line(cells, [words[0][1:]] + words[1:]))}")
    print(f"   lines that differ: {differing} of {len(leaf)}")

    for name, loci in (("built on: f66r.51", ("f66r.51",)), ("unseen: f66r.50", ("f66r.50",)), ("unseen: f86v5.7", ("f86v5.7",)), ("unseen: the other 30 lines of f66r", tuple(locus for locus in leaf if locus not in ("f66r.50", "f66r.51", "f86v5.7"))), ("the whole leaf f66r", tuple(locus for locus in leaf if locus != "f86v5.7"))):
        print_counts(name, [one for locus in loci for one in own.undo_line(cells, leaf[locus])], [one for locus in loci for one in own.undo_line(nine, leaf[locus])])
    print(f"   claimed for the leaf: {claimed.LEAF_COUNTS}")

    print("\n########## 2. the rings as entries 'end > rest', cells")
    for name, ring, said in (("ring 3, first half (built on)", claimed.RING3, claimed.RING3_FIRST_ENTRIES), ("ring 3, second half", claimed.RING3, claimed.RING3_SECOND_ENTRIES), ("ring 1", claimed.RING1, claimed.RING1_ENTRIES)):
        entries = [f"{'[' + before + ']' if is_mark else own.glyphs(before, True)[-1]} > {one.shown()}" for before, is_mark, one in own.undo_ring(cells, ring)]
        half = len(claimed.RING3_FIRST_ENTRIES.split(" | "))
        if name.startswith("ring 3"):
            entries = entries[:half] if "first" in name else entries[half:]
        mine = " | ".join(entries)
        print(f"   {name}: {'the same as claimed' if mine == said else 'DIFFERS'}")
        if mine != said:
            print(f"      mine    {mine}\n      claimed {said}")
    for name, ring in (("ring 1", claimed.RING1), ("ring 3", claimed.RING3), ("ring 4", claimed.RING4)):
        print_ring_counts(name, own.undo_ring(cells, ring), own.undo_ring(nine, ring))
    print(f"   claimed: {claimed.RING_COUNTS}")

    print("\n########## 3. the three ordinary pages (they are IN the table): cells, cells counted without the page, nine lines")
    for name in ORDINARY:
        lines = [["".join(word) for word in line.words] for line in pages[name].lines if line.kind.startswith("P") and line.words]
        out = own.seam_table(without=frozenset({name}))
        without = lambda end, first: own.named_by_cells(out, end, first)
        inside = own.fits([one for words in lines for one in own.undo_line(cells, words)])
        outside = own.fits([one for words in lines for one in own.undo_line(without, words)])
        lined = own.fits([one for words in lines for one in own.undo_line(nine, words)])
        print(f"   {name:6} hand {pages[name].hand}: cells {inside[0]} of {inside[1]} ({inside[0] / inside[1]:.0%}), claimed {claimed.PAGE_COUNTS[name]}; without the page {outside[0]} of {outside[1]} ({outside[0] / outside[1]:.0%}); nine lines {lined[0]} of {lined[1]} ({lined[0] / lined[1]:.0%})")

    print("\n########## 4. parts of my own choice, none of them in the table")
    for name, chosen in MINE:
        names = chosen or tuple(page for page in pages if pages[page].hand == "4")
        lines = [["".join(word) for word in line.words] for page in names for line in pages[page].lines if line.kind.startswith("P") and line.words]
        print_counts(name, [one for words in lines for one in own.undo_line(cells, words)], [one for words in lines for one in own.undo_line(nine, words)])
    for page in ("f57r", "f66v"):
        print(f"\n   {page}, hand {pages[page].hand}, every line: written, then undone")
        for line in pages[page].lines:
            if line.kind.startswith("P") and line.words:
                words = ["".join(word) for word in line.words]
                print(f"      {line.locus:9} {' '.join(words)}\n      {'':9} {' '.join(one.shown() for one in own.undo_line(cells, words))}")

    print("\n########## 5. where the nine lines judge a word of the leaf f66r otherwise than the cells")
    judged = Counter()
    for locus, words in leaf.items():
        if locus == "f86v5.7":
            continue

        for by_cells, by_lines in zip(own.undo_line(cells, words), own.undo_line(nine, words)):
            if by_cells.verdict != by_lines.verdict:
                judged[f"cells {by_cells.verdict}, nine lines {by_lines.verdict}"] += 1
                print(f"   {locus:8} {by_cells.written:12} cells: {by_cells.verdict:8} named {by_cells.names}   nine lines: {by_lines.verdict:8} named {by_lines.names}")
    print(f"   {dict(judged)}")


def print_table_size(table: own.Table) -> None:
    kept = {cell: seen for cell, seen in table.items() if sum(seen.values()) >= own.FLOOR}
    names = Counter(seen.most_common(1)[0][0] for seen in kept.values())
    close = sum(1 for seen in kept.values() if len(seen) > 1 and seen.most_common(2)[0][1] - seen.most_common(2)[1][1] <= 0.1 * sum(seen.values()))
    print("########## 0. the table")
    print(f"   pairs {sum(sum(seen.values()) for seen in table.values())}; cells met {len(table)}; cells with at least {own.FLOOR} pairs {len(kept)}; what they name: {dict(names)}")
    print(f"   cells where the two commonest starts are within ten points of each other: {close}")
    print(f"   the nine lines of the proposal hold {sum(len(line) for line in own.NINE_LINES.values()) + 1} entries (the bench line counted once)")


def print_counts(name: str, by_cells: list[own.Undone], by_lines: list[own.Undone]) -> None:
    fit, checked = own.fits(by_cells)
    lined = own.fits(by_lines)
    verdicts = Counter(one.verdict for one in by_cells)
    print(f"   {name}: cells {fit} of {checked} ({fit / checked:.0%}) {dict(verdicts)}; nine lines {lined[0]} of {lined[1]} ({lined[0] / lined[1]:.0%})")


def print_ring_counts(name: str, by_cells: list, by_lines: list) -> None:
    told = []
    for label, entries in (("cells", by_cells), ("nine lines", by_lines)):
        marks = own.fits([one for _, is_mark, one in entries if is_mark])
        words = own.fits([one for _, is_mark, one in entries if not is_mark])
        told.append(f"{label}: after a mark {marks[0]} of {marks[1]}, after a word {words[0]} of {words[1]}")
    print(f"   {name}: " + "; ".join(told))


if __name__ == "__main__":
    main()
