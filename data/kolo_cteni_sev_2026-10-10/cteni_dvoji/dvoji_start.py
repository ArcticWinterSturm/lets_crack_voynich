"""
How much of the start of a word is glue? Two looks.

1. Guessing the start. A table 'in this place, this start' is built on the pages with an even number in the order
   of the book and tried on the odd ones (and the other way round). Tables, each falling back on the one before
   it where it has no entry:
      nothing            the commonest start of the book
      first              the first glyph of the rest
      end + first        the last glyph of the word before and the first glyph of the rest: the seam table of
                         the premise
      rest               the whole rest of the word
      end + rest         the last glyph of the word before and the whole rest
      end + rest + hand
   Counted: the share of the words of the tried half whose start is the one the table gives. Words inside lines
   (a word stands before them) and first words of lines apart. Beside it the bits: how uncertain the start is
   once each of these is known (whole book, counted as is; the deeper tables flatter themselves on small groups,
   which is why the guessing is done on a half not looked at).
2. The same run of three rests in two lines (level S: the rest as written; level strict). For every pair of
   places and every word of the run: do the two writings carry the same start? The first word of a run has
   another word before it in each place, the second and third have the same rest before them. Real against the
   null that keeps the seam (20 deals).

Text      form clean and bucket; every hand; the wheel as the project reads it (a mark counts as what stands
          before the word after it).
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_start_run.txt
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from collections import defaultdict

import dvoji_base as base
from dvoji_count_runs import seam_shuffle
from dvoji_surplus import windows
from dvoji_surplus import in_two_lines

SHUFFLES = 20
SEED = 20261014
TABLES = ("nothing", "first", "end + first", "rest", "end + rest", "end + rest + hand")
FALLS_BACK = {"first": "nothing", "end + first": "first", "rest": "first", "end + rest": "rest", "end + rest + hand": "end + rest"}


def main() -> None:
    for form in ("clean", "bucket"):
        lines = base.read(form)
        print(f"\n########## form {form}")
        guessing(lines)
        in_runs(lines)


def guessing(lines: list[base.Line]) -> None:
    rows = placed(lines)
    order = {page: at for at, page in enumerate(dict.fromkeys(row["page"] for row in rows))}
    print("\n  1. the start guessed from a table built on the other half of the pages (share of words guessed right)")
    for name, inside in (("words with a word before them in the line", True), ("first words of lines", False)):
        mine = [row for row in rows if (row["end"] != "|") == inside]
        print(f"     {name}: {len(mine)}")
        for table in TABLES:
            right = total = 0
            for parity in (0, 1):
                built = [row for row in mine if order[row["page"]] % 2 == parity]
                tried = [row for row in mine if order[row["page"]] % 2 != parity]
                entries = {level: commonest(built, level) for level in TABLES}
                right += sum(guess(entries, table, row) == row["start"] for row in tried)
                total += len(tried)
            uncertain = entropy_given(mine, table)
            print(f"        {table:20} {right / total:6.1%} of {total}   (start uncertain by {uncertain:.3f} bit once this is known, counted on the whole book)")


def placed(lines: list[base.Line]) -> list[dict]:
    rows = []
    for line in lines:
        for at, unit in enumerate(line):
            if unit is None or unit.mark:
                continue

            if at and line[at - 1] is None:
                continue

            start, rest = base.cut(unit.text)
            end = "|" if at == 0 else base.glyphs(line[at - 1].text)[-1]
            rows.append({"start": start or "-", "first": rest[0], "rest": "".join(rest), "end": end, "hand": unit.hand, "page": unit.page})
    return rows


def cell(row: dict, table: str) -> tuple:
    if table == "nothing":
        return ()

    return tuple(row[name.strip()] for name in table.split("+"))


def commonest(rows: list[dict], table: str) -> dict[tuple, str]:
    found = defaultdict(Counter)
    for row in rows:
        found[cell(row, table)][row["start"]] += 1
    return {key: counts.most_common(1)[0][0] for key, counts in found.items()}


def guess(entries: dict[str, dict[tuple, str]], table: str, row: dict) -> str:
    while cell(row, table) not in entries[table]:
        table = FALLS_BACK[table]
    return entries[table][cell(row, table)]


def entropy_given(rows: list[dict], table: str) -> float:
    groups, joint = Counter(cell(row, table) for row in rows), Counter((cell(row, table), row["start"]) for row in rows)
    return -sum(times / len(rows) * math.log2(times / groups[key]) for (key, _), times in joint.items())


def in_runs(lines: list[base.Line]) -> None:
    rng = random.Random(SEED)
    dealt = [seam_shuffle(lines, rng) for _ in range(SHUFFLES)]
    print("\n  2. the same run of three in two lines: pairs of places whose writings carry the same start, word by word (real | null mean ± sd)")
    for level in ("S", "strict"):
        real = same_starts(lines, level)
        null = [same_starts(deal, level) for deal in dealt]
        print(f"     level {level}")
        for name in real:
            pairs = [found[name][1] for found in null]
            shares = [found[name][0] / found[name][1] for found in null if found[name][1]]
            print(f"        {name:58} {real[name][0]:6d} of {real[name][1]:6d} = {real[name][0] / real[name][1] if real[name][1] else float('nan'):6.1%} | {statistics.fmean(shares):6.1%} ± {statistics.pstdev(shares):5.1%} of {statistics.fmean(pairs):8.1f}")


def same_starts(lines: list[base.Line], level: str) -> dict[str, list[int]]:
    names = ("word 1, another end before it", "word 1, the same end before it", "word 2", "word 3", "all three words")
    out = {name: [0, 0] for name in names}
    for row, found in windows(lines, level, 3).items():
        if not in_two_lines(found):
            continue

        for one in range(len(found)):
            for two in range(one + 1, len(found)):
                (line_one, at_one), (line_two, at_two) = found[one], found[two]
                if line_one == line_two:
                    continue

                first, second = lines[line_one], lines[line_two]
                agree = [base.cut(first[at_one + step].text)[0] == base.cut(second[at_two + step].text)[0] for step in range(3)]
                ends = [end_before(first, at_one), end_before(second, at_two)]
                if None not in ends:
                    name = names[1] if ends[0] == ends[1] else names[0]
                    out[name][0] += agree[0]
                    out[name][1] += 1
                for step, name in ((1, "word 2"), (2, "word 3")):
                    out[name][0] += agree[step]
                    out[name][1] += 1
                out["all three words"][0] += all(agree)
                out["all three words"][1] += 1
    return out


def end_before(line: base.Line, at: int) -> str | None:
    if at == 0:
        return "|"

    return None if line[at - 1] is None else base.glyphs(line[at - 1].text)[-1]


if __name__ == "__main__":
    main()
