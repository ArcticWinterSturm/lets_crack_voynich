"""
Is `daiin` a divider? On f66r the stem of `daiin` is written one way in eight words while `otey` is adjusted six ways
in seven. Does what a word carries (its adjustment, its tall sign, its run of `e`) change across a `daiin` more often
than across any other word of the line?

Divider   a word with the stem of the items `daiin` or `aiin` of ring 3 at N4 (`daiin`, `dain`, `aiin`, `ain`).
Measure   for every word of a line with a word on both sides (the middle), the two words beside it (the flanks), a
          flank that is itself a divider left out. A feature of a word, of its first reading:
            adjustment  (prefix cut by N1, its longest run of `e`, its ending) of stem_common.adjustment
            tall        its first tall sign, a bench counted by its tall sign; both flanks must have one
            e run       its longest run of `e`, 0 with none
            prefix, ending  the parts of the adjustment, apart
          The value is the share of flank pairs with a different feature when the middle is a divider minus the share
          when it is not. Registered: 1 adjustment, all words; 3 tall. Beside: the e run, the parts, and the
          adjustment only where both flanks have the stem of `otey` or `ofchey` (N4) or neither has.
Null      the places of the dividers of every line drawn again among the places of the line (as many per line), 1000
          draws; p is the upper tail (changes more often across a divider), the lower tail is printed.
Verdict   written before, for 1 and for 3: DIVIDES when p < 0.01 and the control passed.
Control   box.control, registered before the manuscript is measured. Planted texts of the shape of B with as many
          dividers per line: a word is prefix + tall sign + run of `e` + ending, the four kept from the word before
          with a probability 0.6 and else drawn again at the frequencies of B; `daiin` overwrites random places. D
          the four are forced to change right at a divider at a half of them (must be found by 1 and by 3; at a
          quarter shown), N the dividers only scattered (must not be found by either).
Table     2: the last unit and the tall sign of the word before a divider and the first unit of the word after it,
          against all words and against what the seam alone gives (the words before other words starting with `d`,
          the words after other words ending with `aiin` / `ain`); the ten most frequent, no verdict.
Text      B whole (the verdict), its hands 2, 3, 5 and f66r from the paper transcript beside; without the three
          lines the hypothesis of the walk was read from.
Merged    the level N4 for the stems (stem_common.py); the first reading of a word for its features.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_divider.py > results/2026-12-04_carrier_stem_walk/divider_run.txt
"""

from __future__ import annotations

import random
import hashlib
import argparse
import statistics
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import stem_slope as slope
import stem_common as stems
import order_common as order
from box import control
from box import sources

SEED = 1204
EYE_PICKED = ("f66r.50", "f86v5.7", "f108v.20")
VARIANT = stems.Variant(3, "N4")
DIVIDER_ITEMS = {0, 26, 27}
CARRIER_ITEMS = {1, 2}
HOLDS = "p adjustment < 0.01"
BOTH = "p worst < 0.01"
EITHER = "p best < 0.01"
KEEP = 0.6
DRAWS = 1000
DIVIDES = "D changes at a divider at {h}"
SCATTERED = "N dividers scattered"
SHARES = (0.5, 0.25)
VIEWS = (
    "adjustment",
    "tall",
    "e run",
    "prefix",
    "ending",
    "adjustment, otey/ofchey flanks",
    "adjustment, other flanks",
)
SHOWN = 12


@dataclass(frozen=True)
class Middles:
    """Every middle word of a text: its line, whether it is a divider, and per view valid and changed."""

    line: np.ndarray
    place: np.ndarray
    length: np.ndarray
    divider: np.ndarray
    dividers_of_line: np.ndarray
    valid: dict[str, np.ndarray]
    changed: dict[str, np.ndarray]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plants", type=int, default=20, help="planted texts of each kind")
    parser.add_argument("--only-plants", action="store_true", help="the probe of power: nothing of the manuscript")
    args = parser.parse_args()

    whole_b = sources.pages(language="B")
    b_text = stems.Text("B", stems.pages_text("B", whole_b).without(EYE_PICKED).lines)
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("change at a divider found by both", DIVIDES.format(h=SHARES[0]), BOTH, "at least 0.9"),
            control.Check("scattered dividers found by neither", SCATTERED, EITHER, "at most 0.1"),
        ),
        power=None,
        show=("p adjustment", "adjustment", "p tall", "tall", "p e run", "e run", "middles", "dividers"),
        prediction=(
            "the value of a feature is the share of flank pairs that differ across a divider minus the share across"
            " any other word; p its upper tail against the dividers of every line placed again. p worst is the"
            " larger and p best the smaller of p adjustment and p tall. DIVIDES for the adjustment (1) when p"
            " adjustment < 0.01, for the tall sign (3) when p tall < 0.01, each only with the control passed: D at"
            f" {SHARES[0]} found by both in at least 0.9 of the plants, N by either in at most 0.1. Expected: no for"
            " both. `daiin` stands where the seam puts it; nothing known says the words on its two sides differ more"
            " than the words on the two sides of any other word."
        ),
        changes="nothing of the manuscript was measured by this code before",
    )
    run = control.Control("carrier_stem_divider", rule, measure, seed=SEED, script=__file__, streams="row")
    print(sources.banner(whole_b, list(sources.wheel.glyphs(VARIANT.ring))))
    print(
        run.header(
            f"family modules: stem_common.py sha256 {sha(stems.__file__)}, stem_slope.py sha256 {sha(slope.__file__)}"
        )
    )

    words = [tuple(word.readings()[0]) for word in whole_b.words()]
    book = stems.book_of(words)
    talls = stems.weighted(collections.Counter(tall for tall in map(slope.first_tall, words) if tall))
    shape = tuple((len(line.words), sum(is_divider(word) for word in line.words)) for line in b_text.lines)
    kinds = {SCATTERED: 0.0, **{DIVIDES.format(h=h): h for h in SHARES}}
    for kind, h in kinds.items():
        rows = [
            run.candidate(kind, f"{kind} {k}", planted(f"{kind} {k}", shape, book, talls, h, run.stream(kind, k)))
            for k in range(args.plants)
        ]
        print(
            f"  {kind}: found by the adjustment in {sum(row.values['p adjustment'] < 0.01 for row in rows)} of {len(rows)},"
            f" by the tall sign in {sum(row.values['p tall'] < 0.01 for row in rows)}; adjustment {span(rows, 'adjustment')}, tall {span(rows, 'tall')}",
            flush=True,
        )
    if args.only_plants:
        print(run.report())
        return

    row = run.manuscript("B", b_text)
    beside = {"B": b_text}
    for hand in ("2", "3", "5"):
        of_hand = stems.pages_text(f"B hand {hand}", sources.pages(language="B", hands=hand)).without(EYE_PICKED)
        beside[of_hand.name] = of_hand
    beside["f66r"] = stems.paper_f66r().without(EYE_PICKED)
    for name, text in beside.items():
        if name != "B":
            run.manuscript(name, text, verdict=False)
    verdict = run.verdict()
    print(run.report(verdict))
    print(gate(row.values, verdict))

    for text in beside.values():
        show_views(text)
    show_seam(b_text)
    show_cases(beside["f66r"])
    show_cases(b_text, only_carriers=True)


def measure(text: stems.Text, rng: random.Random) -> dict:
    found = values_of(middles_of(text), ("adjustment", "tall", "e run"), np.random.default_rng(rng.getrandbits(32)))
    out = {"middles": float(found["middles"]), "dividers": float(found["dividers"])}
    for view in ("adjustment", "tall", "e run"):
        out[view] = found[view][0]
        out[f"p {view}"] = found[view][1]
    out["p worst"] = max(out["p adjustment"], out["p tall"])
    out["p best"] = min(out["p adjustment"], out["p tall"])
    return out


def is_divider(word: stems.Word) -> bool:
    return bool(DIVIDER_ITEMS & set(stems.item_set(word, VARIANT)))


def is_carrier(word: stems.Word) -> bool:
    return bool(CARRIER_ITEMS & set(stems.item_set(word, VARIANT)))


def features(word: stems.Word) -> dict[str, object]:
    found = stems.adjustment(word[0])
    run = max(found.e_runs, default=0)
    return {
        "adjustment": (found.prefix, run, found.ending),
        "tall": slope.first_tall(word[0]) or None,
        "e run": run,
        "prefix": found.prefix,
        "ending": found.ending,
    }


def middles_of(text: stems.Text) -> Middles:
    rows: dict[str, list] = collections.defaultdict(list)
    dividers_of_line = []
    for number, line in enumerate(text.lines):
        marks = [is_divider(word) for word in line.words]
        dividers_of_line.append(sum(marks))
        found = [features(word) for word in line.words]
        carriers = [is_carrier(word) for word in line.words]
        for at in range(len(line.words)):
            rows["line"].append(number)
            rows["place"].append(at)
            rows["length"].append(len(line.words))
            rows["divider"].append(marks[at])
            inside = 0 < at < len(line.words) - 1 and not marks[at - 1] and not marks[at + 1]
            for view in VIEWS:
                feature = view.split(",")[0]
                valid = inside and found[at - 1][feature] is not None and found[at + 1][feature] is not None
                if valid and view.endswith("otey/ofchey flanks"):
                    valid = carriers[at - 1] and carriers[at + 1]
                elif valid and view.endswith("other flanks"):
                    valid = not carriers[at - 1] and not carriers[at + 1]
                rows[f"valid {view}"].append(valid)
                rows[f"changed {view}"].append(valid and found[at - 1][feature] != found[at + 1][feature])
    return Middles(
        np.array(rows["line"]),
        np.array(rows["place"]),
        np.array(rows["length"]),
        np.array(rows["divider"], dtype=bool),
        np.array(dividers_of_line),
        {view: np.array(rows[f"valid {view}"], dtype=bool) for view in VIEWS},
        {view: np.array(rows[f"changed {view}"], dtype=bool) for view in VIEWS},
    )


def difference(middles: Middles, view: str, chosen: np.ndarray) -> tuple[float, float, int]:
    """The share changed across the chosen middles, across the others, and the number of chosen valid middles."""
    valid, changed = middles.valid[view], middles.changed[view]
    across, plain = valid & chosen, valid & ~chosen
    if not across.any() or not plain.any():
        return float("nan"), float("nan"), int(across.sum())
    return float(changed[across].mean()), float(changed[plain].mean()), int(across.sum())


def values_of(middles: Middles, views: tuple[str, ...], rng: np.random.Generator) -> dict:
    """Per view (value, upper p, lower p, share across, share elsewhere, pairs across) against the dividers placed again."""
    drawn = {view: difference(middles, view, middles.divider) for view in views}
    nulls: dict[str, list[float]] = {view: [] for view in views}
    starts = np.concatenate([[0], np.cumsum(np.bincount(middles.line))[:-1]])
    for _ in range(DRAWS):
        order_ = np.lexsort((rng.random(len(middles.line)), middles.line))
        rank = np.empty(len(order_), dtype=np.int64)
        rank[order_] = np.arange(len(order_)) - starts[middles.line[order_]]
        chosen = rank < middles.dividers_of_line[middles.line]
        for view in views:
            across, plain, _ = difference(middles, view, chosen)
            nulls[view].append(across - plain)

    out: dict = {"middles": len(middles.line), "dividers": int(middles.divider.sum())}
    for view in views:
        across, plain, pairs = drawn[view]
        null = [x for x in nulls[view] if not np.isnan(x)]
        value = across - plain
        if np.isnan(value) or len(null) < 2:
            out[view] = (float("nan"), 1.0, 1.0, across, plain, pairs)
            continue
        lower = (1 + sum(x <= value for x in null)) / (1 + len(null))
        out[view] = (value, order.tail_p(value, null), lower, across, plain, pairs)
    return out


def planted(
    name: str, shape: tuple[tuple[int, int], ...], book: stems.Book, talls: tuple, h: float, rng: random.Random
) -> stems.Text:
    """A text of `shape` (words, dividers per line) of words that keep prefix, tall sign, run and ending (module, Control)."""

    def drawn() -> tuple:
        return (
            rng.choices(*book.prefixes)[0],
            rng.choices(*talls)[0],
            rng.choices(*book.e_runs)[0],
            rng.choices(*book.y_endings)[0],
        )

    lines = []
    for number, (length, dividers) in enumerate(shape):
        places = set(rng.sample(range(length), dividers))
        state = drawn()
        states = []
        for at in range(length):
            if at and rng.random() >= KEEP:
                state = drawn()
            if at >= 2 and at - 1 in places and rng.random() < h:
                while state[1] == states[at - 2][1] or (state[0], state[3]) == (states[at - 2][0], states[at - 2][3]):
                    state = drawn()
            states.append(state)
        words = [
            ("d", "aiin") if at in places else (*prefix, tall, *("e",) * run, *ending)
            for at, (prefix, tall, run, ending) in enumerate(states)
        ]
        lines.append(
            stems.Line(
                f"{name}.{number}", False, tuple("".join(word) for word in words), tuple((word,) for word in words)
            )
        )
    return stems.Text(name, tuple(lines))


def gate(values: dict, verdict) -> str:
    lines = []
    for number, view in ((1, "adjustment"), (3, "tall")):
        if verdict.word == "control failed":
            word = "UNDECIDED (the control failed)"
        else:
            word = "DIVIDES" if values[f"p {view}"] < 0.01 else "NO"
        lines.append(f"GATE {number} ({view}), B: value {values[view]:+.4f}, p {values[f'p {view}']:.4f}: {word}")
    return "\n".join(lines)


def show_views(text: stems.Text) -> None:
    middles = middles_of(text)
    found = values_of(middles, VIEWS, np.random.default_rng(SEED))
    print(
        f"\nVIEWS {text.name}: {found['dividers']} dividers among {found['middles']} words; per feature the share of flank pairs that differ"
        " across a divider / across another word, pairs across a divider, the difference, p upper, p lower"
    )
    for view in VIEWS:
        value, upper, lower, across, plain, pairs = found[view]
        print(
            f"  {view:34s} {across:.3f} / {plain:.3f}  pairs {pairs:5d}  {value:+.4f}  p {upper:.4f}  lower {lower:.4f}"
        )


def show_seam(text: stems.Text) -> None:
    """Table 2: what stands before and after a divider against all words and against the seam of `d` and of `aiin`."""
    before: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    after: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    tall: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for line in text.lines:
        for first, second in zip(line.words, line.words[1:]):
            kinds = ["any word"]
            if is_divider(second):
                kinds.append("daiin, dain" if second[0][0] == "d" else "aiin, ain")
            elif second[0][0] == "d":
                kinds.append("other d- word")
            for kind in kinds:
                before[kind][first[0][-1]] += 1
                tall[kind][slope.first_tall(first[0]) or "none"] += 1

            kinds = ["any word"]
            if is_divider(first):
                kinds.append("a divider")
            elif first[0][-1] in ("aiin", "ain"):
                kinds.append("other -aiin / -ain word")
            for kind in kinds:
                after[kind][second[0][0]] += 1

    print(
        f"\nSEAM {text.name}: the last unit of the word BEFORE; count and share before daiin / dain, before aiin / ain, before another word starting with d, before any word"
    )
    print_shares(before, ("daiin, dain", "aiin, ain", "other d- word", "any word"))
    print("  the first tall sign of the word BEFORE, the same columns")
    print_shares(tall, ("daiin, dain", "aiin, ain", "other d- word", "any word"))
    print(
        "  the first unit of the word AFTER; count and share after a divider, after another word ending -aiin / -ain, after any word"
    )
    print_shares(after, ("a divider", "other -aiin / -ain word", "any word"))


def print_shares(found: dict[str, collections.Counter], columns: tuple[str, ...]) -> None:
    totals = {column: sum(found[column].values()) for column in columns}
    print("    " + "  ".join(f"{column} ({totals[column]})" for column in columns))
    for unit, count in found[columns[0]].most_common(10):
        cells = "  ".join(
            f"{found[column][unit] / totals[column]:.3f}" if totals[column] else "-" for column in columns
        )
        print(f"    {unit:6s} {count:5d}  {cells}")


def show_cases(text: stems.Text, only_carriers: bool = False) -> None:
    note = ", both flanks with the stem of otey / ofchey" if only_carriers else ""
    print(
        f"\nCASES {text.name}{note}: the word before a divider, the divider, the word after; adjustment as prefix/runs of e/ending"
    )
    shown = 0
    for line in text.lines:
        for at in range(1, len(line.words) - 1):
            flanks = (line.words[at - 1], line.words[at + 1])
            if not is_divider(line.words[at]) or any(is_divider(word) for word in flanks):
                continue
            if only_carriers and not all(is_carrier(word) for word in flanks):
                continue
            if shown == SHOWN:
                return

            shown += 1
            first, second = (features(word) for word in flanks)
            changed = "changes" if first["adjustment"] != second["adjustment"] else "the same"
            talls = f"{first['tall'] or '-'} -> {second['tall'] or '-'}"
            print(
                f"  {line.locus:10s} {line.written[at - 1]:12s} {stems.adjustment(flanks[0][0])!s:14s} | {line.written[at]:6s} |"
                f" {line.written[at + 1]:12s} {stems.adjustment(flanks[1][0])!s:14s} {changed}; tall {talls}"
            )


def span(rows: list, key: str) -> str:
    found = [row.values[key] for row in rows if not np.isnan(row.values[key])]
    return f"{min(found):+.3f} to {max(found):+.3f} (median {statistics.median(found):+.3f})" if found else "-"


def sha(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    main()
