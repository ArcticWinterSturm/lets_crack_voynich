"""
What the free choices of the proposal 'A rest is a pair of places' do, counted.

1. The glue. Step 1 takes the start off every word that has one. For every word of the six parts: the start
   as written, and the start the seam table names after the end of the item before it (a mark or a word; the
   last sign of a group of marks, as the premise reads it) and before the first sign of the rest.
       glue     a start is taken off and it is the one the table names
       noted    a start is taken off and the table names another one
       bare     no start and the table names none
       missing  no start and the table names one
       unknown  the cell has fewer than CELL_FLOOR pairs in the text (or the end is a sign the text never ends on)
       first    nothing stands before the word
   The marks themselves: how many items of the parts are marks, which the reading leaves out.
2. The size of the table. Tables from 19 rests in a row anywhere in the book: how many entries they have and
   how many of the proposal's 56 unseen rests they read whole, by size of the table.
3. Part against part: a table made from all rests of one part, the rests of another part read with it.
4. The run of e against the tail (rests of one unit, form 'clean', hands 1, 2 and 3): the share of rests with
   no e for the commonest tails.
5. Leaf f66r, text lines: rests, units, different pairs (head, tail).
6. My parser against the pattern on the string, as the reader ran it: rests of the book cut differently.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > choices_run.txt
"""

from __future__ import annotations

import re
import lep
import random
import control
import statistics
import word_parts
import label_pages
from collections import Counter

SEED = 20261011
WINDOWS = 4000
CELL_FLOOR = 5
STRING_PATTERN = re.compile(r"((?:ch|sh)?(?:ckh|cth|cph|cfh|k|t|p|f)?(?:ch|sh)?)(e{0,3})((?:o|a)?i{0,3}d?(?:n|r|l|m|s)?y?)")
RINGS = {"ring 3, first half": lep.RING3_FIRST_HALF, "ring 3, second half": lep.RING3_SECOND_HALF, "ring 1": lep.RING1}
RING_BEFORE = {"ring 3, first half": "[v]", "ring 3, second half": "eeety", "ring 1": "saiin"}


def main() -> None:
    rng = random.Random(SEED)
    glue_step()
    table_size(rng)
    part_against_part()
    run_against_tail()
    leaf()
    parser_against_string()


def glue_step() -> None:
    print("########## 1. the glue: the start taken off against the start the seam table names")
    cells = control.Glue().cells
    lines = {line.locus: ["".join(word) for word in line.words] for name in ("f66r", "f86v5") for line in label_pages.read()[name].lines}
    rows = {}
    for name, ring in RINGS.items():
        items = [RING_BEFORE[name]] + ring.split()
        rows[name] = [(items[place - 1].strip("[]"), item) for place, item in enumerate(items) if place and not item.startswith("[") and len(lep.glyphs(item)) > 1]
    rows["f66r.51"] = list(zip([None] + lines["f66r.51"], lines["f66r.51"]))
    for locus in ("f66r.50", "f86v5.7"):
        words = [lines[locus][0][1:]] + lines[locus][1:]
        rows[locus] = list(zip([None] + words, words))
    total = Counter()
    marks = 0
    for name in lep.BUILT + lep.UNSEEN:
        told = []
        for before, word in rows[name]:
            verdict, named = judged(cells, before, word)
            total[verdict] += 1
            start = "".join(word_parts.split(lep.glyphs(word))[0])
            told.append(f"{word}:{start or '-'}/{named}={verdict}")
        marks += sum(item.startswith("[") for item in RINGS.get(name, "").split())
        print(f"   {name:20} " + "  ".join(told))
    taken = sum(bool(word_parts.split(lep.glyphs(word))[0]) for name in lep.BUILT + lep.UNSEEN for _, word in rows[name])
    print(f"   all 75 words: {dict(total)}")
    print(f"   a start is taken off {taken} words; the table names that start at {total['glue']} of them; taken off against the table {total['noted']}, left bare against the table {total['missing']}, with no cell or nothing before {total['unknown'] + total['first']}")
    print(f"   marks among the items of rings 1 and 3: {marks}; the reading leaves all of them out; the paragraph letter p is taken off 2 first words")


def judged(cells: dict, before: str | None, word: str) -> tuple[str, str]:
    start, core, ending = word_parts.split(lep.merged(lep.glyphs(word)))
    written = "".join(start)
    if before is None:
        return "first", "?"

    end = lep.merged(lep.glyphs(before))[-1]
    cell = cells.get((end, (core + ending)[0]), Counter())
    if any(char.isdigit() for char in before) or sum(cell.values()) < CELL_FLOOR:
        return "unknown", "?"

    named = cell.most_common(1)[0][0]
    if written:
        return ("glue" if written == named else "noted"), named or "-"

    return ("bare" if not named else "missing"), named or "-"


def table_size(rng: random.Random) -> None:
    print("\n########## 2. tables from 19 rests in a row anywhere in the book (hands 1, 2 and 3), by their size, on the proposal's 56 unseen rests")
    parts = lep.parts()
    unseen = [lep.merged(lep.rest_of(word)) for name in lep.UNSEEN for word in parts[name]]
    text = [lep.merged(lep.rest_of(word)) for _, word in lep.book_words("123")]
    by_size: dict[int, list[int]] = {}
    for _ in range(WINDOWS):
        place = rng.randrange(len(text) - control.BUILT_SIZE)
        heads, tails = control.table_from(text[place : place + control.BUILT_SIZE])
        by_size.setdefault(len(heads) + len(tails), []).append(control.whole(unseen, heads, tails))
    sizes = [size for size, counts in by_size.items() for _ in counts]
    print(f"   entries of such a table: mean {statistics.mean(sizes):.1f}, from {min(sizes)} to {max(sizes)}; the proposal's table has 18; tables with at least 18 entries: {sum(size >= 18 for size in sizes) / len(sizes):.1%}")
    for low, high in ((0, 11), (12, 14), (15, 17), (18, 20), (21, 99)):
        counts = [count for size, some in by_size.items() if low <= size <= high for count in some]
        if counts:
            print(f"   {low:2} to {high:2} entries: {len(counts):5} tables, unseen rests read whole mean {statistics.mean(counts):.1f}, at least 39 in {sum(count >= 39 for count in counts) / len(counts):.1%}")


def part_against_part() -> None:
    print("\n########## 3. part against part: table from all rests of the part in the row, rests of the part in the column read whole")
    parts = {name: [lep.merged(lep.rest_of(word)) for word in words] for name, words in lep.parts().items()}
    names = list(parts)
    print(f"   {'table from':20} {'entries':>7} | " + " ".join(f"{name[:14]:>14}" for name in names))
    for name in names:
        heads, tails = control.table_from(parts[name])
        print(f"   {name:20} {len(heads) + len(tails):7} | " + " ".join(f"{str(control.whole(parts[other], heads, tails)) + ' / ' + str(len(parts[other])):>14}" for other in names))


def run_against_tail() -> None:
    print("\n########## 4. the run of e against the tail (rests of one unit, form 'clean', hands 1, 2 and 3)")
    one = [found[0] for found in (lep.units(lep.rest_of(word)) for _, word in lep.book_words("123")) if len(found) == 1 and found[0][0] != "?"]
    by_tail: dict[str, Counter] = {}
    for _, run, tail in one:
        by_tail.setdefault(tail, Counter())[run] += 1
    for tail, seen in sorted(by_tail.items(), key=lambda item: -sum(item[1].values()))[:17]:
        count = sum(seen.values())
        print(f"   {tail or '0':6} {count:5}  " + "  ".join(f"{run}: {seen[run] / count:4.0%}" for run in range(4)))


def leaf() -> None:
    print("\n########## 5. leaf f66r, text lines")
    words = [word for line in label_pages.read()["f66r"].lines if line.kind.startswith("P") for word in line.words]
    cut = [lep.units(lep.rest_of(word)) for word in words]
    pairs = Counter((head, tail) for found in cut for head, _, tail in found)
    print(f"   {len(cut)} rests, {sum(len(found) for found in cut)} units, {len(pairs)} different pairs (head, tail); commonest: " + "  ".join(f"{head or '0'}.{tail or '0'} {times}" for (head, tail), times in pairs.most_common(10)))


def parser_against_string() -> None:
    print("\n########## 6. my parser on signs against the pattern on the string")
    rests = Counter(lep.rest_of(word) for _, word in lep.book_words("123"))
    differ = [(rest, times) for rest, times in rests.items() if [(head, run, tail) for head, run, tail in lep.units(rest)] != on_string("".join(rest))]
    print(f"   {len(rests)} different rests, {sum(rests.values())} in all; cut differently: {len(differ)} different, {sum(times for _, times in differ)} in all: " + "  ".join(f"{''.join(rest)} {times}" for rest, times in sorted(differ, key=lambda item: -item[1])[:12]))


def on_string(rest: str) -> list[tuple[str, int, str]]:
    found, place = [], 0
    while place < len(rest):
        unit = STRING_PATTERN.match(rest, place)
        if unit.end() == place:
            found.append(("?", 0, rest[place]))
            place += 1
            continue

        found.append((unit.group(1), len(unit.group(2)), unit.group(3)))
        place = unit.end()
    return found


if __name__ == "__main__":
    main()
