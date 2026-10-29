"""
The seam rule undone everywhere: the table itself, rings 1 and 3 of f57v as entries 'end > rest', the three
writings of the opening, every line of leaf f66r and three ordinary pages of hands 1, 2 and 3.

How a word is undone and what the marks after a rest mean is said in glue.py. No null here; this is the text
with its glue taken off, to be looked at. The counts of verdicts are printed after every part.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > undo_run.txt
"""

from __future__ import annotations

import json
import glue
import label_pages
from pathlib import Path
from collections import Counter

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
ENDS = ("y", "n", "r", "l", "o", "s", "d", "m", "k", "p", "e")
FIRSTS = ("ch", "k", "p", "ckh", "cph", "a", "o", "l", "r", "e", "d", "y", "i", "s", "m", "n", "-")
ORDINARY = (("f8r", "1"), ("f78r", "2"), ("f108v", "3"))
SHOWN_LINES = 12


def main() -> None:
    table = glue.seam_table()
    print_table(table)

    print("\n\n########## rings of f57v as entries: end > rest")
    for name, ring in (("ring 3", glue.RING3), ("ring 1", glue.RING1), ("ring 4", glue.RING4)):
        print_ring(table, name, ring)

    print("\n\n########## the opening three times, and line f66r.51")
    for place, written in list(glue.OPENINGS.items()) + [("f66r.51", glue.LINE_51)]:
        undone = undo_line(table, written.split(), None)
        print(f"\n{place}: {written}")
        for one in undone:
            print(f"   {one.written:10} start {one.start or '-':3} table {one.best or '-':3} share of the written start {one.own:4.0%} of {one.total:5}  {one.verdict:8} > {one.shown()}")
        print("   left: " + " ".join(one.shown() for one in undone))

    print("\n\n########## leaf f66r, every line: sign | rests")
    signs = signs_of_lines()
    pages = label_pages.read()
    verdicts, first_by_sign = Counter(), Counter()
    for line in pages["f66r"].lines:
        if not line.kind.startswith("P"):
            continue

        words = ["".join(word) for word in line.words]
        undone = undo_line(table, words, None)
        verdicts.update(one.verdict for one in undone)
        sign = signs.get(line.locus, "")
        by_sign = glue.undo(table, sign, words[0]) if sign and not sign.isdigit() else None
        if by_sign is not None:
            first_by_sign[by_sign.verdict] += 1
        told = f"[sign as end: {by_sign.verdict}, table {by_sign.best or '-'}]" if by_sign is not None else ""
        print(f"{line.locus:8} {sign:4}| " + " ".join(one.shown() for one in undone) + f"   {told}")
    print(f"\nverdicts on the leaf: {dict(verdicts)}")
    print(f"first word of a line with the sign before the line as the end: {dict(first_by_sign)}")

    print("\n\n########## ordinary pages")
    for name, hand in ORDINARY:
        page = pages[name]
        verdicts = Counter()
        print(f"\n{name} (hand {page.hand}, wanted {hand}), first {SHOWN_LINES} lines of text")
        shown = 0
        for line in page.lines:
            if not line.kind.startswith("P") or not line.words:
                continue

            words = ["".join(word) for word in line.words]
            undone = undo_line(table, words, None)
            verdicts.update(one.verdict for one in undone)
            if shown < SHOWN_LINES:
                print(f"   {line.locus:9} " + " ".join(words))
                print(f"   {'':9} " + " ".join(one.shown() for one in undone))
                shown += 1
        print(f"   verdicts on the whole page: {dict(verdicts)}")


def print_table(table: dict) -> None:
    print("########## the seam table: after this end (row), before this first glyph of the rest (column), the commonest start, its share, the pairs")
    print("end   " + "".join(f"{first:>16}" for first in FIRSTS))
    for end in ENDS:
        cells = []
        for first in FIRSTS:
            cell = table.get((end, first), Counter())
            total = sum(cell.values())
            if total < glue.FLOOR:
                cells.append(f"{'.':>16}")
                continue

            best, times = cell.most_common(1)[0]
            cells.append(f"{best + ' ' + format(times / total, '.0%') + ' ' + str(total):>16}")
        print(f"-{end:4} " + "".join(cells))


def print_ring(table: dict, name: str, ring: str) -> None:
    listed = glue.items(ring)
    print(f"\n{name}")
    verdicts = Counter()
    entries = []
    for place, (item, is_mark) in enumerate(listed):
        if is_mark or len(glue.raw(item)) < 2:
            continue

        before, before_is_mark = listed[place - 1]
        one = glue.undo(table, before, item)
        verdicts[("after a mark: " if before_is_mark else "after a word: ") + one.verdict] += 1
        end = glue.merged(before)[-1]
        entries.append(f"{'[' + before + ']' if before_is_mark else before:>10}  -{end:4}> {one.shown():12} (written {item}, start {one.start or '-'}, table {one.best or '-'}, written start has {one.own:.0%} of {one.total})")
    print("\n".join("   " + entry for entry in entries))
    print(f"   verdicts: {dict(sorted(verdicts.items()))}")


def undo_line(table: dict, words: list[str], end: str | None) -> list[glue.Undone]:
    undone = []
    for word in words:
        undone.append(glue.undo(table, end, word))
        end = word
    return undone


def signs_of_lines() -> dict[str, str]:
    pack = json.loads(PACK.read_text())
    return {line["locus"]: line["sign"] for block in pack["leaf_project"] for line in block["lines"] if line["locus"].strip()}


if __name__ == "__main__":
    main()
