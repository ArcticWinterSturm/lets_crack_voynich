"""
A description without a verdict, printed from the sums of skip_measure.py: what the step that leaves a sign of the
inner piece out adds to the words one standing of the inner disc writes per stretch, on the drawn wheel and on the
nulls; how many words on `-edy` and on `-eody` are among them; what the freedom of the step costs; whether two
neighbouring stretches can share one turn and differ in the step only.

Question  Is `-edy` the copy that writes `-eody` with a sign left out: does the step add words on the drawn wheel
          beyond what it adds on a wheel with dealt items, and do neighbouring stretches share the turn?
Measure   skip_common, Sum and Pair. "gain" of a rule is its sum less the sum of the copy without a step (`never`)
          ON THE SAME WHEEL; only the gain of the drawn wheel against the gains of the nulls says anything, a step
          writes more words on any wheel.
Null      matched, ring, slip (20 wheels each), shift (20 draws of the borders on the drawn wheel); skip_common.
          `above` = of how many draws the drawn value stands strictly above.
Control   none of its own (skip_measure.py).
Merged    nothing.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_vynech/skip_describe.py results/2026-12-08_skip_step_two_discs/sums.npz > results/2026-12-08_skip_step_two_discs/describe_run.txt
"""

from __future__ import annotations

import argparse
import collections
from pathlib import Path

import numpy as np

import skip_common as common
from box.wheel import two_discs

NULLS = (*common.WHEEL_NULLS, common.SHIFT)
MAIN_SHAPE = "b row cut"
MAIN_DIAL = "drawn"
FULL_MODES = ("bare", "nest item", "nest edge", "slack")
SHORT = (common.NEVER, two_discs.ALWAYS, common.SECTION)
SHOWN_RULES = (("o", common.SECTION), ("o", two_discs.ALWAYS), ("o", "on3"), ("o", "off3"), ("o", "on4"))
SWITCHES = (
    ("f57r.1-5", "f57r.6-11"),
    ("f88v.6-10", "f88v.15-20"),
    ("f88v.15-20", "f88v.21-26"),
    ("f66r.52-53 sals", "f66r.54-56 qor"),
    ("f66r.54-56 qor", "f66r.57-58 dary"),
)
Found = dict[tuple[str, str], list[common.Sums]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("sums", type=Path)
    args = parser.parse_args()

    where = common.layout()
    found = loaded(args.sums)
    dials = sorted({dial for _, dial in found}, key=two_discs.DIALS.index)
    sizes = where.class_sizes()
    print(f"stretches {len(where.text.stretches)}, words {len(where.text.tokens)}, rules {len(common.rules())}")
    for unit, span in where.units.items():
        counts = ", ".join(f"{name} {sizes[c, list(span)].sum()}" for c, name in enumerate(common.CLASSES))
        print(f"  {unit}: {len(span)} stretches, words {counts}; pairs of neighbours {where.unit_of_pair(unit).sum()}")
    print(f"dials {dials}, draws per null {len(found[(NULLS[0], dials[0])])}")

    print_summary(found, where)
    for unit in where.units:
        for r, mode in enumerate(common.MODES):
            print_rules(found, where, unit, r, MAIN_SHAPE, MAIN_DIAL, full=mode in FULL_MODES)
    for shape in common.SHAPES:
        for dial in dials:
            if (shape, dial) != (MAIN_SHAPE, MAIN_DIAL):
                for unit in where.units:
                    for mode in FULL_MODES:
                        print_rules(found, where, unit, list(common.MODES).index(mode), shape, dial, full=False)
    print_freedom(found, where, dials)
    print_pairs(found, where)

    drawn = common.counted_wheel(two_discs.Discs.drawn(), where, MAIN_DIAL)
    print_switches(drawn, where)
    for what, when in SHOWN_RULES:
        print_stretches(found, drawn, where, common.Rule(MAIN_SHAPE, what, when))


def print_summary(found: Found, where: common.Layout) -> None:
    """
    The step that leaves the `o` out, every mode on one page: the sum, its gain over the copy without a step, and
    the words on -edy and -eody, the drawn wheel beside the means of the nulls.
    """
    rules = common.rules()
    never = rules.index(common.Rule(MAIN_SHAPE))
    kinds = ("matched", "slip", "ring", common.SHIFT)
    print(f"\n== summary: the o left out, {MAIN_SHAPE}, dial {MAIN_DIAL} ==")
    print(
        "all = words written; gain = all less the copy without a step on the same wheel; null columns are means over the draws,"
    )
    print("`>` = of how many draws the drawn value stands above (for gain: the drawn gain above the gain of the draw)")
    print(
        f"{'unit':9} {'mode':11} {'rule':10} {'all':>5} {'gain':>5} {'-edy':>5} {'-eody':>5} | "
        + " | ".join(f"{kind}: all gain > -edy > -eody >" for kind in kinds)
    )
    for unit in where.units:
        for r, mode in enumerate(common.MODES):
            drawn = unit_sums(found[("drawn", MAIN_DIAL)][0], where, unit)[:, r]
            nulls = {
                kind: np.array([unit_sums(sums, where, unit)[:, r] for sums in found[(kind, MAIN_DIAL)]])
                for kind in kinds
            }
            for k in [never] + [
                rules.index(common.Rule(MAIN_SHAPE, "o", when)) for when in (*two_discs.WHENS, common.SECTION)
            ]:
                gain = drawn[common.ALL, k] - drawn[common.ALL, never]
                line = f"{unit:9} {mode:11} {label(rules[k]):10} {drawn[0, k]:5d} {gain:+5d} {drawn[1, k]:5d} {drawn[2, k]:5d}"
                for kind in kinds:
                    null = nulls[kind]
                    gains = null[:, 0, k] - null[:, 0, never]
                    line += f" | {null[:, 0, k].mean():6.1f} {gains.mean():+5.1f} {common.above(gain, gains):2d} {null[:, 1, k].mean():5.1f} {common.above(drawn[1, k], null[:, 1, k]):2d} {null[:, 2, k].mean():5.1f} {common.above(drawn[2, k], null[:, 2, k]):2d}"
                print(line)


def loaded(path: Path) -> Found:
    store = np.load(path)
    draws = collections.defaultdict(set)
    for key in store.files:
        kind, dial, draw, _ = key.split("/")
        draws[(kind, dial)].add(int(draw))
    return {
        (kind, dial): [common.Sums.loaded(store, f"{kind}/{dial}/{draw}") for draw in sorted(numbers)]
        for (kind, dial), numbers in draws.items()
    }


def unit_sums(sums: common.Sums, where: common.Layout, unit: str) -> np.ndarray:
    """[class][mode][rule] the sum over the stretches of a unit."""
    return sums.words[..., list(where.units[unit])].sum(axis=-1)


def rows_of(shape: str, full: bool) -> list[int]:
    return [
        k
        for k, rule in enumerate(common.rules())
        if rule.shape == shape and (full or (rule.when in SHORT and rule.what in ("", "o")))
    ]


def print_rules(found: Found, where: common.Layout, unit: str, r: int, shape: str, dial: str, full: bool) -> None:
    """Per rule of a shape the sum, its gain over the copy without a step, and the words of the two classes."""
    rules = common.rules()
    rows = rows_of(shape, full)
    never = rules.index(common.Rule(shape))
    drawn = unit_sums(found[("drawn", dial)][0], where, unit)[:, r]
    kinds = [kind for kind in NULLS if (kind, dial) in found]
    nulls = {kind: np.array([unit_sums(sums, where, unit)[:, r] for sums in found[(kind, dial)]]) for kind in kinds}
    sizes = where.class_sizes()[:, list(where.units[unit])].sum(axis=1)

    print(
        f"\n== {unit}, {shape}: {common.SHAPES[shape]}, dial {dial}, mode {list(common.MODES)[r]}: words written of {sizes[0]} (sum over stretches of the best turn) =="
    )
    print(
        f"{'rule':14} {'drawn':>5} {'gain':>5} | " + " | ".join(f"{kind}: sum, gain mean max, above" for kind in kinds)
    )
    for k in rows:
        gain = drawn[common.ALL, k] - drawn[common.ALL, never]
        line = f"{label(rules[k]):14} {drawn[common.ALL, k]:5d} {gain:+5d}"
        for kind in kinds:
            total = nulls[kind][:, common.ALL, k]
            gains = total - nulls[kind][:, common.ALL, never]
            line += f" | {total.mean():7.1f} {gains.mean():+6.1f} {gains.max():+4d} {common.above(gain, gains):2d}/{len(gains)}"
        print(line)

    for c, name in enumerate(common.CLASSES):
        if c == common.ALL or not sizes[c]:
            continue
        print(
            f"\n   words on -{name} among them, of {sizes[c]} ({unit}, {shape}, dial {dial}, mode {list(common.MODES)[r]})"
        )
        print(f"{'rule':14} {'drawn':>5} | " + " | ".join(f"{kind}: mean max above" for kind in kinds))
        for k in rows:
            line = f"{label(rules[k]):14} {drawn[c, k]:5d}"
            for kind in kinds:
                null = nulls[kind][:, c, k]
                line += f" | {null.mean():6.1f} {null.max():4d} {common.above(drawn[c, k], null):2d}/{len(null)}"
            print(line)


def label(rule: common.Rule) -> str:
    return common.NEVER if rule.when == common.NEVER else f"{rule.what} {rule.when}"


def print_freedom(found: Found, where: common.Layout, dials: list[str]) -> None:
    """
    What the freedom costs: every wheel takes its own best rule, shape and dial, with the step and without it.
    """
    rules = common.rules()
    plain = [k for k, rule in enumerate(rules) if rule.when == common.NEVER]
    families = {
        "any step": list(range(len(rules))),
        "o, any when": [k for k, rule in enumerate(rules) if rule.what in ("", "o")],
        "o, by state": [
            k
            for k, rule in enumerate(rules)
            if rule.what in ("", "o") and rule.when in (common.NEVER, *two_discs.STATES)
        ],
        "o, section": [
            k for k, rule in enumerate(rules) if rule.what in ("", "o") and rule.when in (common.NEVER, common.SECTION)
        ],
    }
    dials = [dial for dial in dials if all((kind, dial) in found for kind in common.WHEEL_NULLS)]
    print(f"\n== the cost of the freedom: each wheel its own best rule, shape and dial of {dials} (all words) ==")
    print(
        f"{'unit':9} {'mode':11} {'family':12} {'no step':>7} {'step':>5} {'gain':>5} | "
        + " | ".join(f"{kind}: no step, step, gain mean max, above" for kind in common.WHEEL_NULLS)
    )
    for unit in where.units:
        for r, mode in enumerate(common.MODES):
            for family, among in families.items():
                base = own_best(found, where, dials, "drawn", 0, unit, r, plain)
                step = own_best(found, where, dials, "drawn", 0, unit, r, among)
                line = f"{unit:9} {mode:11} {family:12} {base:7d} {step:5d} {step - base:+5d}"
                for kind in common.WHEEL_NULLS:
                    draws = range(len(found[(kind, dials[0])]))
                    bases = np.array([own_best(found, where, dials, kind, draw, unit, r, plain) for draw in draws])
                    steps = np.array([own_best(found, where, dials, kind, draw, unit, r, among) for draw in draws])
                    line += f" | {bases.mean():7.1f} {steps.mean():7.1f} {(steps - bases).mean():+6.1f} {(steps - bases).max():+4d} {common.above(step - base, steps - bases):2d}/{len(draws)}"
                print(line)


def own_best(
    found: Found, where: common.Layout, dials: list[str], kind: str, draw: int, unit: str, r: int, among: list[int]
) -> int:
    """The largest sum of a wheel over the rules given and over the dials."""
    return max(unit_sums(found[(kind, dial)][draw], where, unit)[common.ALL, r, among].max() for dial in dials)


def print_pairs(found: Found, where: common.Layout) -> None:
    """Neighbouring stretches with one common turn against each with its own (skip_common, Pair)."""
    rules = common.rules()
    print(f"\n== neighbouring stretches at ONE turn, {MAIN_SHAPE}, dial {MAIN_DIAL}: sum over the pairs of a unit ==")
    print("common = most words of the two one turn writes; own = each its best turn; cost = own - common")
    print(
        f"{'unit':9} {'mode':11} {'rule':14} {'own':>5} {'common':>6} {'cost':>5} | "
        + " | ".join(f"{kind}: common, cost mean min, drawn cost below" for kind in NULLS)
    )
    for unit in where.units:
        mine = where.unit_of_pair(unit)
        for r, mode in enumerate(common.MODES):
            for k in rows_of(MAIN_SHAPE, full=False) + [
                rules.index(common.Rule(MAIN_SHAPE, "o", when)) for when in two_discs.STATES
            ]:
                own, shared = own_and_common(found[("drawn", MAIN_DIAL)][0], where, mine, r, k)
                line = f"{unit:9} {mode:11} {label(rules[k]):14} {own:5d} {shared:6d} {own - shared:5d}"
                for kind in NULLS:
                    null = np.array([own_and_common(sums, where, mine, r, k) for sums in found[(kind, MAIN_DIAL)]])
                    costs = null[:, 0] - null[:, 1]
                    line += f" | {null[:, 1].mean():7.1f} {costs.mean():6.1f} {costs.min():4d} {int((own - shared < costs).sum()):2d}/{len(costs)}"
                print(line)


def own_and_common(sums: common.Sums, where: common.Layout, mine: np.ndarray, r: int, k: int) -> tuple[int, int]:
    """Over the pairs chosen: the words of the two stretches at their own best turns, and at one common turn."""
    first, second = where.pairs[:, 0], where.pairs[:, 1]
    own = (sums.words[common.ALL, r, k, first] + sums.words[common.ALL, r, k, second])[mine].sum()
    return int(own), int(sums.pair[r, k][mine].sum())


def print_switches(drawn: np.ndarray, where: common.Layout) -> None:
    """
    The stretches of `-eody` beside their neighbours of `-edy`, the step a setting of the stretch (o section): the
    best turns of each, the best common turn, and whether the two differ in the step at it.
    """
    names = [stretch.name for stretch in where.text.stretches]
    sizes = where.class_sizes()
    discs = two_discs.Discs.drawn()
    shape = common.SHAPES[MAIN_SHAPE]
    for r, mode in enumerate(common.MODES):
        if mode not in FULL_MODES:
            continue
        rule = common.Rule(MAIN_SHAPE, "o", common.SECTION)
        ruled = common.by_rule(drawn)[common.ALL, :, r, common.rules().index(rule), :]
        skips = common.leaves_out(drawn, rule)[:, r, :]
        print(f"\n== the switch -eody / -edy as a step: {rule}, dial {MAIN_DIAL}, mode {mode} ==")
        for pair in SWITCHES:
            a, b = (names.index(name) for name in pair)
            shared = ruled[:, a] + ruled[:, b]
            turns = np.flatnonzero(shared == shared.max())
            print(
                f"{pair[0]} | {pair[1]}: own best {ruled[:, a].max()} + {ruled[:, b].max()}, at one turn {shared.max()} (turns {listed(turns)})"
            )
            for k in (a, b):
                own = np.flatnonzero(ruled[:, k] == ruled[:, k].max())
                turn = int(turns[0])
                skip = two_discs.Skip("o") if skips[turn, k] else None
                vocabulary = discs.standing(turn, MAIN_DIAL, **common.MODES[mode]).table(shape, skip).vocabulary()
                wrote = collections.Counter(
                    token.written
                    for token in where.text.stretches[k].tokens
                    if any(reading in vocabulary for reading in token.readings)
                )
                print(
                    f"    {names[k]:20} -eody {sizes[2, k]:2d} -edy {sizes[1, k]:2d} | own best turns {listed(own)} ({'; '.join(sorted({'leaves out' if skips[t, k] else 'copies' for t in own}))})"
                    f" | at turn {turn}: {'leaves out' if skips[turn, k] else 'copies'}, writes {ruled[turn, k]}: {worded(wrote)}"
                )


def print_stretches(found: Found, drawn: np.ndarray, where: common.Layout, rule: common.Rule) -> None:
    """Per stretch of the tutorial the best turn under a rule, what it writes, and the same sum on the nulls."""
    k = common.rules().index(rule)
    span = list(where.units["tutorial"])
    sizes = where.class_sizes()
    discs = two_discs.Discs.drawn()
    for r, mode in enumerate(common.MODES):
        if mode not in FULL_MODES:
            continue
        ruled = common.by_rule(drawn)[:, :, r, k, :]
        skips = common.leaves_out(drawn, rule)[:, r, :] if rule.when == common.SECTION else None
        nulls = {
            kind: np.array([sums.words[common.ALL, r, k, span] for sums in found[(kind, MAIN_DIAL)]])
            for kind in ("matched", "slip")
        }
        print(f"\n== per stretch: {rule}, dial {MAIN_DIAL}, mode {mode} ==")
        print(
            f"{'stretch':22} {'words':>5} {'-eody':>5} {'-edy':>5} {'best turn(s)':18} {'step':10} {'written':>7} {'-eody':>5} {'-edy':>5} | matched mean max | slip mean max | what the first best turn writes"
        )
        total = np.zeros(3, dtype=int)
        for n, s in enumerate(span):
            column = ruled[common.ALL, :, s]
            turns = np.flatnonzero(column == column.max())
            turn = int(turns[0])
            if skips is None:
                skip, step = two_discs.Skip(rule.what, rule.when), "by rule"
            else:
                skip = two_discs.Skip(rule.what) if skips[turn, s] else None
                step = "leaves out" if skips[turn, s] else "copies"
            vocabulary = (
                discs.standing(turn, MAIN_DIAL, **common.MODES[mode])
                .table(common.SHAPES[rule.shape], skip)
                .vocabulary()
            )
            stretch = where.text.stretches[s]
            wrote = collections.Counter(
                token.written for token in stretch.tokens if any(reading in vocabulary for reading in token.readings)
            )
            total += ruled[:, turn, s]
            null = " | ".join(
                f"{found_null[:, n].mean():5.2f} {found_null[:, n].max():3d}" for found_null in nulls.values()
            )
            print(
                f"{stretch.name:22} {len(stretch.tokens):5d} {sizes[2, s]:5d} {sizes[1, s]:5d} {listed(turns):18} {step:10} {column.max():7d} {ruled[2, turn, s]:5d} {ruled[1, turn, s]:5d} | {null} | {worded(wrote)}"
            )
        null = " | ".join(
            f"{found_null.sum(1).mean():5.1f} {found_null.sum(1).max():3d}" for found_null in nulls.values()
        )
        print(
            f"{'sum':22} {sizes[0, span].sum():5d} {sizes[2, span].sum():5d} {sizes[1, span].sum():5d} {'':18} {'':10} {total[0]:7d} {total[2]:5d} {total[1]:5d} | {null}"
        )


def listed(turns: np.ndarray, most: int = 5) -> str:
    return ",".join(str(int(turn)) for turn in turns[:most]) + ("…" if len(turns) > most else "")


def worded(wrote: collections.Counter) -> str:
    return " ".join(word + (f"×{times}" if times > 1 else "") for word, times in wrote.items())


if __name__ == "__main__":
    main()
