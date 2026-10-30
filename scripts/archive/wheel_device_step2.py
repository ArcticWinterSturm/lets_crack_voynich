"""
The wheel device with step 2: the start of the written word is set by the state (RemoteFox, 6 Oct 2026).

The first trial (wheel_device_trial.py, FAKTA I39) hid the order of speech and made no seam. Step 2 of the
theory is a rewriting of the word before it is written ("when it is qo-, make it y-"). Here: the ring holds
words without their start (what word_parts.split leaves after the prefix), the unit picks the rest as
before, and the start is put in front by a small table the scribe could keep at the desk:

  the last glyph of the word just written  x  the first glyph of the rest  ->  the start

The table is copied from the text of language B (neighbouring words inside lines); the ring is the rests of
language B, commonest first, and after them the rests met only elsewhere in the manuscript (a text with more
different words than language B has rests needs them). Two ways of using the table:

  rule    always the commonest start of the cell
  dealt   a start drawn as often as the manuscript has it in the cell (a scribe who follows the rule loosely)

The first word of a line gets the made-up glyph of the line in place of a start. A reader takes the start
off and reads the rest on the wheel; read back is counted by doing that.

Variants: the unit a syllable or a word, the wheels turning fully, little, or not at all (control); one
variant without step 2 for comparison. Measured as in the first trial.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_device_step2.py > wheel_device_step2_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
import word_parts
import wheel_device_trial as trial
from collections import Counter
from dataclasses import dataclass

SIZE = 12000
TURNS = {"full": (len(trial.ROW), len(trial.ROW)), "small": (1, 3), "still": (0, 1)}

Word = tuple[str, ...]
Table = dict[tuple[str, str], Counter]


@dataclass(frozen=True)
class Variant:
    name: str
    unit: str
    turning: str
    second: str


VARIANTS = (
    Variant("syllable, no step 2", "syllable", "full", ""),
    Variant("syllable, step 2 rule", "syllable", "full", "rule"),
    Variant("syllable, step 2 dealt", "syllable", "full", "dealt"),
    Variant("syllable, small turns, dealt", "syllable", "small", "dealt"),
    Variant("syllable, wheels still, dealt", "syllable", "still", "dealt"),
    Variant("word, step 2 rule", "word", "full", "rule"),
    Variant("word, step 2 dealt", "word", "full", "dealt"),
    Variant("word, small turns, dealt", "word", "small", "dealt"),
)


def main() -> None:
    text = corpus.paragraphs(metrics.LAYERS["written"], language="B")
    words = [word for paragraph in text for line in paragraph for word in line]
    whole_ring = [word for word, _ in Counter(words).most_common()]
    rest_ring = [rest for rest, _ in Counter(rest_of(word) for word in words if rest_of(word)).most_common()]
    elsewhere = Counter(rest_of(word) for paragraph in corpus.paragraphs(metrics.LAYERS["written"]) for line in paragraph for word in line if rest_of(word))
    rest_ring += [rest for rest, _ in elsewhere.most_common() if rest not in set(rest_ring)]
    table = start_table(text)
    print(f"the ring of rests: {len(rest_ring)} different; the table of starts: {len(table)} cells")
    for (end, head), starts in sorted(table.items(), key=lambda cell: -sum(cell[1].values()))[:12]:
        total = sum(starts.values())
        print(f"  after -{end} before {head}-: " + "  ".join(f"{''.join(start) or 'none'} {times / total:.0%}" for start, times in starts.most_common(4)))

    for language, path in trial.PLAIN.items():
        plain = path.read_text().split()
        print(f"\n##### {language}, about {SIZE} written words")
        written = {}
        for variant in VARIANTS:
            units = trial.units_of(plain, variant.unit)[:SIZE]
            ring = rest_ring if variant.second else whole_ring
            written[variant.name], read_back = write(units, variant, ring, table)
            print(f"  {variant.name}: {len(set(units))} different units, read back {read_back:.0%}")
            trial.show_sentence(units, written[variant.name])

        trial.report(written, SIZE)


def rest_of(word: Word) -> Word:
    _, middle, ending = word_parts.split(word)
    return (*middle, *ending)


def start_of(word: Word) -> Word:
    return tuple(word_parts.split(word)[0])


def start_table(text: list[list[list[Word]]]) -> Table:
    table: Table = {}
    for paragraph in text:
        for line in paragraph:
            for before, word in zip(line, line[1:]):
                rest = rest_of(word)
                if rest:
                    table.setdefault((before[-1], rest[0]), Counter())[start_of(word)] += 1
    return table


def write(units: list[str], variant: Variant, ring: list[Word], table: Table) -> tuple[list[list[Word]], float]:
    place = {unit: rank for rank, (unit, _) in enumerate(Counter(units).most_common())}
    size = len(place)
    if size > len(ring):
        raise ValueError(f"{variant.name}: {size} units and a ring of {len(ring)} words")

    quarter_turn, turns = TURNS[variant.turning]
    where = {word: cell for cell, word in enumerate(ring[:size])}
    rng = random.Random(1)

    lines: list[list[Word]] = []
    read = 0
    made_up = ""
    for first in range(0, len(units), trial.LINE):
        quarter = (len(lines) // trial.PAGE) % trial.QUARTERS
        made_up = rng.choice([glyph for glyph in trial.MADE_UP if glyph != made_up])
        inner = trial.ROW.index(made_up)
        line: list[Word] = []
        for unit in units[first : first + trial.LINE]:
            turned = (quarter * quarter_turn + inner % turns) % size
            taken = ring[(place[unit] + turned) % size]
            if not variant.second:
                word = (made_up, *trial.without_start(taken)) if not line else taken
            elif not line:
                word = (made_up, *taken)
            else:
                word = (*start_for(table, line[-1][-1], taken, variant.second, rng), *taken)

            seen = word[1:] if not line else word
            seen = rest_of(seen) if variant.second else seen
            read += seen in where and (where[seen] - turned) % size == place[unit]
            line.append(word)
            if word[-1] in trial.ROW:
                inner = trial.ROW.index(word[-1])
        lines.append(line)

    return lines, read / len(units)


def start_for(table: Table, end: str, rest: Word, second: str, rng: random.Random) -> Word:
    starts = table.get((end, rest[0]))
    if not starts:
        return ()
    if second == "rule":
        return starts.most_common(1)[0][0]
    return rng.choices(list(starts), weights=list(starts.values()))[0]


if __name__ == "__main__":
    main()
