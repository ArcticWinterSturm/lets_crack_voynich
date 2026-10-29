"""
Four small counts quoted in the report of the lens 'lepidlo', each printed under its own heading.

1. Leaf f66r, the first word of every line: what the layer 'letters' of the corpus takes off as a line or
   paragraph letter, and whether the sign before the line, read as the end of a word, names the start of the
   first word (as written and with the letter off).
2. The seam table hand by hand (forms 'clean' and 'bucket'): before a, k, ch and l, the commonest starts after
   every end.
3. How the three pieces of a rest of one unit can be grouped into two places: settings above 1 % and bits of
   head, head with its run of e, run of e with the tail, tail (form 'clean').
4. The line as a bag (bag.py) with the first lines of paragraphs left out, and with tall signs not told apart.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > small_counts_run.txt
"""

from __future__ import annotations

import bag
import json
import math
import glue
import kinds
import corpus
import random
import metrics
from pathlib import Path
from collections import Counter

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
SEED = 20261016
SIZE = 10000


def main() -> None:
    first_words()
    table_by_hand()
    groupings()
    bag_without_first_lines()


def first_words() -> None:
    print("########## 1. leaf f66r, first word of every line")
    table = glue.seam_table()
    pack = json.loads(PACK.read_text())
    signs = {line["locus"]: line["sign"] for block in pack["leaf_project"] for line in block["lines"] if line["locus"].strip()}
    firsts = {}
    for token in corpus.tokens():
        if token.page == "f66r" and token.kind == "P":
            firsts.setdefault(str(token.locus), token)
    as_written, letter_off = Counter(), Counter()
    for locus, token in firsts.items():
        key = locus if locus.startswith("f66r") else f"f66r.{locus}"
        sign = signs.get(key, "")
        if not sign or sign.isdigit():
            print(f"   {key:8} sign {sign or '-':4} written {token.written:12} letter {token.letter:4} stem {token.stem:12} (sign has no cell)")
            continue

        raw, stem = glue.undo(table, sign, token.written), glue.undo(table, sign, token.stem)
        as_written[raw.verdict] += 1
        letter_off[stem.verdict] += 1
        print(f"   {key:8} sign {sign:4} written {token.written:12} letter {token.letter:4} stem {token.stem:12} as written: {raw.verdict:8} letter off: {stem.verdict:8} table {stem.best or '-':3} > {stem.shown()}")
    print(f"   sign as the end, first word as written: {dict(as_written)}")
    print(f"   sign as the end, line letter off: {dict(letter_off)}")


def table_by_hand() -> None:
    print("\n########## 2. the seam table hand by hand")
    for stack in ("clean", "bucket"):
        for hand in ("1", "2", "3"):
            lines = [line for paragraph in corpus.paragraphs(metrics.STACKS[stack] + ("merged",), hands=hand) for line in paragraph]
            cells: dict[tuple[str, str], Counter] = {}
            for line in lines:
                for before, word in zip(line, line[1:]):
                    if len(before) > 1 and len(word) > 1:
                        start, first = glue.shape(word)
                        cells.setdefault((before[-1], first), Counter())[start] += 1
            for first in ("a", "k", "ch", "l"):
                told = []
                for end in ("y", "n", "r", "l", "o", "s", "d"):
                    cell = cells.get((end, first), Counter())
                    total = sum(cell.values())
                    if total >= glue.FLOOR:
                        told.append(f"-{end}: " + " ".join(f"{name} {times / total:.0%}" for name, times in cell.most_common(3)) + f" ({total})")
                print(f"   {stack:7} hand {hand} before {first:3} | " + " | ".join(told))


def groupings() -> None:
    print("\n########## 3. two places out of head, run of e and tail (rests of one unit, form 'clean')")
    for hands in ("123", "1", "2", "3"):
        book = ["".join(word) for lines in kinds.pages_of(hands).values() for line in lines for word in line]
        one = []
        for word in book:
            start, rest = glue.start_and_rest(word)
            found = kinds.units(rest)
            if len(found) == 1 and found[0][0] != "?":
                one.append((start, found[0]))
        total = len(one)
        groups = {
            "head": Counter(unit[0] for _, unit in one),
            "head with its run of e": Counter(unit[0] + unit[1] for _, unit in one),
            "run of e with the tail": Counter(unit[1] + unit[2] for _, unit in one),
            "tail": Counter(unit[2] for _, unit in one),
            "start + head (the old front piece)": Counter(start + unit[0] for start, unit in one),
            "whole rest": Counter("".join(unit) for _, unit in one),
        }
        print(f"   hands {hands}: {total} rests of one unit of {len(book)} words")
        for name, seen in groups.items():
            above = sum(times / total >= 0.01 for times in seen.values())
            bits = -sum(times / total * math.log2(times / total) for times in seen.values())
            print(f"      {name:36} different {len(seen):4}  above 1 %: {above:3}  the 17 commonest cover {sum(times for _, times in seen.most_common(17)) / total:.1%}  bits {bits:.2f}")


def bag_without_first_lines() -> None:
    print("\n########## 4. the line as a bag: all lines, without the first lines of paragraphs, and with tall signs not told apart")
    rng = random.Random(SEED)
    for stack in ("written", "clean", "bucket"):
        for hand in ("1", "2", "3"):
            for label, skip_first, tall_as_one in (("all lines", False, False), ("without first lines of paragraphs", True, False), ("without them, tall signs as one", True, True)):
                pages, taken = {}, 0
                for paragraph in corpus.paragraph_tokens(hands=hand):
                    for number, line in enumerate(paragraph):
                        if skip_first and number == 0:
                            continue

                        words = [word for token in line for word in corpus.words_of(token, metrics.STACKS[stack] + ("merged",))]
                        rests = [glue.raw(glue.start_and_rest("".join(word))[1]) for word in words]
                        frames = [(("T" if rest[0] in ("k", "p") else rest[0]) if tall_as_one else rest[0], rest[-1]) for rest in rests if rest]
                        if frames and taken + len(frames) <= SIZE:
                            pages.setdefault(line[0].page, []).append(frames)
                            taken += len(frames)
                print(f"   {stack:8} hand {hand} {label:34} {bag.over_pages(list(pages.values()), rng):+.3f} ({taken} rests)")


if __name__ == "__main__":
    main()
