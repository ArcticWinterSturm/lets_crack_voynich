"""
Do the fifteen words on the margin of f66r look like a sample of the inscriptions of ring 1 of the f57v wheel, not
like text? A second reading of a reported finding (`ch` / `sh` / bench in 0 of 15, `-dy` in 0 of 15, against 49.8 %
and 30.1 % in the body of f66r, with a binomial p over tokens): an independent second reading of the data (30 Nov 2026).

Text      the margin: the fifteen words of the paper transliteration (box.sources.f66r.paper_rows), their units
          from box.sources.f66r.column(); the body: box.sources.f66r.lines("paper"); labels: box.sources.words
          (kind L) of the whole book without f66r and f57v; ring 1: box.wheel.cut.items(1).
          Every pool holds only words of two and more units of written signs (the margin's shortest has three).
Measure   1. Counts over the fifteen words of features named before the look: a `ch` / `sh` / bench, ending `dy`,
             an `e`, a gallows, beginning `qo`, ending `y`, a unit of the family of `a`; the mean length in units.
          2. Words that are an item of the wheel exactly (ring 1; rings 1, 3, 4), and words that share a beginning
             of two and more units with an item of ring 1.
          3. The profile of the fifteen (first unit; last unit; both) against a pool: Jensen-Shannon divergence
             to the pool without a sample of fifteen.
Nulls     fifteen words drawn without replacement (10 000 draws) from (i) the body of f66r, (ii) the labels of the
          book, (iii) the items of ring 1. For 1 and 2: the share of draws with a count at most / at least the
          margin's. For 3, paired: in every draw fifteen words S leave the pool, the rest is R; p = the share of
          draws in which JS(S, R) >= JS(margin, R): how often a true sample of the pool is at least as far from
          the rest as the margin is. No binomial p over tokens.
Control   for 3: fifteen words of one pool measured against another pool (300 samples, 1 000 draws each): the share
          rejected at p <= 0.05 is the power of the test to tell the two pools apart at fifteen words; a sample
          against its own pool gives the false alarm rate (not for ring 1: with fifteen of its thirty items held
          out nothing is left to draw a sample and a rest from).
Merged    nothing.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-30_overeni ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-30_overeni/margin_as_ring1.py
"""

from __future__ import annotations

import sys
import random
from collections import Counter
from collections.abc import Callable

import second_common as common
from box import sources
from box.sources import f66r
from box.sources import wheel as wheel_source

SEED = 1130
DRAWS = 10_000
POWER_SAMPLES = 300
POWER_DRAWS = 1000
FEATURES: dict[str, Callable[[common.Units], bool]] = {
    "ch / sh / bench": lambda units: any(unit in common.BENCH_SIGNS for unit in units),
    "ends dy": lambda units: units[-2:] == ("d", "y"),
    "has e": lambda units: "e" in units,
    "has a gallows": lambda units: any(unit in common.GALLOWS for unit in units),
    "begins qo": lambda units: units[:2] == ("q", "o"),
    "ends y": lambda units: units[-1] == "y",
    "has a of the family": lambda units: any(unit.startswith("a") for unit in units),
}
PROFILES: dict[str, Callable[[common.Units], common.Units]] = {
    "first unit": common.first_unit,
    "last unit": common.last_units(1),
    "first + last": lambda units: (units[0], units[-1]),
}


def main() -> None:
    margin = margin_words()
    body_lines = f66r.lines("paper")
    labels = [word for word in sources.words(kind="L") if word.page not in ("f66r", "f57v")]
    print(sources.banner(body_lines[0][0], labels[0], list(wheel_source.rings()[1])))

    pools = {
        "body of f66r": as_pool(common.units_of(word) for line in body_lines for word in line),
        "labels of the book": as_pool(common.units_of(word) for word in labels),
        "ring 1 items": [units for _, units in common.wheel_items((1,), common.MIN_WORD_UNITS)],
    }
    print(f"\nthe margin ({len(margin)}): {' '.join(common.text_of(units) for units in margin)}")
    for name, pool in pools.items():
        print(f"pool {name}: {len(pool)} words of {common.MIN_WORD_UNITS}+ units, {len(set(pool))} different")
    print(f"ring 1 items: {' '.join(common.text_of(units) for units in pools['ring 1 items'])}")

    print_features(margin, pools)
    print_overlap(margin, pools)
    print_profiles(margin, pools)
    print_power(pools)


def margin_words() -> list[common.Units]:
    """
    The fifteen words of the margin in units.

    Raises:
        ValueError: The column of the sources and the paper transliteration name different words.
    """
    paper = [row.word for row in f66r.paper_rows() if row.word]
    column = [sign.word for sign in f66r.column() if sign.kind == "word"]
    if [word.written for word in column] != paper:
        raise ValueError(f"the margin of the column {[w.written for w in column]} is not the paper's {paper}")

    return [common.units_of(word) for word in column]


def as_pool(words) -> list[common.Units]:
    return [units for units in words if common.is_written(units) and len(units) >= common.MIN_WORD_UNITS]


def print_features(margin: list[common.Units], pools: dict[str, list[common.Units]]) -> None:
    print(f"\n1. FEATURES: the margin's count of 15; per pool the share of words with it, the mean count in 15 drawn, P(count <= margin's), P(count >= margin's); {DRAWS} draws")
    counts = {name: sum(test(units) for units in margin) for name, test in FEATURES.items()}
    length = common.mean([len(units) for units in margin])
    for pool_name, pool in pools.items():
        rng = random.Random(SEED)
        samples = [rng.sample(pool, len(margin)) for _ in range(DRAWS)]
        print(f"  against {pool_name}")
        outside = 0
        for name, test in FEATURES.items():
            draws = [sum(test(units) for units in sample) for sample in samples]
            low = common.share_at_most(draws, counts[name])
            high = common.share_at_least(draws, counts[name])
            outside += min(low, high) <= 0.025
            share = sum(test(units) for units in pool) / len(pool)
            print(f"    {name:20s} margin {counts[name]:2d}   pool {100 * share:5.1f} %   mean in 15 {common.mean(draws):5.2f}   P(<=) {low:.4f}   P(>=) {high:.4f}")

        draws = [common.mean([len(units) for units in sample]) for sample in samples]
        low = common.share_at_most(draws, length)
        high = common.share_at_least(draws, length)
        outside += min(low, high) <= 0.025
        print(f"    {'mean units per word':20s} margin {length:4.2f}   pool mean {common.mean([len(u) for u in pool]):4.2f}                    P(<=) {low:.4f}   P(>=) {high:.4f}")
        print(f"    features where the margin is outside the middle 95 % of the draws: {outside} of {len(FEATURES) + 1}")


def print_overlap(margin: list[common.Units], pools: dict[str, list[common.Units]]) -> None:
    ring1 = set(pools["ring 1 items"])
    inscribed = {units for _, units in common.wheel_items(common.INSCRIBED_RINGS, common.MIN_WORD_UNITS)}
    measures: dict[str, Callable[[common.Units], bool]] = {
        "is an item of ring 1": lambda units: units in ring1,
        "is an item of rings 1, 3, 4": lambda units: units in inscribed,
        "shares 2+ first units with an item of ring 1": lambda units: any(units[:2] == item[:2] for item in ring1),
    }
    print(f"\n2. WORDS OF THE WHEEL: the margin's count of 15, and 15 words drawn from the text; {DRAWS} draws")
    for name, test in measures.items():
        found = [common.text_of(units) for units in margin if test(units)]
        print(f"  {name}: margin {len(found)} ({' '.join(found)})")
        for pool_name in ("body of f66r", "labels of the book"):
            rng = random.Random(SEED)
            draws = [sum(test(units) for units in rng.sample(pools[pool_name], len(margin))) for _ in range(DRAWS)]
            print(f"    15 of {pool_name:20s} mean {common.mean(draws):5.2f}   P(>= margin's) {common.share_at_least(draws, len(found)):.4f}")


def print_profiles(margin: list[common.Units], pools: dict[str, list[common.Units]]) -> None:
    print(f"\n3. PROFILE: p = share of draws in which a true sample of 15 of the pool is at least as far (JS) from the rest of the pool as the margin; {DRAWS} draws")
    for pool_name, pool in pools.items():
        cells = []
        for name, feature in PROFILES.items():
            p, own, sample = paired_p(margin, pool, feature, random.Random(SEED), DRAWS)
            cells.append(f"{name}: p {p:.4f} (JS margin {own:.3f}, sample {sample:.3f})")
        print(f"  against {pool_name:20s} " + "   ".join(cells))


def print_power(pools: dict[str, list[common.Units]]) -> None:
    print(f"\n4. CONTROL OF 3 (first + last unit): 15 words of the row's pool tested as a sample of the column's pool, share with p <= 0.05; {POWER_SAMPLES} samples, {POWER_DRAWS} draws each")
    names = list(pools)
    print("  from \\ tested against   " + "   ".join(f"{name:20s}" for name in names))
    rng = random.Random(SEED + 1)
    feature = PROFILES["first + last"]
    for source in names:
        cells = []
        for target in names:
            if source == target and len(pools[target]) < 3 * 15:
                cells.append(f"{'pool too small':>20s}")
                continue

            rejected = 0
            for _ in range(POWER_SAMPLES):
                sample = rng.sample(pools[source], 15)
                pool = without(pools[target], sample) if source == target else pools[target]
                rejected += paired_p(sample, pool, feature, rng, POWER_DRAWS)[0] <= 0.05
            cells.append(f"{rejected / POWER_SAMPLES:20.3f}")
        print(f"  {source:24s} " + "   ".join(cells))


def paired_p(words: list[common.Units], pool: list[common.Units], feature, rng: random.Random, draws: int) -> tuple[float, float, float]:
    """(p, mean JS of the words to the rest, mean JS of a true sample to the rest) over `draws` splits of the pool."""
    whole = common.profile(pool, feature)
    own = common.profile(words, feature)
    count = len(words)
    at_least = 0
    own_total = 0.0
    sample_total = 0.0
    for _ in range(draws):
        sample = common.profile(rng.sample(pool, count), feature)
        rest = whole - sample
        of_words = common.jensen_shannon(own, rest)
        of_sample = common.jensen_shannon(sample, rest)
        at_least += of_sample >= of_words
        own_total += of_words
        sample_total += of_sample

    return at_least / draws, own_total / draws, sample_total / draws


def without(pool: list[common.Units], sample: list[common.Units]) -> list[common.Units]:
    left = Counter(sample)
    kept = []
    for units in pool:
        if left[units]:
            left[units] -= 1
            continue

        kept.append(units)

    return kept


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
