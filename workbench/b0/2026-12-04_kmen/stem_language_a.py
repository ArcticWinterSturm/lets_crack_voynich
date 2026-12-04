"""
One question on the material the hypothesis was not read from: does language A write the nest of ring 3 too? In the
first lines of paragraphs of B the stems of the neighbouring items `daiin`, `otey`, `ofchey` follow each other against
the order of reading (`ofchey` then `otey`, `otey` then `daiin`) more often than the place in the line gives.

Measure   ONE variant, no correction: ring 3, level N4, exact match, every item a place; the share of pairs of
          consecutive words of a line with an item of ring 3 each that step one item BACKWARD (stem_common.py), on
          the first lines of paragraphs of language A.
Nulls     a the ring dealt matched, b its items in a random order (9999 wheels each), d the words of the line dealt
          only inside the thirds of the line (1000 draws). It holds when p < 0.01 against b and against d.
Nest      a nest pair is two consecutive words with the stems of `daiin` (items 0, 26) and `otey` (1), or of `otey`
          and `ofchey` (2), in either order. The backward steps of the measure are counted over every item of the
          ring, as a ring in a random order has no nest; the nest pairs are counted beside.
Verdict   written before, one of three: A WRITES IT TOO when it holds; A NEARLY LACKS THE THREE, NOT DECIDABLE when
          the first lines of A have fewer nest pairs than the median of the weakest planted text that is found in
          at least 18 of 20 (the number needed is printed); else A DOES NOT WRITE IT.
Control   box.control, registered before the manuscript is measured. Planted texts of the shape of the first lines
          of A (as many lines and words), words drawn from the first lines of A: after a word with the stem of
          `ofchey` the next word is `otey` adjusted, and after a word with the stem of `otey` it is `daiin`, each
          with a probability q of 0.5, 0.25, 0.1 (shown: found of 20), and q 0 (must not be found).
Beside    no verdict: the other lines of A, A by the hands that write it, the same step forward, the counts of the
          three stems and of their pairs, the order of `p` / `f` against `t` (stem_slope.order_counts), every nest
          pair of A printed.
Text      language A as box.sources gives it (ZL).
Merged    the level N4 for the stems; the first reading of a word for its tall sign.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_language_a.py > results/2026-12-04_carrier_stem_walk/language_a_run.txt
"""

from __future__ import annotations

import random
import hashlib
import argparse
import statistics
import collections
from pathlib import Path

import numpy as np
from scipy import stats

import stem_slope as slope
import stem_common as stems
import order_common as order
from box import control
from box import sources

SEED = 1204
VARIANT = stems.Variant(3, "N4")
DAIIN = (0, 26)
OTEY = 1
OFCHEY = 2
NAMES = {"daiin": set(DAIIN), "otey": {OTEY}, "ofchey": {OFCHEY}}
NEST = (("daiin", "otey"), ("otey", "ofchey"))
HOLDS = "p both < 0.01"
WHEEL_DRAWS = 9999
LINE_DRAWS = 1000
THIRDS = 3
PLANT = "pair of the wheel at {q}"
NONE = "no pair of the wheel"
SHARES = (0.5, 0.25, 0.1)
FOUND_ENOUGH = 18
WHEELS: dict[str, stems.Wheels] = {}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plants", type=int, default=20, help="planted texts of each kind")
    parser.add_argument("--only-plants", action="store_true", help="the probe of power: nothing of the manuscript")
    args = parser.parse_args()

    whole_a = sources.pages(language="A")
    a_text = stems.pages_text("A", whole_a)
    first = a_text.only("A first lines", first=True)
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("pair of the wheel found", PLANT.format(q=SHARES[0]), HOLDS, "at least 0.9"),
            control.Check("no pair not found", NONE, HOLDS, "at most 0.1"),
        ),
        power=None,
        show=("p both", "backward", "pairs", "nest pairs", "a mean", "p a", "b mean", "p b", "d mean", "p d"),
        prediction=(
            "one variant: ring 3, N4, the share of pairs that step one item backward, the first lines of paragraphs"
            " of A; p both is the larger of the tail p against null b and null d. It holds when p both < 0.01. The"
            " plant at q 0.5 is found in at least 0.9 of the texts, the text with no pair in at most 0.1; q 0.25 and"
            " 0.1 are shown. The verdict, in words: A WRITES IT TOO when it holds; NOT DECIDABLE when the first"
            f" lines of A have fewer nest pairs than the median of the weakest plant found in at least {FOUND_ENOUGH}"
            " of 20; else A DOES NOT WRITE IT. Expected: NOT DECIDABLE. A writes `daiin` often but hardly any"
            " `-edy`, and its first lines are 234; the stems of `otey` and `ofchey` next to each other should be a"
            " handful."
        ),
        changes="nothing of language A was measured by this code before",
    )
    run = control.Control("carrier_stem_language_a", rule, measure, seed=SEED, script=__file__, streams="row")
    print(sources.banner(whole_a, list(sources.wheel.glyphs(VARIANT.ring))))
    print(
        run.header(
            f"family modules: stem_common.py sha256 {sha(stems.__file__)}, stem_slope.py sha256 {sha(slope.__file__)}"
        )
    )
    WHEELS["drawn"] = stems.Wheels(VARIANT.ring, VARIANT.view, stems.drawn_places(VARIANT.ring))
    for null in ("a", "b"):
        WHEELS[null] = stems.Wheels(
            VARIANT.ring, VARIANT.view, stems.null_places(VARIANT.ring, null, WHEEL_DRAWS, SEED)
        )

    shape = tuple(len(line.words) for line in first.lines)
    pool = [word[0] for line in first.lines for word in line.words]
    book = stems.book_of([tuple(word.readings()[0]) for word in whole_a.words()])
    kinds = {NONE: 0.0, **{PLANT.format(q=q): q for q in SHARES}}
    needed = None
    for kind, q in kinds.items():
        rows = [
            run.candidate(kind, f"{kind} {k}", planted(f"{kind} {k}", shape, pool, book, q, run.stream(kind, k)))
            for k in range(args.plants)
        ]
        found = sum(row.values["p both"] < 0.01 for row in rows)
        median = statistics.median(row.values["nest pairs"] for row in rows)
        if q and found >= FOUND_ENOUGH:
            needed = median
        print(
            f"  {kind}: found in {found} of {len(rows)}; nest pairs {span(rows, 'nest pairs', 0)}, pairs {span(rows, 'pairs', 0)},"
            f" backward {span(rows, 'backward')}, b mean {span(rows, 'b mean')}, d mean {span(rows, 'd mean')}",
            flush=True,
        )
    print(
        f"  nest pairs needed (the median of the weakest plant found in at least {FOUND_ENOUGH} of {args.plants}): {needed}"
    )
    if args.only_plants:
        print(run.report())
        return

    row = run.manuscript("A first lines", first)
    other = a_text.only("A other lines", first=False)
    beside = {"A first lines": first, "A other lines": other}
    for hand in sorted({word.hand for word in whole_a.words()}):
        of_hand = stems.pages_text(f"A hand {hand}", sources.pages(language="A", hands=hand))
        beside[f"A hand {hand} first lines"] = of_hand.only(f"A hand {hand} first lines", first=True)
        beside[f"A hand {hand} other lines"] = of_hand.only(f"A hand {hand} other lines", first=False)
    for name, text in beside.items():
        if name != "A first lines":
            run.manuscript(name, text, verdict=False)
    verdict = run.verdict()
    print(run.report(verdict))
    print(gate(row.values, needed, verdict))

    for text in beside.values():
        show_directions(text)
    for text in (first, other):
        show_counts(text)
        slope.show_orders(text)
        show_fisher(text)
    for text in (first, other):
        show_nest_pairs(text)


def measure(text: stems.Text, rng: random.Random) -> dict:
    return {
        **values_of(text, "backward", np.random.default_rng(rng.getrandbits(32))),
        "nest pairs": float(sum(nest_pairs(text).values())),
    }


def values_of(text: stems.Text, direction: str, rng: np.random.Generator) -> dict:
    sets = stems.sets_of(text, VARIANT)
    pairs = stems.pairs_of(sets)
    if not pairs:
        return {
            "p both": 1.0,
            "backward": float("nan"),
            "pairs": 0.0,
            "a mean": float("nan"),
            "p a": 1.0,
            "b mean": float("nan"),
            "p b": 1.0,
            "d mean": float("nan"),
            "p d": 1.0,
        }

    value = float(WHEELS["drawn"].shares(pairs, (direction,))[direction][0])
    a = order.against(value, WHEELS["a"].shares(pairs, (direction,))[direction])
    b = order.against(value, WHEELS["b"].shares(pairs, (direction,))[direction])
    dealt = thirds_shuffled(sets, direction, LINE_DRAWS, rng)
    d = (statistics.fmean(dealt), order.tail_p(value, dealt)) if dealt else (float("nan"), 1.0)
    return {
        "p both": max(b[2], d[1]),
        "backward": value,
        "pairs": float(sum(pairs.values())),
        "a mean": a[0],
        "p a": a[2],
        "b mean": b[0],
        "p b": b[2],
        "d mean": d[0],
        "p d": d[1],
    }


def thirds_shuffled(sets: tuple, direction: str, draws: int, rng: np.random.Generator) -> list[float]:
    """Null d: the share of pairs that step one item the way named with the words dealt inside every third of every line."""
    mask = stems.MEASURES[direction]
    known = sorted({found for line in sets for found in line if found})
    number = {found: k for k, found in enumerate(known)}
    table = np.zeros((len(known), len(known)), dtype=bool)
    for first in known:
        for second in known:
            table[number[first], number[second]] = bool(WHEELS["drawn"].bits((first, second))[0] & mask)

    word = np.array([number.get(found, -1) for line in sets for found in line], dtype=np.int64)
    line_of = np.repeat(np.arange(len(sets)), [len(line) for line in sets])
    third = np.concatenate([np.arange(len(line)) * THIRDS // len(line) for line in sets if line])
    inside = line_of[1:] == line_of[:-1]
    out = []
    for _ in range(draws):
        dealt = word[np.lexsort((rng.random(len(word)), third, line_of))]
        both = inside & (dealt[1:] >= 0) & (dealt[:-1] >= 0)
        steps = table[dealt[:-1][both], dealt[1:][both]]
        if len(steps):
            out.append(float(steps.mean()))
    return out


def stem_name(word: stems.Word) -> str:
    """Which of the three stems of the nest a word has: `daiin`, `otey`, `ofchey` or nothing."""
    found = set(stems.item_set(word, VARIANT))
    return next((name for name, items in NAMES.items() if found & items), "")


def is_nest(names: tuple[str, str]) -> bool:
    return all(names) and tuple(sorted(names, key=list(NAMES).index)) in NEST


def nest_pairs(text: stems.Text) -> collections.Counter:
    """The nest pairs of a text, per (stem of the first word, stem of the second)."""
    out: collections.Counter = collections.Counter()
    for line in text.lines:
        for first, second in zip(line.words, line.words[1:]):
            names = (stem_name(first), stem_name(second))
            if is_nest(names):
                out[names] += 1
    return out


def planted(
    name: str, shape: tuple[int, ...], pool: list[stems.Units], book: stems.Book, q: float, rng: random.Random
) -> stems.Text:
    """A text of `shape` of words of the pool; after `ofchey` comes `otey` adjusted, after `otey` `daiin`, each at q."""
    items = order.items_of(VARIANT.ring)
    lines = []
    for number, length in enumerate(shape):
        drawn = [(rng.choice(pool),) for _ in range(length)]
        for at in range(length - 1):
            stem = stem_name(drawn[at])
            if stem == "ofchey" and rng.random() < q:
                drawn[at + 1] = (stems.adjusted(items[OTEY], book, rng),)
            elif stem == "otey" and rng.random() < q:
                drawn[at + 1] = (stems.adjusted(items[DAIIN[0]], book, rng),)
        lines.append(stems.Line(f"{name}.{number}", True, tuple("".join(word[0]) for word in drawn), tuple(drawn)))
    return stems.Text(name, tuple(lines))


def gate(values: dict, needed: float | None, verdict) -> str:
    head = f"A first lines: {values['nest pairs']:.0f} nest pairs, needed {needed}; p b {values['p b']:.4f}, p d {values['p d']:.4f}"
    if verdict.word == "control failed":
        word = "UNDECIDED (the control failed)"
    elif values["p both"] < 0.01:
        word = "A WRITES IT TOO"
    elif needed is None or values["nest pairs"] < needed:
        word = "A NEARLY LACKS THE THREE, NOT DECIDABLE (the test has no power)"
    else:
        word = "A DOES NOT WRITE IT (the nest is the vocabulary of the first line of B)"
    return f"{head}\nGATE: {word}"


def show_directions(text: stems.Text) -> None:
    rng = np.random.default_rng(SEED)
    print(
        f"\nSTEP {text.name}: {len(text.lines)} lines, {sum(len(line.words) for line in text.lines)} words; ring 3 N4, the share of pairs that step one item, value, nulls as mean (tail p)"
    )
    for direction in ("backward", "forward"):
        found = values_of(text, direction, rng)
        print(
            f"  {direction:8s} {found['backward']:.3f} on {found['pairs']:.0f} pairs  a {found['a mean']:.3f} ({found['p a']:.4f})"
            f"  b {found['b mean']:.3f} ({found['p b']:.4f})  d {found['d mean']:.3f} ({found['p d']:.4f})"
        )


def show_counts(text: stems.Text) -> None:
    words = collections.Counter(stem_name(word) for line in text.lines for word in line.words)
    total = sum(words.values())
    pairs = nest_pairs(text)
    print(
        f"\nCOUNTS {text.name}: {total} words; with the stem of " + ", ".join(f"{name} {words[name]}" for name in NAMES)
    )
    print(
        "  nest pairs (first word then second): "
        + (", ".join(f"{first} {second} {count}" for (first, second), count in sorted(pairs.items())) or "none")
    )


def show_fisher(text: stems.Text) -> None:
    orders = slope.order_counts(text)
    table = [[orders["stems", True], orders["stems", False]], [orders["rest", True], orders["rest", False]]]
    print(
        f"  Fisher's exact test, one-sided, that the stem pairs are written p/f first more often: p {float(stats.fisher_exact(table, alternative='greater')[1]):.4f}"
    )


def show_nest_pairs(text: stems.Text) -> None:
    print(f"\nNEST PAIRS {text.name}: every pair, with its place in the line")
    for line in text.lines:
        for at, (first, second) in enumerate(zip(line.words, line.words[1:])):
            names = (stem_name(first), stem_name(second))
            if is_nest(names):
                way = "backward" if list(NAMES).index(names[0]) > list(NAMES).index(names[1]) else "forward"
                print(
                    f"  {line.locus:10s} words {at + 1} and {at + 2} of {len(line.words)}: {line.written[at]} {line.written[at + 1]}  ({names[0]} {names[1]}, {way})"
                )


def span(rows: list, key: str, digits: int = 3) -> str:
    found = [row.values[key] for row in rows if not np.isnan(row.values[key])]
    if not found:
        return "-"
    return f"{min(found):.{digits}f} to {max(found):.{digits}f} (median {statistics.median(found):.{digits}f})"


def sha(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    main()
