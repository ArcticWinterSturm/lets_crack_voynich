"""
Is "`op...` before `ot...`" in the first lines of paragraphs of B (14 against 4 among the neighbours `ofchey` / `otey`
of ring 3, carrier_stem_walk) the wheel, or the slope of the tall sign along the line?

Question  The first line of a paragraph writes `p` / `f` and the tall sign changes with the place in the line. If the
          words with the stems of the two neighbouring items only follow that slope, the order says nothing of the
          wheel.
Measure   class of a word = its first tall sign, a bench counted by its tall sign (`cph` is `p`): `pf` or `t`.
          1  of all pairs of consecutive words of a line with one `pf` and one `t` word: the share written `pf`
             first; apart for the pairs whose words have the stems of `ofchey` and `otey` (N4, ring 3) and for the
             rest; Fisher's exact test, one-sided, that the share of the stem pairs is the larger
          2  the mean relative place in the line (0 first word, 1 last) of `pf` words and of `t` words
          3  the share of pairs of consecutive words with an item of ring 3 (N4) that step one item backward, against
             the words of the line dealt only inside the thirds of the line (the place is kept), 1000 draws
Verdict   written before: SLOPE when the test of 1 has p > 0.1 or the null of 3 gives p > 0.05; MORE THAN SLOPE when
          both p < 0.01; else undecided.
Control   box.control, registered before the manuscript is measured. Planted texts of the shape of the first lines
          of B, words drawn from the first lines of B: S the `pf` words pulled to the start of the line, nothing
          tied to an item (must not say more than slope); W the same and after a word with the stem of `ofchey` the
          next word is, with a probability q, `otey` adjusted (must say it at q 0.5; q 0.25 and 0.1 are shown).
Text      the first lines of paragraphs of B as box.sources gives them, without the three lines the hypothesis of
          the walk was read from; the other lines beside.
Merged    the level N4 for the stems (stem_common.py); the first reading of a word for its tall sign.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_slope.py > results/2026-12-04_carrier_stem_walk/slope_run.txt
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

import stem_common as stems
import order_common as order
from box import control
from box import sources

SEED = 1204
EYE_PICKED = ("f66r.50", "f86v5.7", "f108v.20")
VARIANT = stems.Variant(3, "N4")
OTEY = 1
OFCHEY = 2
TALL_OF = {"t": "t", "k": "k", "p": "p", "f": "f", "cth": "t", "ckh": "k", "cph": "p", "cfh": "f"}
HOLDS = "p both < 0.01"
PULL = 0.5
THIRDS = 3
DRAWS = 1000
SLOPE = "S slope"
WHEEL = "W slope and item pair at {q}"
SHARES = (0.5, 0.25, 0.1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plants", type=int, default=20, help="planted texts of each kind")
    parser.add_argument("--only-plants", action="store_true", help="the probe of power: nothing of the manuscript")
    args = parser.parse_args()

    whole_b = sources.pages(language="B")
    b_text = stems.pages_text("B", whole_b).without(EYE_PICKED)
    first = b_text.only("B first lines", first=True)
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("item pair found", WHEEL.format(q=SHARES[0]), HOLDS, "at least 0.9"),
            control.Check("slope alone not found", SLOPE, HOLDS, "at most 0.1"),
        ),
        power=None,
        show=(
            "p both",
            "p fisher",
            "p thirds",
            "stem pairs",
            "stem share",
            "rest pairs",
            "rest share",
            "backward",
            "thirds mean",
        ),
        prediction=(
            "p both is the larger of p fisher (measure 1) and p thirds (measure 3). MORE THAN SLOPE when both are"
            " under 0.01; SLOPE when p fisher > 0.1 or p thirds > 0.05; else undecided. S (the pf words pulled to the"
            f" start, key of the place times {PULL}) says more than slope in at most 0.1 of the plants, W at q"
            f" {SHARES[0]} in at least 0.9; W at the smaller q are shown. Expected: SLOPE. The first lines write"
            " `p` at their start and `t` later whatever the word, so the pairs with the stems of the two items"
            " should be written `p` first as often as the other pairs."
        ),
        changes=(
            "a probe with --only-plants ran first, then the manuscript once (p fisher 0.0536, p thirds 0.0030, gate"
            " UNDECIDED); after that the file was only reformatted (black), no line of the measure, the rule or the"
            " plants changed, and this run repeats that one under the sha256 of the file as committed"
        ),
    )
    run = control.Control("carrier_stem_slope", rule, measure, seed=SEED, script=__file__, streams="row")
    print(sources.banner(whole_b, list(sources.wheel.glyphs(VARIANT.ring))))
    print(
        run.header(
            f"family modules: stem_common.py sha256 {sha(stems.__file__)}, order_common.py sha256 {sha(order.__file__)}"
        )
    )

    shape = tuple(len(line.words) for line in first.lines)
    pool = [word[0] for line in first.lines for word in line.words]
    book = stems.book_of([tuple(word.readings()[0]) for word in whole_b.words()])
    kinds = {SLOPE: 0.0, **{WHEEL.format(q=q): q for q in SHARES}}
    for kind, q in kinds.items():
        rows = [
            run.candidate(kind, f"{kind} {k}", planted(f"{kind} {k}", shape, pool, book, q, run.stream(kind, k)))
            for k in range(args.plants)
        ]
        found = sum(row.values["p both"] < 0.01 for row in rows)
        slope = sum(row.values["p fisher"] > 0.1 or row.values["p thirds"] > 0.05 for row in rows)
        print(
            f"  {kind}: more than slope in {found} of {len(rows)}, slope in {slope}; stem pairs {span(rows, 'stem pairs', 0)},"
            f" stem share {span(rows, 'stem share')}, rest share {span(rows, 'rest share')}, backward {span(rows, 'backward')}, thirds mean {span(rows, 'thirds mean')}",
            flush=True,
        )
    if args.only_plants:
        print(run.report())
        return

    row = run.manuscript("B first lines", first)
    for hand in ("2", "3"):
        of_hand = stems.pages_text(f"B hand {hand}", sources.pages(language="B", hands=hand)).without(EYE_PICKED)
        run.manuscript(
            f"B hand {hand} first lines", of_hand.only(f"B hand {hand} first lines", first=True), verdict=False
        )
    other = b_text.only("B other lines", first=False)
    run.manuscript("B other lines", other, verdict=False)
    verdict = run.verdict()
    print(run.report(verdict))
    print(gate(row.values, verdict))

    for text in (first, other):
        show_orders(text)
        show_places(text)
    show_pairs(first)


def measure(text: stems.Text, rng: random.Random) -> dict:
    orders = order_counts(text)
    stem_first, stem_second = orders["stems", True], orders["stems", False]
    rest_first, rest_second = orders["rest", True], orders["rest", False]
    fisher = float(stats.fisher_exact([[stem_first, stem_second], [rest_first, rest_second]], alternative="greater")[1])

    sets = stems.sets_of(text, VARIANT)
    wheel = stems.Wheels(VARIANT.ring, VARIANT.view, stems.drawn_places(VARIANT.ring))
    backward = float(wheel.shares(stems.pairs_of(sets), ("backward",))["backward"][0])
    dealt = thirds_shuffled(sets, wheel, DRAWS, np.random.default_rng(rng.getrandbits(32)))
    thirds = order.tail_p(backward, dealt) if not np.isnan(backward) else 1.0
    return {
        "p both": max(fisher, thirds),
        "p fisher": fisher,
        "p thirds": thirds,
        "stem pairs": float(stem_first + stem_second),
        "stem share": share(stem_first, stem_second),
        "rest pairs": float(rest_first + rest_second),
        "rest share": share(rest_first, rest_second),
        "backward": backward,
        "thirds mean": statistics.fmean(dealt) if dealt else float("nan"),
    }


def first_tall(units: stems.Units) -> str:
    return next((TALL_OF[unit] for unit in units if unit in TALL_OF), "")


def tall_class(word: stems.Word) -> str:
    """`pf`, `t` or nothing: the first tall sign of the first reading of the word."""
    return {"p": "pf", "f": "pf", "t": "t"}.get(first_tall(word[0]), "")


def order_counts(text: stems.Text) -> collections.Counter:
    """Pairs of consecutive words with one `pf` and one `t` word, per group (stems / rest) and `pf` first or not."""
    out: collections.Counter = collections.Counter()
    for line in text.lines:
        for first, second in zip(line.words, line.words[1:]):
            classes = (tall_class(first), tall_class(second))
            if sorted(classes) != ["pf", "t"]:
                continue

            items = {*stems.item_set(first, VARIANT), *stems.item_set(second, VARIANT)}
            both = all(stems.item_set(word, VARIANT) for word in (first, second)) and {OTEY, OFCHEY} <= items
            out["stems" if both else "rest", classes[0] == "pf"] += 1
    return out


def share(first: int, second: int) -> float:
    return first / (first + second) if first + second else float("nan")


def thirds_shuffled(sets: tuple, wheel: stems.Wheels, draws: int, rng: np.random.Generator) -> list[float]:
    """The share of pairs that step one item backward with the words dealt inside every third of every line."""
    known = sorted({found for line in sets for found in line if found})
    number = {found: k for k, found in enumerate(known)}
    table = np.zeros((len(known), len(known)), dtype=bool)
    for first in known:
        for second in known:
            table[number[first], number[second]] = bool(wheel.bits((first, second))[0] & stems.BACKWARD)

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


def planted(
    name: str, shape: tuple[int, ...], pool: list[stems.Units], book: stems.Book, q: float, rng: random.Random
) -> stems.Text:
    """A text of `shape` of words of the pool with the pf words pulled to the start, and the item pair at q (module, Control)."""
    otey = order.items_of(VARIANT.ring)[OTEY]
    lines = []
    for number, length in enumerate(shape):
        drawn = [(rng.choice(pool),) for _ in range(length)]
        drawn.sort(key=lambda word: rng.random() * (PULL if tall_class(word) == "pf" else 1.0))
        for at in range(length - 1):
            if OFCHEY in stems.item_set(drawn[at], VARIANT) and rng.random() < q:
                drawn[at + 1] = (stems.adjusted(otey, book, rng),)
        lines.append(stems.Line(f"{name}.{number}", True, tuple("".join(word[0]) for word in drawn), tuple(drawn)))
    return stems.Text(name, tuple(lines))


def gate(values: dict, verdict) -> str:
    if verdict.word == "control failed":
        word = "UNDECIDED (the control failed)"
    elif values["p fisher"] < 0.01 and values["p thirds"] < 0.01:
        word = "MORE THAN SLOPE"
    elif values["p fisher"] > 0.1 or values["p thirds"] > 0.05:
        word = "SLOPE"
    else:
        word = "UNDECIDED"
    return f"B first lines: p fisher {values['p fisher']:.4f}, p thirds {values['p thirds']:.4f}\nGATE: {word}"


def show_orders(text: stems.Text) -> None:
    orders = order_counts(text)
    print(
        f"\nORDER {text.name}: pairs of consecutive words, one with p/f and one with t as the first tall sign: written p/f first / t first"
    )
    for group in ("stems", "rest"):
        first, second = orders[group, True], orders[group, False]
        print(f"  {group:5s}: {first:4d} / {second:4d}  share p/f first {share(first, second):.3f}")
    first = orders["stems", True] + orders["rest", True]
    second = orders["stems", False] + orders["rest", False]
    print(f"  all  : {first:4d} / {second:4d}  share p/f first {share(first, second):.3f}")


def show_places(text: stems.Text) -> None:
    places: dict[str, list[float]] = collections.defaultdict(list)
    for line in text.lines:
        for at, word in enumerate(line.words):
            if len(line.words) > 1:
                places[tall_class(word) or "other"].append(at / (len(line.words) - 1))
                if at:
                    places[f"{tall_class(word) or 'other'}, not the first word"].append(at / (len(line.words) - 1))
    print(f"PLACE {text.name}: mean relative place in the line (0 first word, 1 last)")
    for name in sorted(places):
        print(f"  {name:28s} {statistics.fmean(places[name]):.3f}  ({len(places[name])} words)")


def show_pairs(text: stems.Text) -> None:
    print(
        f"\nPAIRS {text.name}: the pairs of consecutive words with the stems of ofchey and otey, with their place in the line"
    )
    for line in text.lines:
        for at, (first, second) in enumerate(zip(line.words, line.words[1:])):
            found = (stems.item_set(first, VARIANT), stems.item_set(second, VARIANT))
            if sorted(found) == [(OTEY,), (OFCHEY,)]:
                way = "ofchey otey" if found[0] == (OFCHEY,) else "otey ofchey"
                print(
                    f"  {line.locus:10s} words {at + 1} and {at + 2} of {len(line.words)}: {line.written[at]} {line.written[at + 1]}  ({way})"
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
