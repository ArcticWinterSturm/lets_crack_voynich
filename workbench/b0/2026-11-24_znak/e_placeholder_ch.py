"""
S8, the hypothesis born of where I380 breaks: `ch` is the written sign of place 16 of the row (`c`, his reading of 26
Oct), so `ch` is a written sign of the row and its unwritten neighbour `172` allows one `e` after it (`ched`).

Units      canon; `ch` (and in one variant `sh`) is the sign of place 16, a written sign; a bare `e` is the run itself,
           not a sign of the row; every other unit as in common.sign_of.
Bounds     as e_placeholder.py, orientation left, sum: a run after X at most nL(X), before Y at most nL(Y); variant
           "after ch right": the bound after place 16 is its right neighbours nR instead (172 in the row of f57v).
Measure    V = share of the scored runs longer than their bound; p = rank of the row of f57v among DRAWS rearranged rows
           (the 17 labels shuffled on the cycle, place 16 moving with its rule).
explore    the variants on the odd pages of language A only (tuning; no rule, no verdict).
judge      the variant chosen on the odd pages, registered before it is run, judged on the even pages of A and on B;
           plant: every run clipped to a secret rearranged row under the same rule; negatives: the base text and the
           runs moved to random gaps of their word.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/e_placeholder_ch.py explore
"""

from __future__ import annotations

import sys
import random
import argparse
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

import common
import e_placeholder as ep
from box import control

SEED = 24_11_16
DRAWS = 2000
PLANTS = 10
TUNE = "ZL A odd pages"
JUDGE = ("ZL A even pages", "ZL B")
BESIDE = ("his pages",)
SIXTEEN = ep.LABEL["16"]


@dataclass(frozen=True)
class Rule:
    name: str
    as_sixteen: frozenset[str]
    after_right: bool


VARIANTS = (
    Rule("I380 (ch off the row, e = place 16)", frozenset(), False),
    Rule("ch = place 16, left", frozenset({"ch"}), False),
    Rule("ch = place 16, after ch right", frozenset({"ch"}), True),
    Rule("ch, sh = place 16, after right", frozenset({"ch", "sh"}), True),
)
CHOSEN = "ch = place 16, after ch right"
HOLDS = "p <= 0.01"
PREDICTION = """Chosen on the odd pages of A before this run (ch_tune_run.txt): 'ch = place 16, after ch right' gave V 0.094, p 0.0025
against I380's 0.110, 0.0020 on the same pages (the null drops with V, the rank does not improve); 'ch, sh' 0.080, 0.0030;
'ch = place 16, left' 0.138, 0.0070. The hypothesis was formed on the breaks of B (ch_d + e 1 508 of 3 523), so B is
not blind to it; the even pages of A are (neither the ch rule nor its tuning saw them).
Prediction: even pages of A p <= 0.01 (as I380 there), V near 0.09. B: the ch_d + e breaks become allowed (bound 0 + 1),
V falls from 0.35 to 0.20 to 0.25 (sh_d + e 748 and t_d + ee 258 stay), and p stays weak (0.02 to 0.10): the rule
mends the commonest break but not the language. The plant stands at p <= 0.01; base and moved do not."""


def main() -> None:
    args = parse_args()
    if args.command == "explore":
        explore(args.draws)
    else:
        judge(args.draws)


def explore(draws: int) -> None:
    text = common.text_set(TUNE, "canon")
    print(text.source)
    print(f"TUNING on {TUNE} only (no rule, no verdict): V of the row of f57v, null mean, p among {draws} rearranged rows")
    rng = np.random.default_rng(SEED)
    for rule in VARIANTS:
        runs = runs_of_words([w.units for w in text.words()], rule)
        out = measure_rule(runs, np.arange(len(common.ROW)), rule, draws, rng)
        print(f"  {rule.name:40} V {out['V']:.3f}  null {out['null mean']:.3f}  p {out['p']:.4f}  runs {out['runs']:.0f}")
    for rule in VARIANTS[1:3]:
        print(f"\n  breaks under '{rule.name}' (unit before _ unit after, run, bound): " + ", ".join(f"{a}_{b} {'e' * n} ({m}) {c}" for (a, b, n, m), c in breaks(text, rule).most_common(10)))


def judge(draws: int) -> None:
    if CHOSEN is None or PREDICTION is None:
        raise ValueError("choose the variant on the odd pages and write the prediction before judging")

    rule = next(r for r in VARIANTS if r.name == CHOSEN)
    registered = control.Rule(
        holds=HOLDS,
        checks=(control.Check("plant", "plant", HOLDS, "at least 0.9"), control.Check("base", "base", HOLDS, "at most 0.1"), control.Check("moved", "moved", HOLDS, "at most 0.1")),
        power=None,
        show=("V", "null mean", "p", "runs"),
        prediction=PREDICTION,
    )
    run = control.Control("e_placeholder_ch", registered, measure, SEED, script=__file__, streams="row")
    sets = {name: common.text_set(name, "canon") for name in (*JUDGE, *BESIDE)}
    print(run.header(*dict.fromkeys(s.source for s in sets.values())))
    print(f"\nvariant: {rule.name}; tuned on {TUNE}; null {draws} rearranged rows; plant {PLANTS} texts\n")

    for k in range(PLANTS):
        rng = run.stream("plant", k)
        source = JUDGE[k % 2]
        base = [w.units for w in sets[source].words()]
        secret = ep.random_arrangement(rng)
        planted = [clip(units, secret, rule) for units in base]
        moved = [ep.move_runs(units, rng) for units in planted]
        name = f"plant {k} on {source}"
        for candidate, words in (("plant", planted), ("base", base), ("moved", moved)):
            run.candidate(candidate, name, (runs_of_words(words, rule), secret, rule, draws))
        print(f"  {name}", file=sys.stderr, flush=True)
    for name in JUDGE:
        run.manuscript(name, (runs_of_words([w.units for w in sets[name].words()], rule), np.arange(len(common.ROW)), rule, draws))
    for name in BESIDE:
        run.manuscript(name, (runs_of_words([w.units for w in sets[name].words()], rule), np.arange(len(common.ROW)), rule, draws), verdict=False)
    print(run.report())


def measure(data: tuple[ep.Runs, np.ndarray, Rule, int], rng: random.Random) -> dict:
    runs, arrangement, rule, draws = data
    return measure_rule(runs, arrangement, rule, draws, np.random.default_rng(rng.getrandbits(64)))


def measure_rule(runs: ep.Runs, arrangement: np.ndarray, rule: Rule, draws: int, rng: np.random.Generator) -> dict:
    null = np.array([rng.permutation(len(common.ROW)) for _ in range(draws)])
    own = violations(runs, arrangement[None, :], rule)[0]
    nv = violations(runs, null, rule)
    return {"V": own, "null mean": nv.mean(), "null sd": nv.std(), "p": (1 + (nv <= own).sum()) / (draws + 1), "runs": float(runs.count.sum())}


def violations(runs: ep.Runs, label_at: np.ndarray, rule: Rule) -> np.ndarray:
    nl, nr = ep.neighbours(label_at, common.written("e"))
    after = nl.copy()
    if rule.after_right:
        after[:, SIXTEEN] = nr[:, SIXTEEN]
    a = after[:, runs.left]
    b = nl[:, runs.right]
    bound = np.where(np.isnan(a), b, np.where(np.isnan(b), a, a + b))
    scored = ~np.isnan(bound)
    bad = scored & (runs.length[None, :] > bound)
    return (bad * runs.count).sum(axis=1) / (scored * runs.count).sum(axis=1)


def sign_of(unit: str, rule: Rule) -> str | None:
    if unit in rule.as_sixteen:
        return "16"
    if unit == "e" and rule.as_sixteen:
        return None
    return common.sign_of(unit)


def runs_in(units: tuple[str, ...]):
    """(index before the run or -1, index after the run or len, length) of every maximal run of e."""
    k = 0
    while k < len(units):
        if units[k] != "e":
            k += 1
            continue

        start = k
        while k < len(units) and units[k] == "e":
            k += 1
        yield start - 1, k, k - start


def runs_of_words(words: list[tuple[str, ...]], rule: Rule) -> ep.Runs:
    table: collections.Counter = collections.Counter()
    for units in words:
        for before, after, length in runs_in(units):
            left = sign_of(units[before], rule) if before >= 0 else None
            right = sign_of(units[after], rule) if after < len(units) else None
            table[(ep.LABEL[left] if left else ep.NONE, ep.LABEL[right] if right else ep.NONE, length)] += 1
    keys = list(table)
    return ep.Runs(np.array([k[0] for k in keys]), np.array([k[1] for k in keys]), np.array([k[2] for k in keys]), np.array([table[k] for k in keys], dtype=float))


def bounds_by_label(arrangement: np.ndarray, rule: Rule) -> tuple[np.ndarray, np.ndarray]:
    nl, nr = ep.neighbours(arrangement[None, :], common.written("e"))
    after = nl[0].copy()
    if rule.after_right:
        after[SIXTEEN] = nr[0, SIXTEEN]
    return after, nl[0]


def bound_of(units: tuple[str, ...], before: int, after: int, bounds: tuple[np.ndarray, np.ndarray], rule: Rule) -> float:
    left = sign_of(units[before], rule) if before >= 0 else None
    right = sign_of(units[after], rule) if after < len(units) else None
    sides = [x for x in (bounds[0][ep.LABEL[left]] if left else np.nan, bounds[1][ep.LABEL[right]] if right else np.nan) if not np.isnan(x)]
    return sum(sides) if sides else np.nan


def clip(units: tuple[str, ...], secret: np.ndarray, rule: Rule) -> tuple[str, ...]:
    """Every scored run cut to the bound of the secret arrangement (a bound of 0 deletes the run)."""
    bounds = bounds_by_label(secret, rule)
    out: list[str] = []
    last = 0
    for before, after, length in runs_in(units):
        out += units[last : before + 1]
        bound = bound_of(units, before, after, bounds, rule)
        out += ["e"] * (length if np.isnan(bound) else min(length, int(bound)))
        last = after
    out += units[last:]
    return tuple(out)


def breaks(text: common.TextSet, rule: Rule) -> collections.Counter:
    bounds = bounds_by_label(np.arange(len(common.ROW)), rule)
    out: collections.Counter = collections.Counter()
    for w in text.words():
        for before, after, length in runs_in(w.units):
            bound = bound_of(w.units, before, after, bounds, rule)
            if not np.isnan(bound) and length > bound:
                out[(w.units[before] if before >= 0 else "^", w.units[after] if after < len(w.units) else "$", length, int(bound))] += 1
    return out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("explore", "judge"))
    parser.add_argument("--draws", type=int, default=DRAWS)
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
