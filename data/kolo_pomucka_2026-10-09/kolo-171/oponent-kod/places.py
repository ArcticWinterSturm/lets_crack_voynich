"""
Point 5 of the opponent: is 171 a place of its own, or the place with the widest cell and the most signs
under it?

The leaf stays as it is in all of this (with its pair y o standing three times); only the wheel is changed.
"Under" is taken as trial 7 has it (kolo.either_middle).

Row       Every kind of sign of the row by itself, as trial 7 counts it: the places and the different signs
          under it, the words of the rule.
Widened   Every other kind of sign of the row with its four cells made as wide as the 171 of the same quarter
          (about its own middle).
Slid      The four cells of 171 carried together round the wheel by STEP degrees at a time, a quarter of the
          way round: a made-up place of the row of the same width at every angle.
Narrowed  The four cells of 171 made as wide as the usual sign of the row (USUAL degrees) about their middles.
Turned    Ring 4 turned by itself (the check of trial 7, in places of the row and in half degrees), and rings
          1, 3 and 4 each turned by a random angle, TURNS times.
Labels    The texts of the single signs dealt again among the places of the single signs of the same ring,
          TURNS times: the same ink in the same places, other signs.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/places.py
"""

from __future__ import annotations

import kolo
import random
import f57v_virtual_wheel as virtual
from collections import Counter

NUMBER = "171"
STEP = 0.25
USUAL = 2.5
TURNS = 2000
SEED = 5171
ROW_PLACES = 68
HALF = 0.5

Windows = list[tuple[int, kolo.Placed]]


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    blocks = kolo.leaf_blocks()
    windows = kolo.places_of(wheel, NUMBER)
    real = measured(blocks, windows, signs)
    print(f"== 171 as drawn: {said(real)} ==\n")

    print("== every kind of sign of the row by itself, its own cells ==")
    kinds = list(dict.fromkeys(item.text for _, item in kolo.row_by_quarters(wheel)))
    for kind in kinds:
        print(f"  {kind:<5} {said(measured(blocks, kolo.places_of(wheel, kind), signs))}")
    print()

    print("== every other kind of sign of the row with its cells made as wide as 171 ==")
    widths = {quarter: window.wide for quarter, window in windows}
    widened = []
    for kind in kinds:
        if kind == NUMBER:
            continue

        for cells in widened_cells(kolo.places_of(wheel, kind), widths):
            found = measured(blocks, cells, signs)
            widened.append(found)
            print(f"  {kind:<5} {said(found)}")
    summed_up("other places of the row, as wide as 171", real, widened)

    print("== the four cells of 171 carried together round the wheel ==")
    slid = [measured(blocks, [(quarter, window.moved(step * STEP)) for quarter, window in windows], signs) for step in range(1, int(90 / STEP))]
    summed_up(f"171 slid by {STEP} to {90 - STEP} degrees", real, slid)
    crowded = [found for found in slid if found.places >= real.places]
    summed_up(f"of them the settings with {real.places} places or more under the cells", real, crowded)
    varied = [found for found in slid if found.kinds >= real.kinds]
    summed_up(f"of them the settings with {real.kinds} different signs or more", real, varied)
    print("  words by how many different signs stand under the cells (slid):")
    for kinds_under in sorted({found.kinds for found in slid}):
        counts = sorted(found.words for found in slid if found.kinds == kinds_under)
        print(f"    {kinds_under} signs: {len(counts):>3} settings, words usually {counts[len(counts) // 2]}, at most {counts[-1]}")
    print()

    print("== the four cells of 171 made as wide as the usual sign of the row ==")
    narrowed = [(quarter, kolo.Placed(window.ring, window.text, (window.middle - USUAL / 2) % 360, (window.middle + USUAL / 2) % 360)) for quarter, window in windows]
    print(f"  {USUAL} degrees wide: {said(measured(blocks, narrowed, signs))}")
    only_fourth = [(quarter, cell if quarter == 4 else window) for (quarter, window), (_, cell) in zip(windows, narrowed)]
    print(f"  only the cell of quarter 4 narrowed: {said(measured(blocks, only_fourth, signs))}\n")

    print("== ring 4 turned by itself, rings 1 and 3 as drawn ==")
    by_places = [measured(blocks, windows, kolo.single_signs(turned(wheel, {"prstenec4": place * 360 / ROW_PLACES}))) for place in range(1, ROW_PLACES)]
    summed_up("by places of the row (the check of trial 7)", real, by_places)
    by_halves = [measured(blocks, windows, kolo.single_signs(turned(wheel, {"prstenec4": step * HALF}))) for step in range(1, int(360 / HALF))]
    summed_up("by half degrees", real, by_halves)

    print("== rings 1, 3 and 4 each turned by a random angle ==")
    rng = random.Random(SEED)
    at_random = [measured(blocks, windows, kolo.single_signs(turned(wheel, {name: rng.uniform(0, 360) for name in kolo.SIGN_RINGS}))) for _ in range(TURNS)]
    summed_up("random turns", real, at_random)

    print("== the texts of the single signs dealt again among their places ==")
    rng = random.Random(SEED + 1)
    relabelled = [measured(blocks, windows, labels_dealt(signs, rng, by_ring=True)) for _ in range(TURNS)]
    summed_up("inside each ring", real, relabelled)
    relabelled = [measured(blocks, windows, labels_dealt(signs, rng, by_ring=False)) for _ in range(TURNS)]
    summed_up("over all three rings", real, relabelled)

    print("== the single signs of the wheel and of the column, how often each stands ==")
    on_wheel = Counter(item.text for item in signs)
    on_leaf = Counter(text for block in blocks for text in block.letters)
    print("  wheel:  " + "  ".join(f"{text} {count}" for text, count in on_wheel.most_common()))
    print("  column: " + "  ".join(f"{text} {count}" for text, count in on_leaf.most_common()))
    under = set(kolo.quarters_under(windows, signs, kolo.either_middle))
    print(f"  signs of the column that stand under 171: {sum(count for text, count in on_leaf.items() if text in under)} of {sum(on_leaf.values())} letters ({' '.join(sorted(under & set(on_leaf)))})")


def measured(blocks: list[kolo.Block], windows: Windows, signs: list[kolo.Placed]) -> Found:
    quarters = kolo.quarters_under(windows, signs, kolo.either_middle)
    return Found(
        kolo.count_words(blocks, quarters),
        kolo.count_words(blocks, quarters, kolo.OPPOSITE),
        kolo.count_pairs(blocks, quarters),
        len(kolo.standing_under(windows, signs, kolo.either_middle)),
        len(quarters),
        "  ".join(f"q{quarter}: {' '.join(sorted(text for text, found in quarters.items() if quarter in found)) or '-'}" for quarter in range(1, kolo.QUARTERS + 1)),
    )


def said(found: Found) -> str:
    return f"words {found.words}, opposite {found.opposite}, pairs {found.pairs}; places {found.places}, different signs {found.kinds}   {found.under}"


def summed_up(name: str, real: Found, others: list[Found]) -> None:
    if not others:
        print(f"  {name}: none\n")
        return

    print(f"  {name} ({len(others)}):")
    for measure in ("words", "opposite", "pairs"):
        counts = sorted(getattr(found, measure) for found in others)
        now = getattr(real, measure)
        print(f"    {measure:<9} real {now}; usually {counts[len(counts) // 2]}, at most {counts[-1]}, as many or more {sum(count >= now for count in counts)} of {len(counts)}")
    print()


def widened_cells(cells: Windows, widths: dict[int, float]) -> list[Windows]:
    """
    The cells of one kind of sign of the row made as wide as the 171 of their quarter; r stands twice in every
    quarter, so it gives two sets of four.
    """
    per_quarter: dict[int, list[kolo.Placed]] = {}
    for quarter, cell in cells:
        per_quarter.setdefault(quarter, []).append(cell)

    sets = []
    for which in range(max(len(found) for found in per_quarter.values())):
        sets.append([(quarter, kolo.Placed(found[which].ring, found[which].text, (found[which].middle - widths[quarter] / 2) % 360, (found[which].middle + widths[quarter] / 2) % 360)) for quarter, found in per_quarter.items()])

    return sets


def turned(wheel: virtual.Wheel, by: dict[str, float]) -> virtual.Wheel:
    again = wheel.copy()
    for name, degrees in by.items():
        again.turn(name, degrees)

    return again


def labels_dealt(signs: list[kolo.Placed], rng: random.Random, by_ring: bool) -> list[kolo.Placed]:
    groups = sorted({item.ring for item in signs}) if by_ring else [None]
    again = list(signs)
    for group in groups:
        where = [place for place, item in enumerate(signs) if group is None or item.ring == group]
        texts = [signs[place].text for place in where]
        rng.shuffle(texts)
        for place, text in zip(where, texts):
            again[place] = kolo.Placed(signs[place].ring, text, signs[place].start, signs[place].end)

    return again


class Found:
    def __init__(self, words: int, opposite: int, pairs: int, places: int, kinds: int, under: str) -> None:
        self.words = words
        self.opposite = opposite
        self.pairs = pairs
        self.places = places
        self.kinds = kinds
        self.under = under


if __name__ == "__main__":
    main()
