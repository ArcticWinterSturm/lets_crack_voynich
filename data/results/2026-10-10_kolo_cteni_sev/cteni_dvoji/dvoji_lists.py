"""
The collection: every run of three words or more that the book writes in at least two different lines, as lists.

Levels    S       start off, nothing merged                              > dvoji_list_start_off.tsv
          strict  start off; e-runs, edy/ey, k/t, p/f set aside          > dvoji_list_strict.tsv
          loose   strict + ch/sh, the forms of aiin, every dy/y          > dvoji_list_loose.tsv
A row of three keys held in two lines is one entry; its places are listed as written, with the word before and
the word after. Columns: keys, places, lines, then for every place: locus, hand, sheet, kind of locus, place in
the line, words as written.
Printed   The number of entries per level, and every maximal run of LONG words or more (a run of three extended
          to both sides while the keys agree), both places as written, with what differs word by word.

Text      form clean; the wheel as the project reads it.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_lists_run.txt
"""

from __future__ import annotations

from pathlib import Path

import dvoji_base as base
from dvoji_surplus import grown
from dvoji_surplus import windows
from dvoji_surplus import in_two_lines

FILES = {"S": "dvoji_list_start_off.tsv", "strict": "dvoji_list_strict.tsv", "loose": "dvoji_list_loose.tsv"}
LONG = {"S": 4, "strict": 5, "loose": 6}
FOLDER = Path(__file__).parent


def main() -> None:
    lines = base.read("clean")
    for level, name in FILES.items():
        places = windows(lines, level, 3)
        held = {row: found for row, found in places.items() if in_two_lines(found)}
        rows = ["keys\tplaces\tlines\twhere"]
        for row, found in sorted(held.items(), key=lambda item: (-len(item[1]), item[0])):
            shown = []
            for number, at in found:
                line = lines[number]
                unit = line[at]
                around = [piece.written if piece is not None else "?" for piece in line[max(0, at - 1) : at + 4]]
                marked = " ".join(around[: 1 if at else 0]) + (" " if at else "") + "[" + " ".join(piece.written for piece in line[at : at + 3]) + "]" + (" " + around[-1] if at + 3 < len(line) else "")
                shown.append(f"{unit.where} h{unit.hand} {unit.sheet} {unit.kind} {at + 1}: {marked.strip()}")
            rows.append(f"{' '.join(row)}\t{len(found)}\t{len({number for number, _ in found})}\t" + " | ".join(shown))
        (FOLDER / name).write_text("\n".join(rows) + "\n")
        print(f"\n########## level {level}: {len(held)} rows of three held in two lines, {sum(len(found) for found in held.values())} places; written to {name}")

        runs = set()
        for found in held.values():
            if len(found) > 40:
                continue

            for one in range(len(found)):
                for two in range(one + 1, len(found)):
                    if found[one][0] != found[two][0]:
                        runs.add(grown(lines, level, found[one], found[two]))
        longest = sorted((run for run in runs if run[4] >= LONG[level]), key=lambda run: -run[4])
        print(f"   maximal runs of {LONG[level]} words or more (rows on more than 40 places left out): {len(longest)}")
        for line_one, at_one, line_two, at_two, size in longest:
            first, second = lines[line_one][at_one : at_one + size], lines[line_two][at_two : at_two + size]
            differing = []
            for one, two in zip(first, second):
                flags = base.differences(one.text, two.text)
                differing.append("=" if one.text == two.text else "+".join(part for part, differs in flags.items() if differs) or "letter")
            print(f"      {size} words: {' '.join(base.key(unit.text, level) for unit in first)}")
            for units, at in ((first, at_one), (second, at_two)):
                print(f"           {units[0].where:10} hand {units[0].hand} sheet {units[0].sheet:3} place {at + 1:2}: {' '.join(unit.written for unit in units)}")
            print(f"           differs: {' | '.join(differing)}")


if __name__ == "__main__":
    main()
