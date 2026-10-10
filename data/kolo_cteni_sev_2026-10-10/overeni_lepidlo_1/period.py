"""
The statement of the proposal 'lepidlo' made with the same freedom about texts that cannot carry it: texts of
the period, where the first letter of a word is surely part of the word.

Statement  'the start of a word is glue: it is named by the last sign of the word before and the first sign
           after it; N of M words carry the named start or rightly none'.
Languages  one text of every group of data/period (its largest file, the first SAMPLE words, lines of LINE
           words). A start is one of the STARTS commonest first letters of the text, when a letter follows;
           the rest is the word without it. The table is counted on every other block of BLOCK lines and
           applied to the blocks between.
Manuscript bucket form, hands 1, 2 and 3, free forms merged, real lines, the same blocks; once with the
           starts of the proposal (word_parts) and once with starts found as for the languages (the STARTS
           commonest first glyphs).
Printed    for every text, on the held-out blocks: share of words with a start; share that carry the named
           start or rightly none under the rule 'no start', under the first sign of the rest alone, under the
           table; the same with the words of every line in shuffled order (exact mean over all orders); and
           in bits a word what the word before adds to the guess of the start (first sign known) and what the
           rest of the word itself adds (cell known), as in own_rest.py.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > period_run.txt
"""

from __future__ import annotations

import re
import own
import math
import period_battery
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

SAMPLE = 30000
READ = 3_000_000
LINE = 9
BLOCK = 20
STARTS = 5
FLOOR = 5
PRIOR = 2.0
NONE = "nic"
HANDS = ("1", "2", "3")
FOLDER = Path("period")


def main() -> None:
    rows = []
    for hand in HANDS:
        lines = own.text_lines(hand)
        rows.append(measured(f"MANUSCRIPT hand {hand}, starts of the proposal", [[by_word_parts(word) for word in line] for line in lines]))
        rows.append(measured(f"MANUSCRIPT hand {hand}, starts found as for languages", cut_by_first_signs(lines)))
    ours = len(rows)
    for language, path in largest_texts().items():
        words = [tuple(word) for word in read_words(language, path)]
        if len(words) < SAMPLE // 2:
            continue

        lines = [words[place : place + LINE] for place in range(0, len(words), LINE)]
        rows.append(measured(language, cut_by_first_signs(lines)))

    print(f"{'text':52} {'starts':16} {'with a start':>12} | {'no start':>8} {'first sign':>10} {'table':>6} {'shuffled':>8} {'above':>6} | {'word before adds':>16} {'own rest adds':>13}")
    for row in rows[:ours] + sorted(rows[ours:], key=lambda row: -row.table):
        print(f"{row.name:52} {' '.join(row.starts):16} {row.with_start:12.0%} | {row.none:8.0%} {row.first:10.0%} {row.table:6.0%} {row.shuffled:8.0%} {row.table - row.shuffled:+6.0%} | {row.before_adds:16.3f} {row.rest_adds:13.3f}")

    languages = rows[ours:]
    print(f"\n{len(languages)} languages, lowest / tenth / median / nine tenths / highest:")
    for name, value in (("carry the named start or rightly none (table)", lambda row: row.table), ("the same above shuffled order", lambda row: row.table - row.shuffled), ("table above the first sign alone", lambda row: row.table - row.first), ("word before adds, bits", lambda row: row.before_adds), ("own rest adds, bits", lambda row: row.rest_adds)):
        values = sorted(value(row) for row in languages)
        marks = [values[0], values[len(values) // 10], values[len(values) // 2], values[len(values) * 9 // 10], values[-1]]
        mine = [value(row) for row in rows[:ours]]
        print(f"   {name:48} " + " / ".join(f"{mark:+.3f}" for mark in marks) + "   manuscript (proposal's starts, hands 1 2 3): " + " ".join(f"{one:+.3f}" for one in mine[0::2]) + "; languages at or above each: " + " ".join(str(sum(other >= one for other in values)) for one in mine[0::2]))


def largest_texts() -> dict[str, Path]:
    found: dict[str, Path] = {}
    for path in sorted(FOLDER.glob("*.txt")):
        language = path.name.split("_", 1)[0]
        if language not in found or path.stat().st_size > found[language].stat().st_size:
            found[language] = path
    return found


def read_words(language: str, path: Path) -> list[str]:
    with path.open(encoding="utf-8") as source:
        text = source.read(READ)
    text = re.sub(period_battery.MARKS, "", text).replace("ſ", "s").replace("σ", "s")
    return re.findall(period_battery.LETTERS.get(language, period_battery.LATIN_LETTERS), text.lower())[:SAMPLE]


def by_word_parts(word: own.Word) -> Seen:
    start, first, rest = own.shape(word)
    return Seen(start, first, word[-1], "".join(rest), len(word))


def cut_by_first_signs(lines: list[list[tuple[str, ...]]]) -> list[list[Seen]]:
    """
    Every word cut into a start and a rest, the start being one of the STARTS commonest first signs of the text
    when a sign follows.
    """
    firsts = Counter(word[0] for line in lines for word in line if len(word) > 1)
    starts = {sign for sign, _ in firsts.most_common(STARTS)}
    out = []
    for line in lines:
        cut = []
        for word in line:
            has = len(word) > 1 and word[0] in starts
            rest = word[1:] if has else word
            cut.append(Seen(word[0] if has else NONE, rest[0], word[-1], "".join(rest), len(word)))
        out.append(cut)
    return out


def measured(name: str, lines: list[list[Seen]]) -> Measured:
    blocks = [lines[place : place + BLOCK] for place in range(0, len(lines), BLOCK)]
    even = [line for number, block in enumerate(blocks) if number % 2 == 0 for line in block]
    odd = [line for number, block in enumerate(blocks) if number % 2 == 1 for line in block]
    starts = [start for start, _ in Counter(word.start for line in lines for word in line if word.start != NONE).most_common()]
    totals: Counter = Counter()
    for train, test in ((even, odd), (odd, even)):
        totals.update(one_way(train, test, starts + [NONE]))
    words = totals["words"]
    return Measured(name, starts, totals["with start"] / words, totals["none"] / words, totals["first"] / words, totals["table"] / totals["table checked"], totals["shuffled"] / totals["shuffled checked"], (totals["bits F"] - totals["bits EF"]) / words, (totals["bits EF"] - totals["bits ER"]) / words)


def one_way(train: list[list[Seen]], test: list[list[Seen]], names: list[str]) -> Counter:
    all_starts: Counter = Counter()
    by_first: dict[str, Counter] = {}
    by_cell: dict[tuple[str, str], Counter] = {}
    by_rest: dict[str, Counter] = {}
    for line in train:
        for before, word in zip(line, line[1:]):
            if before.signs < 2 or word.signs < 2:
                continue

            all_starts[word.start] += 1
            by_first.setdefault(word.first, Counter())[word.start] += 1
            by_cell.setdefault((before.last, word.first), Counter())[word.start] += 1
            by_rest.setdefault(word.rest, Counter())[word.start] += 1

    total = sum(all_starts.values())
    nothing = {start: (all_starts[start] + 0.5) / (total + 0.5 * len(names)) for start in names}
    named_first = {first: seen.most_common(1)[0][0] for first, seen in by_first.items() if sum(seen.values()) >= FLOOR}
    named_cell = {cell: seen.most_common(1)[0][0] for cell, seen in by_cell.items() if sum(seen.values()) >= FLOOR}

    out: Counter = Counter()
    for line in test:
        for before, word in zip(line, line[1:]):
            if before.signs < 2 or word.signs < 2:
                continue

            out["words"] += 1
            out["with start"] += word.start != NONE
            out["none"] += word.start == NONE
            out["first"] += named_first.get(word.first, NONE) == word.start
            if (before.last, word.first) in named_cell:
                out["table checked"] += 1
                out["table"] += named_cell[before.last, word.first] == word.start

            p_first = smoothed(by_first.get(word.first), nothing, names)
            p_cell = smoothed(by_cell.get((before.last, word.first)), p_first, names)
            p_rest = smoothed(by_rest.get(word.rest), p_first, names)
            both = {start: p_cell[start] * p_rest[start] / p_first[start] for start in names}
            out["bits F"] -= math.log2(p_first[word.start])
            out["bits EF"] -= math.log2(p_cell[word.start])
            out["bits ER"] -= math.log2(both[word.start] / sum(both.values()))

        for place, word in enumerate(line):
            for other_place, before in enumerate(line):
                if place == other_place or before.signs < 2 or word.signs < 2 or (before.last, word.first) not in named_cell:
                    continue

                out["shuffled checked"] += 1 / len(line)
                out["shuffled"] += (named_cell[before.last, word.first] == word.start) / len(line)
    return out


def smoothed(seen: Counter | None, wider: dict[str, float], names: list[str]) -> dict[str, float]:
    if not seen:
        return wider

    total = sum(seen.values())
    return {start: (seen[start] + PRIOR * wider[start]) / (total + PRIOR) for start in names}


@dataclass(frozen=True)
class Seen:
    start: str
    first: str
    last: str
    rest: str
    signs: int


@dataclass
class Measured:
    name: str
    starts: list[str]
    with_start: float
    none: float
    first: float
    table: float
    shuffled: float
    before_adds: float
    rest_adds: float


if __name__ == "__main__":
    main()
