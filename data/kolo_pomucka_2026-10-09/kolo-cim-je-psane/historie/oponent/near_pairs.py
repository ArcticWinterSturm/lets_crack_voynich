"""
Are the pairs of words of the wheel of f57v that lie one glyph apart more than a piece of the book of the same
size gives? (opponent of the part "history", 9 Oct 2026; claim 13 of the searcher: "20 pairs of the 60 different
words of the wheel differ by one sign", given as what the wheel shows of an aid for a second step, form to form)

Question   The searcher listed the pairs and did not measure them. Would 60 different words that stand together
           elsewhere in the book give as many?
Measure    The number of pairs of different units of two glyphs and more that lie one glyph apart (one glyph
           replaced, added or left out), among the different units of a sample. The wheel is its 65 written
           words (rings 1, 3 and 4 without the marks, the centre, the word outside), cut by the form.
Null       A run of units that stand one after another in the book without f57v, of one kind, taken from a
           random place on until it holds as many different units of two glyphs and more as the wheel does in
           that form; SAMPLES runs for every kind: labels, text in circles and along rays, text of paragraphs
           of hand 1 (the hand of the wheel), text of paragraphs of all hands.
Control    Nothing to see: (a) the pages of a kind dealt alternately into two halves, the 95 % point taken
           from one half and runs of the other half tested against it: about 5 % may pass; (b) the units of a
           kind in random order (no neighbourhood): no more than 5 % may pass.
           Planted: a run of the null in which PLANTED of its units are replaced by a unit one glyph apart
           from another unit of the run (a table that turns one written form into another would hold such
           pairs on purpose); how often the count passes the 95 % point of the null says what number of
           made pairs a sample of this size can show.
Forms      As written, cut carefully, cut loosely, cut into standing words, cut into buckets; the words of
           the wheel are cut by the rules learned on the manuscript without f57v (wheel_material.py).
Merged     Nothing is merged: k and t, f and p, ch and sh are different glyphs, so a pair like okal / otal is
           one glyph apart.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg
                python <this folder>/near_pairs.py > <this folder>/near_pairs_run.txt
"""

from __future__ import annotations

import random
import corpus
import functools
import wheel_material as material
from collections import Counter

SAMPLES = 2000
CHECKS = 1000
PLANTED = (3, 5, 10, 20)
SEED = 20261009
SHORTEST = 2
HAND_OF_WHEEL = "1"
KINDS = ("labels", "circles and rays", "paragraphs of hand 1", "paragraphs of all hands")

Glyphs = tuple[str, ...]


def main() -> None:
    rng = random.Random(SEED)
    words = material.wheel_word_tokens()
    print(f"words of the wheel: {len(words)} written, {len(set(words))} different")

    for form in material.FORMS:
        measure(form, words, rng)


def measure(form: str, words: list[str], rng: random.Random) -> None:
    wheel = [glyphs(unit) for word in words for unit in material.cut_in(form, word)]
    kept = {unit for unit in wheel if len(unit) >= SHORTEST}
    seen = pairs(kept)
    size = len(kept)
    print(f"\n=== {form} ===")
    print(f"wheel: {len(wheel)} units, {size} different of {SHORTEST} glyphs and more, pairs one glyph apart {seen}")
    if form == "written":
        print("  " + ", ".join(f"{''.join(one)}/{''.join(other)}" for one, other in listed(kept)))

    for kind in KINDS:
        units = units_of(form, kind)
        runs = [u for u, _ in units]
        null = sorted(pairs(run(runs, size, rng)) for _ in range(SAMPLES))
        limit = null[SAMPLES * 19 // 20]
        above = sum(count >= seen for count in null) / SAMPLES
        print(f"\n  {kind}: {len(units)} units in the book")
        print(f"    null, runs with {size} different units: pairs 5 % {null[SAMPLES // 20]}, median {null[SAMPLES // 2]}, 95 % {limit}, most {null[-1]}; the wheel has {seen}; as many or more in {above:.3f} of the runs")
        print(f"    nothing to see, halves of the pages: {told_halves(units, size, rng)}")
        mixed = runs[:]
        rng.shuffle(mixed)
        loose = sorted(pairs(run(mixed, size, rng)) for _ in range(CHECKS))
        passed = sum(count > limit for count in loose) / CHECKS
        print(f"    nothing to see, the same units in random order: pairs 5 % {loose[CHECKS // 20]}, median {loose[CHECKS // 2]}, 95 % {loose[CHECKS * 19 // 20]}; passes the 95 % point of the runs in {passed:.3f}; against this order-less text the wheel's {seen} is reached in {sum(count >= seen for count in loose) / CHECKS:.3f} (a null without neighbourhood, for comparison only)")

        for planted in PLANTED:
            made = sorted(pairs(with_made_pairs(run(runs, size, rng), planted, runs, rng)) for _ in range(CHECKS))
            passed = sum(count > limit for count in made) / CHECKS
            print(f"    planted, {planted} units made one glyph apart from another unit of the run: median {made[CHECKS // 2]} pairs; passes the 95 % point in {passed:.3f} of the runs")


def told_halves(units: list[tuple[Glyphs, str]], size: int, rng: random.Random) -> str:
    pages = list(dict.fromkeys(page for _, page in units))
    first = set(pages[0::2])
    halves = ([unit for unit, page in units if page in first], [unit for unit, page in units if page not in first])
    out = []

    for learned, tested in (halves, halves[::-1]):
        if min(len({unit for unit in half if len(unit) >= SHORTEST}) for half in halves) < 2 * size:
            return "too little text in a half for runs of this size"

        null = sorted(pairs(run(learned, size, rng)) for _ in range(CHECKS))
        limit = null[CHECKS * 19 // 20]
        out.append(f"{sum(pairs(run(tested, size, rng)) > limit for _ in range(CHECKS)) / CHECKS:.3f}")

    return "passes the 95 % point of the other half in " + " and ".join(out) + " of the runs"


def run(units: list[Glyphs], size: int, rng: random.Random) -> set[Glyphs]:
    """
    The different units of two glyphs and more from a random place of the text on, round its end, until there
    are as many as asked.
    """
    at = rng.randrange(len(units))
    out: set[Glyphs] = set()
    walked = 0

    while len(out) < size:
        unit = units[(at + walked) % len(units)]
        if len(unit) >= SHORTEST:
            out.add(unit)
        walked += 1
        if walked > len(units):
            raise ValueError(f"the text has fewer than {size} different units")

    return out


def with_made_pairs(sample: set[Glyphs], made: int, text: list[Glyphs], rng: random.Random) -> set[Glyphs]:
    """
    The sample with some of its units replaced by a unit one glyph apart from another unit of the sample: the
    glyph is replaced by, or added as, a glyph of a random place of the text of the same kind, or left out.
    """
    units = sorted(sample)
    rng.shuffle(units)
    models, replaced, rest = units[:made], units[made : 2 * made], units[2 * made :]
    out = set(models) | set(rest)

    for model, old in zip(models, replaced):
        new = one_apart_from(model, text, rng)
        tries = 0
        while (new in out or len(new) < SHORTEST) and tries < 50:
            new = one_apart_from(model, text, rng)
            tries += 1
        out.add(new if new not in out and len(new) >= SHORTEST else old)

    return out


def one_apart_from(unit: Glyphs, text: list[Glyphs], rng: random.Random) -> Glyphs:
    place = rng.randrange(len(unit))
    glyph = rng.choice(rng.choice(text))
    way = rng.choice(("replaced", "added", "left out"))

    if way == "replaced":
        return unit[:place] + (glyph,) + unit[place + 1 :]

    if way == "added":
        return unit[:place] + (glyph,) + unit[place:]

    return unit[:place] + unit[place + 1 :]


def pairs(units: set[Glyphs]) -> int:
    """
    Pairs of different units one glyph apart. Two units of the same length that differ at one place share
    exactly one masked form; a unit and a shorter one share one of the forms of the longer with a glyph left out.
    """
    masked = Counter(form for unit in units for form in masks(unit))
    same_length = sum(count * (count - 1) // 2 for count in masked.values())
    shorter = sum(1 for unit in units for cut in shortened(unit) if cut in units)

    return same_length + shorter


def listed(units: set[Glyphs]) -> list[tuple[Glyphs, Glyphs]]:
    ordered = sorted(units)

    return [(one, other) for place, one in enumerate(ordered) for other in ordered[place + 1 :] if other in shortened(one) or one in shortened(other) or (len(one) == len(other) and sum(a != b for a, b in zip(one, other)) == 1)]


@functools.lru_cache(maxsize=None)
def masks(unit: Glyphs) -> tuple[Glyphs, ...]:
    return tuple(unit[:place] + ("*",) + unit[place + 1 :] for place in range(len(unit)))


@functools.lru_cache(maxsize=None)
def shortened(unit: Glyphs) -> frozenset[Glyphs]:
    return frozenset(unit[:place] + unit[place + 1 :] for place in range(len(unit)))


@functools.lru_cache(maxsize=None)
def units_of(form: str, kind: str) -> list[tuple[Glyphs, str]]:
    wanted = {
        "labels": lambda unit: unit.kind == "L",
        "circles and rays": lambda unit: unit.kind == "K",
        "paragraphs of hand 1": lambda unit: unit.kind == "P" and unit.hand == HAND_OF_WHEEL,
        "paragraphs of all hands": lambda unit: unit.kind == "P",
    }[kind]

    return [(glyphs(unit.text), unit.page) for unit in material.book_units(form) if wanted(unit) and glyphs(unit.text)]


def glyphs(text: str) -> Glyphs:
    return corpus.glyphs_of(text, False)


if __name__ == "__main__":
    main()
