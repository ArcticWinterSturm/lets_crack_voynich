"""
The wheel device as described in remotefox_analyza_kola_pokusy.md, tried on a short text (RemoteFox, 6 Oct 2026). A quick trial.

The device: an outer wheel set by the page (K1: one of four quarters, a quarter is 17 places), an inner wheel
set at the start of a line to a glyph the scribe makes up (never the one of the line above) and after every
written word to the last glyph of that word (K2: the place of the glyph in the row of seventeen of f57v; a
glyph that is not in the row leaves the wheel where it was). One unit of the plain text gives one written
word: the word standing on the ring of words at the place of the unit turned by K1 and K2. The glyph made up
at the start of a line is written in front of the first word, in place of its `qo` or `o`.

The ring of words holds the commonest words of language B, commonest first. Variants:

  own cell   every unit of the text has its own place on the ring (can be read back)
  68 cells   the ring has the 68 places of the drawing; a unit is cut to its first two letters and the cuts
             share the places (cannot be read back for sure)
  small      own cell, but the wheels turn little: the quarter is one place, K2 is the place modulo 3
  still      own cell and the wheels do not turn at all: one table, the control that shows what the measures
             see of the order of the plain text in a text this short

Units are syllables or whole words. Measured as the machines are (metrics.similar against the range of B) in
all five forms of the text, next to a piece of language B of the same number of words, which says how many
measures a real piece of that size keeps.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_device_trial.py > wheel_device_trial_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

PLAIN = {"latin": Path("latin_caesar.txt"), "italian": Path("italian_boccaccio.txt")}
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;")
MADE_UP = ("y", "d", "o", "t", "p")
QUARTERS = 4
DRAWN = len(ROW) * QUARTERS
WRITTEN_WORDS = (3500, 12000)
LINE = 9
PARAGRAPH = 6
PAGE = 30
VOWELS = frozenset("aeiouy")
SENTENCE = 14
SHOWN = ("word-bigram gain (bits)", "seam (bits)", "ending -> next core (bits)", "word entropy (bits)", "top-10 word coverage", "words written once", "word length")

Word = tuple[str, ...]


@dataclass(frozen=True)
class Variant:
    name: str
    unit: str
    cells: str


VARIANTS = (
    Variant("syllable, own cell", "syllable", "own"),
    Variant("syllable, 68 cells", "syllable", "drawn"),
    Variant("syllable, own cell, small turns", "syllable", "small"),
    Variant("syllable, own cell, wheels still", "syllable", "still"),
    Variant("word, own cell", "word", "own"),
    Variant("word, own cell, wheels still", "word", "still"),
    Variant("word, 68 cells", "word", "drawn"),
)


def main() -> None:
    ring = [word for word, _ in Counter(word for paragraph in corpus.paragraphs(metrics.LAYERS["written"], language="B") for line in paragraph for word in line).most_common()]
    for language, path in PLAIN.items():
        plain = path.read_text().split()
        for size in WRITTEN_WORDS:
            print(f"\n##### {language}, about {size} written words")
            written = {}
            for variant in VARIANTS:
                units = units_of(plain, variant.unit)[:size]
                written[variant.name], read_back = write(units, variant, ring)
                print(f"  {variant.name}: {len(set(units))} different units, read back {read_back:.0%}")
                if size == WRITTEN_WORDS[0]:
                    show_sentence(units, written[variant.name])

            report(written, size)


def units_of(plain: list[str], unit: str) -> list[str]:
    if unit == "word":
        return plain
    return [syllable for word in plain for syllable in syllables(word)]


def syllables(word: str) -> list[str]:
    parts = [""]
    for i, letter in enumerate(word):
        opens = letter not in VOWELS and word[i + 1 : i + 2] in VOWELS and VOWELS & set(parts[-1])
        if opens:
            parts.append("")
        parts[-1] += letter
    return parts


def write(units: list[str], variant: Variant, ring: list[Word]) -> tuple[list[list[Word]], float]:
    """
    The lines the device writes for the units, and the share of the units a reader who knows the device and
    its settings reads back (with shared places: the commonest unit of the place is guessed).
    """
    keys = [unit[:2] if variant.cells == "drawn" else unit for unit in units]
    place = {key: rank for rank, (key, _) in enumerate(Counter(keys).most_common())}
    size = DRAWN if variant.cells == "drawn" else len(place)
    quarter_turn, turns = {"small": (1, 3), "still": (0, 1)}.get(variant.cells, (len(ROW), len(ROW)))
    rng = random.Random(1)

    lines: list[list[Word]] = []
    met: dict[tuple[int, int, int], Counter] = {}
    made_up = ""
    for start in range(0, len(units), LINE):
        quarter = (len(lines) // PAGE) % QUARTERS
        made_up = rng.choice([glyph for glyph in MADE_UP if glyph != made_up])
        inner = ROW.index(made_up)
        line: list[Word] = []
        for unit, key in zip(units[start : start + LINE], keys[start : start + LINE]):
            turned = (quarter * quarter_turn + inner % turns) % size
            cell = (place[key] % size + turned) % size
            met.setdefault((quarter, inner % turns, cell), Counter())[unit] += 1
            word = ring[cell]
            if not line:
                word = (made_up, *without_start(word))
            line.append(word)
            if word[-1] in ROW:
                inner = ROW.index(word[-1])
        lines.append(line)

    read_back = sum(max(units_met.values()) for units_met in met.values()) / len(units)
    return lines, read_back


def without_start(word: Word) -> Word:
    if word[:2] == ("q", "o") and len(word) > 2:
        return word[2:]
    if word[:1] == ("o",) and len(word) > 1:
        return word[1:]
    return word


def show_sentence(units: list[str], lines: list[list[Word]]) -> None:
    words = [word for line in lines for word in line]
    print("      in : " + " ".join(units[:SENTENCE]))
    print("      out: " + " ".join("".join(word) for word in words[:SENTENCE]))


def report(written: dict[str, list[list[Word]]], size: int) -> None:
    for stack in metrics.STACKS:
        reference = metrics.manuscript_source(stack, "B")
        piece = metrics.source_of("a piece of B", cut_to(metrics.sample_text(stack, "B"), size), stack)
        sources = [piece] + [metrics.source_of(name, metrics.merged(metrics.in_stack(as_text(lines), stack)), stack) for name, lines in written.items()]
        print(f"\n  === {stack}: measures inside the range of B")
        for source in sources:
            likeness = metrics.similar(reference, source, stack)
            print(f"    {source.label:34} {len(likeness.inside):2} of {len(likeness.inside) + len(likeness.outside)}")
        print(f"    {'':34} " + "  ".join(f"{name[:22]:>22}" for name in SHOWN))
        print(f"    {'B whole':34} " + "  ".join(f"{reference.whole[name]:22.3f}" for name in SHOWN))
        for source in sources:
            print(f"    {source.label:34} " + "  ".join(f"{source.whole[name]:22.3f}" for name in SHOWN))


def cut_to(text: list, size: int) -> list:
    kept, words = [], 0
    for paragraph in text:
        if words >= size:
            break
        kept.append(paragraph)
        words += sum(len(line) for line in paragraph)
    return kept


def as_text(lines: list[list[Word]]) -> list[list[list[Word]]]:
    return [lines[start : start + PARAGRAPH] for start in range(0, len(lines), PARAGRAPH)]


if __name__ == "__main__":
    main()
