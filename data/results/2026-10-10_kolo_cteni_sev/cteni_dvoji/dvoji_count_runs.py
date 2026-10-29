"""
How many runs of words does the book hold at least twice, and is that more than a text with the same words and
the same seam would hold by itself?

Counted   For every level of classes (base.LEVELS) and every run length 3 to 6: the windows of that many
          neighbouring words in one line whose row of keys stands at least twice in the book ('held twice'),
          per hand of the window, and the number of different rows held twice.
Null      The seam kept: inside every page the words change places only among places whose word has the same
          first and the same last glyph (order_beyond_seam.seam_shuffle on units). SHUFFLES deals; mean and
          standard deviation; the real count in standard deviations above the mean.
Text      Both forms (clean, bucket); the wheel as the project reads it, marks break a run.
Merged    Only what the level says (see dvoji_base.py).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_count_runs_run.txt
"""

from __future__ import annotations

import random
import statistics
from collections import Counter
from collections import defaultdict

import dvoji_base as base

SHUFFLES = 20
SEED = 20261010
LENGTHS = (3, 4, 5, 6)
HANDS = ("1", "2", "3", "4", "5")


def main() -> None:
    rng = random.Random(SEED)
    for form in ("clean", "bucket"):
        lines = base.read(form)
        dealt = [seam_shuffle(lines, rng) for _ in range(SHUFFLES)]
        print(f"\n########## form {form}: windows held twice, per hand (real | null mean ± sd | z)")
        for level in base.LEVELS:
            for length in LENGTHS:
                real = held(lines, level, length)
                null = [held(deal, level, length) for deal in dealt]
                cells = []
                for name in HANDS + ("all", "rows"):
                    values = [found[name] for found in null]
                    mean, spread = statistics.fmean(values), statistics.pstdev(values)
                    z = (real[name] - mean) / spread if spread else float("nan")
                    cells.append(f"{name}: {real[name]:5d} | {mean:7.1f} ± {spread:5.1f} | {z:+5.1f}")
                print(f"  {level:7} n={length}  " + "   ".join(cells))


def held(lines: list[base.Line], level: str, length: int) -> Counter:
    """
    Windows whose row of keys stands at least twice, per hand; 'all' for the book, 'rows' for different rows.
    """
    places = defaultdict(list)
    for line in lines:
        keys = [None if unit is None or unit.mark else cached_key(unit.text, level) for unit in line]
        for at in range(len(keys) - length + 1):
            row = tuple(keys[at : at + length])
            if None not in row:
                places[row].append(line[at].hand)
    out = Counter()
    for row, hands in places.items():
        if len(hands) > 1:
            out["rows"] += 1
            out["all"] += len(hands)
            out.update(hands)
    return out


CACHE: dict[tuple[str, str], str] = {}


def cached_key(text: str, level: str) -> str:
    if (text, level) not in CACHE:
        CACHE[text, level] = base.key(text, level)
    return CACHE[text, level]


def seam_shuffle(lines: list[base.Line], rng: random.Random) -> list[base.Line]:
    """
    The same lines with the words of every page dealt anew among places of the same first and last glyph.
    """
    pools = defaultdict(list)
    for line in lines:
        for unit in line:
            if unit is not None and not unit.mark:
                pools[pool_of(unit)].append(unit.text)
    for pool in pools.values():
        rng.shuffle(pool)
    out = []
    for line in lines:
        out.append([unit if unit is None or unit.mark else replaced(unit, pools[pool_of(unit)].pop()) for unit in line])
    return out


def pool_of(unit: base.Unit) -> tuple[str, str, str]:
    signs = base.glyphs(unit.text)
    return unit.page, signs[0], signs[-1]


def replaced(unit: base.Unit, text: str) -> base.Unit:
    return base.Unit(text, unit.page, unit.locus, unit.kind, unit.hand, unit.language, unit.quire, unit.sheet, unit.paragraph, unit.line_in_paragraph, unit.place, unit.letter, unit.written, unit.mark)


if __name__ == "__main__":
    main()
