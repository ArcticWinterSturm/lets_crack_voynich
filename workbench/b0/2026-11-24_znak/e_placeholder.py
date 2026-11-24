"""
S8 (the heretic's K3): is a run of `e` a stand-in for the signs of the row the text never writes, the neighbours in
the row of the sign written beside the run? `k` (place 7) has `x` and `v` on its left: `kee` = "k, x, v".

Prediction   for every written sign X of the row its unwritten neighbours on the left (nL) and on the right (nR),
             counted along the row (cyclic) up to the next written sign; a run of `e` after X or before Y may be
             at most as long as the neighbours on the side the orientation names. Run between X and Y: the bounds of
             both sides summed ("sum") or the larger ("max"); a run with no written row sign beside it is not scored.
Orientation  (axis) left: both sides take nL (the heretic's reading); right: both nR; mirror: after X nR, before Y
             nL (the row read in the direction of writing); cross: after X nL, before Y nR.
Place 16     (axis) e: `e` is written, place 16 is a written sign; c: place 16 is an unwritten sign; e+self: as e,
             and one `e` of every run is the sign of place 16 itself (every bound + 1).
Measure      V = share of the scored runs (occurrences) longer than their bound. z = (null mean - V) / null sd.
Null         every arrangement of the row that keeps how many places are written and unwritten (the 17 labels
             shuffled on the cycle), DRAWS draws; p = rank of the row of f57v among them; p corrected = the same for
             the best of the four orientations (max z) against the best of the four in every draw.
Control      planted text: the words of ZL A or B with every run clipped to the bound of a secret random arrangement
             (left, sum) in every run (the hypothesis has no filler and no scribe's errors, 13 Nov); must give the
             secret arrangement p <= 0.01. Negatives: the base (unplanted text, the secret arrangement) and the plant
             with its runs moved to random gaps of the same word (lengths kept). Post hoc: half the runs clipped
             (the power at half); the plant with its lengths dealt among its runs (keeps where runs stand).
Merges       `f` and `p` one place; readings canon and ee (common.py).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/e_placeholder.py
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
from box import control

SEED = 24_11_08
DRAWS = 20_000
ORIENTATIONS = ("left", "right", "mirror", "cross")
COMBINES = ("sum", "max")
PLACE16 = ("e", "c", "e+self")
NONE = len(common.ROW)
LABEL = {label: k for k, label in enumerate(common.ROW)}
PLANT_SHARE = 1.0
HALF_SHARE = 0.5
PLANTS = 10
HOLDS = "p <= 0.01"
PREDICTION = """The heretic (24 Nov, after looking, her tokenizer, no null): after p/f no run of e (0 of 406), after k 375 / 280 / 31
runs of one / two / three e, before y 584 / 370 / 39, before o 1 026 / 195 / 12 (language A); tee does not fit, B has e
before d 4 797 times. If e stands in for the unwritten neighbours, the row of f57v under her reading (place 16 = e,
orientation left, sum) has V near 0 and far under the null of rearranged rows: p <= 0.01 on his pages, ZL A and ZL B.
My expectation, written before: it will NOT hold in B (e before d, whose neighbours are both written) and the tee
breach holds in A; the corrected p will be weak at best. The plant (every run clipped to a secret row) stands at p <= 0.01."""
CHANGES = """A probe of power on his pages (2 000 draws) before this run: the plant with half the runs clipped gave z 0.9
(median of 10), under the bar; the plant is now every run clipped (the hypothesis has no filler, no scribe's errors),
half the runs is a post hoc row. The probe showed the row of f57v on his pages: V 0.29, z +1.7, p 0.04, corrected 0.10.
Second probe: the full plant has V 0 and stands first of 2 000 (p 0.0005) but at z 2.0 only: V cannot go under 0 and
the null is skewed, so the rule is on the rank (p <= 0.01), not on z, and no power is declared (no 'no' from the box).
A 'no' comes from the hypothesis itself: with no filler and no scribe's errors it predicts V = 0 for the true row.
Third run (registered 04:28:55Z, rule sha 377178ba): the negative 'garbled' stood at p <= 0.01 in 2 of 10 plants and
failed the control. The plant clips a run to a bound of 0, that is it deletes it, so WHERE the runs stand is planted;
'garbled' dealt only the lengths and kept that. The negative is now 'moved' (the runs to random gaps of their word);
'garbled' is post hoc. The manuscript rows of that run were seen (ZL A p 0.0016, ZL B 0.10, his pages 0.04)."""


@dataclass(frozen=True)
class Variant:
    place16: str
    orientation: str
    combine: str

    def __str__(self) -> str:
        return f"16={self.place16} {self.orientation} {self.combine}"


PRIMARY = Variant("e", "left", "sum")


@dataclass
class Runs:
    """Runs of `e` as (left sign index, right sign index, length, count); NONE = no written row sign beside."""

    left: np.ndarray
    right: np.ndarray
    length: np.ndarray
    count: np.ndarray

    @classmethod
    def of(cls, words: list[tuple[str, ...]]) -> Runs:
        table = collections.Counter(run for units in words for run in runs_of(units))
        keys = list(table)
        return cls(np.array([LABEL.get(k[0], NONE) if k[0] else NONE for k in keys]), np.array([LABEL.get(k[1], NONE) if k[1] else NONE for k in keys]), np.array([k[2] for k in keys]), np.array([table[k] for k in keys], dtype=float))


def main() -> None:
    args = parse_args()
    rule = control.Rule(
        holds=HOLDS,
        checks=(control.Check("plant", "plant", HOLDS, "at least 0.9"), control.Check("base", "base", HOLDS, "at most 0.1"), control.Check("moved", "moved", HOLDS, "at most 0.1")),
        power=None,
        show=("V", "null mean", "z", "p", "p corrected", "runs"),
        prediction=PREDICTION,
        changes=CHANGES,
    )
    run = control.Control("e_placeholder", rule, measure, SEED, script=__file__, streams="row")
    sets = {(name, reading): common.text_set(name, reading) for reading in common.READINGS for name in args.sets}
    print(run.header(*dict.fromkeys(s.source for s in sets.values())))
    print(f"\nnull: {args.draws} rearranged rows per row; plant: {PLANTS} texts, share {PLANT_SHARE} of the runs clipped to a secret row (16=e left sum)\n")

    planted_controls(run, args)
    for reading in common.READINGS:
        for name in args.sets:
            runs = Runs.of([w.units for w in sets[(name, reading)].words()])
            for place16 in PLACE16:
                for orientation in ORIENTATIONS:
                    for combine in COMBINES:
                        variant = Variant(place16, orientation, combine)
                        data = (runs, row_arrangement(), variant, args.draws)
                        if reading == "canon" and variant == PRIMARY:
                            run.manuscript(name, data)
                        else:
                            run.manuscript(f"{name} | {reading} | {variant}", data, verdict=False)
            print(f"  measured {name} ({reading})", file=sys.stderr, flush=True)

    print(run.report())
    print_variants(run)
    for reading in common.READINGS:
        print_neighbours(reading)
        print_example(reading)


def planted_controls(run: control.Control, args: argparse.Namespace) -> None:
    for k in range(PLANTS):
        rng = run.stream("plant", k)
        base = [w.units for w in common.text_set(("ZL A", "ZL B")[k % 2], "canon").words()]
        secret = random_arrangement(rng)
        planted = [clip(units, secret, rng, PLANT_SHARE) for units in base]
        moved = [move_runs(units, rng) for units in planted]
        garbled = deal_lengths(planted, rng)
        half = [clip(units, secret, rng, HALF_SHARE) for units in base]
        name = f"plant {k} on {('ZL A', 'ZL B')[k % 2]}"
        for candidate, words in (("plant", planted), ("base", base), ("moved", moved)):
            run.candidate(candidate, name, (Runs.of(words), secret, PRIMARY, args.draws))
        run.post_hoc("plant, half the runs", name, (Runs.of(half), secret, PRIMARY, args.draws))
        run.post_hoc("garbled (lengths dealt)", name, (Runs.of(garbled), secret, PRIMARY, args.draws))
        print(f"  {name}", file=sys.stderr, flush=True)


def measure(data: tuple[Runs, np.ndarray, Variant, int], rng: random.Random) -> dict:
    runs, arrangement, variant, draws = data
    written = common.written("e" if variant.place16 == "e+self" else variant.place16)
    np_rng = np.random.default_rng(rng.getrandbits(64))
    null = np.array([np_rng.permutation(len(common.ROW)) for _ in range(draws)])
    own_z, null_z = [], []
    for orientation in ORIENTATIONS:
        v = Variant(variant.place16, orientation, variant.combine)
        own = violations(runs, arrangement[None, :], written, v)[0]
        nv = violations(runs, null, written, v)
        mean, sd = nv.mean(), nv.std()
        own_z.append((mean - own) / sd)
        null_z.append((mean - nv) / sd)
        if orientation == variant.orientation:
            out = {"V": own, "null mean": mean, "null sd": sd, "excess": mean - own, "z": (mean - own) / sd, "p": (1 + (nv <= own).sum()) / (draws + 1)}
    best = np.max(np.array(null_z), axis=0)
    out["p corrected"] = (1 + (best >= max(own_z)).sum()) / (draws + 1)
    out["runs"] = float(scored_runs(runs, written, variant))
    return out


def violations(runs: Runs, label_at: np.ndarray, written: frozenset[str], variant: Variant) -> np.ndarray:
    """V for every arrangement (rows of label_at: the label index at each place of the cycle)."""
    nl, nr = neighbours(label_at, written)
    after = nl if variant.orientation in ("left", "cross") else nr
    before = nl if variant.orientation in ("left", "mirror") else nr
    a = after[:, runs.left]
    b = before[:, runs.right]
    if variant.combine == "sum":
        bound = np.where(np.isnan(a), b, np.where(np.isnan(b), a, a + b))
    else:
        bound = np.fmax(a, b)
    if variant.place16 == "e+self":
        bound = bound + 1
    scored = ~np.isnan(bound)
    bad = scored & (runs.length[None, :] > bound)
    return (bad * runs.count).sum(axis=1) / (scored * runs.count).sum(axis=1)


def neighbours(label_at: np.ndarray, written: frozenset[str]) -> tuple[np.ndarray, np.ndarray]:
    """Unwritten neighbours on the left and right of every label (NaN for an unwritten label and for NONE)."""
    unwritten = np.array([label not in written for label in common.ROW])
    at = unwritten[label_at]
    size = len(common.ROW)
    left = np.zeros(label_at.shape)
    right = np.zeros(label_at.shape)
    alive_l = np.ones(label_at.shape, dtype=bool)
    alive_r = np.ones(label_at.shape, dtype=bool)
    for k in range(1, size):
        alive_l &= np.roll(at, k, axis=1)
        alive_r &= np.roll(at, -k, axis=1)
        left += alive_l
        right += alive_r

    nl = np.full((label_at.shape[0], size + 1), np.nan)
    nr = np.full((label_at.shape[0], size + 1), np.nan)
    np.put_along_axis(nl, label_at, left, axis=1)
    np.put_along_axis(nr, label_at, right, axis=1)
    nl[:, :size][:, unwritten] = np.nan
    nr[:, :size][:, unwritten] = np.nan
    return nl, nr


def scored_runs(runs: Runs, written: frozenset[str], variant: Variant) -> float:
    ok = np.array([label in written for label in common.ROW] + [False])
    return float(runs.count[ok[runs.left] | ok[runs.right]].sum())


def runs_of(units: tuple[str, ...]):
    """(left sign, right sign, length) of every maximal run of `e` in a word; a sign off the row is None."""
    k = 0
    while k < len(units):
        if units[k] != "e":
            k += 1
            continue

        start = k
        while k < len(units) and units[k] == "e":
            k += 1
        left = common.sign_of(units[start - 1]) if start > 0 else None
        right = common.sign_of(units[k]) if k < len(units) else None
        yield left, right, k - start


def row_arrangement() -> np.ndarray:
    return np.arange(len(common.ROW))


def random_arrangement(rng: random.Random) -> np.ndarray:
    order = list(range(len(common.ROW)))
    rng.shuffle(order)
    return np.array(order)


def bounds_of(arrangement: np.ndarray, written: frozenset[str], variant: Variant) -> tuple[dict[str, float], dict[str, float]]:
    """Bound of a run after X and before Y, by sign label."""
    nl, nr = neighbours(arrangement[None, :], written)
    after = nl if variant.orientation in ("left", "cross") else nr
    before = nl if variant.orientation in ("left", "mirror") else nr
    return {label: after[0, k] for k, label in enumerate(common.ROW)}, {label: before[0, k] for k, label in enumerate(common.ROW)}


def clip(units: tuple[str, ...], secret: np.ndarray, rng: random.Random, share: float) -> tuple[str, ...]:
    """In a share of the runs, cut the run to the bound of the secret arrangement (16=e left sum)."""
    after, before = bounds_of(secret, common.written("e"), PRIMARY)
    out: list[str] = []
    k = 0
    while k < len(units):
        if units[k] != "e":
            out.append(units[k])
            k += 1
            continue

        start = k
        while k < len(units) and units[k] == "e":
            k += 1
        length = k - start
        left = common.sign_of(units[start - 1]) if start > 0 else None
        right = common.sign_of(units[k]) if k < len(units) else None
        sides = [x for x in (after.get(left, np.nan) if left else np.nan, before.get(right, np.nan) if right else np.nan) if not np.isnan(x)]
        if sides and rng.random() < share:
            length = min(length, int(sum(sides)))
        out += ["e"] * length
    return tuple(out)


def move_runs(units: tuple[str, ...], rng: random.Random) -> tuple[str, ...]:
    """The runs of e of a word put back, lengths kept, into random gaps between the other units of the word."""
    lengths = [r[2] for r in runs_of(units)]
    rest = [u for u in units if u != "e"]
    gaps: dict[int, int] = collections.Counter()
    for length in lengths:
        gaps[rng.randrange(len(rest) + 1)] += length
    out: list[str] = []
    for k in range(len(rest) + 1):
        out += ["e"] * gaps.get(k, 0)
        if k < len(rest):
            out.append(rest[k])
    return tuple(out)


def deal_lengths(words: list[tuple[str, ...]], rng: random.Random) -> list[tuple[str, ...]]:
    """The run lengths of the text dealt again among its runs (their places kept)."""
    lengths = [r[2] for units in words for r in runs_of(units)]
    rng.shuffle(lengths)
    it = iter(lengths)
    out = []
    for units in words:
        new: list[str] = []
        k = 0
        while k < len(units):
            if units[k] != "e":
                new.append(units[k])
                k += 1
                continue

            while k < len(units) and units[k] == "e":
                k += 1
            new += ["e"] * next(it)
        out.append(tuple(new))
    return out


def print_variants(run: control.Control) -> None:
    """Every variant of the row of f57v, one line per text set and reading: z and p, p corrected for the orientation."""
    print("\nVARIANTS (row of f57v; z / p; p corrected = best of four orientations against the best of four in every draw)")
    rows = {r.name: r.values for r in run.rows if r.kind in ("manuscript", "beside")}
    for name, values in rows.items():
        label = name if "|" in name else f"{name} | canon | {PRIMARY}"
        print(f"  {label:55} V {values['V']:.3f}  null {values['null mean']:.3f}  z {values['z']:+6.2f}  p {values['p']:.4f}  p corr {values['p corrected']:.4f}  runs {values['runs']:.0f}")


def print_neighbours(reading: str) -> None:
    """Runs of e after and before every sign of the row: 1 / 2 / 3 / 4+ e, against the bound of the heretic's reading."""
    print(f"\nNEIGHBOURS ({reading}): runs of e right after X and right before X, lengths 1 / 2 / 3 / 4+; bound nL / nR of the row (16=e | 16=c)")
    be, _ = bounds_of(row_arrangement(), common.written("e"), Variant("e", "left", "sum"))
    re_, _ = bounds_of(row_arrangement(), common.written("e"), Variant("e", "right", "sum"))
    bc, _ = bounds_of(row_arrangement(), common.written("c"), Variant("c", "left", "sum"))
    rc, _ = bounds_of(row_arrangement(), common.written("c"), Variant("c", "right", "sum"))
    for name in ("his pages", "ZL A", "ZL B"):
        after: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        before: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for w in common.text_set(name, reading).words():
            for left, right, length in runs_of(w.units):
                after[left or "-"][min(length, 4)] += 1
                before[right or "-"][min(length, 4)] += 1
        print(f"  {name}")
        for label in [*common.ROW, "-"]:
            if label == "16" or (not after[label] and not before[label]):
                continue
            bound = f"{fmt(be.get(label))}/{fmt(re_.get(label))} | {fmt(bc.get(label))}/{fmt(rc.get(label))}" if label != "-" else "off the row or word edge"
            print(f"    {label:5} after {'/'.join(str(after[label][n]) for n in (1, 2, 3, 4)):18} before {'/'.join(str(before[label][n]) for n in (1, 2, 3, 4)):18} bound {bound}")


def print_example(reading: str) -> None:
    """f66r lines 5 to 7 (loci 54 to 56): every run with its neighbours and the bound of the heretic's reading."""
    print(f"\nf66r lines 5 to 7 ({reading}; bound under 16=e left sum | 16=c left sum)")
    after_e, before_e = bounds_of(row_arrangement(), common.written("e"), Variant("e", "left", "sum"))
    after_c, before_c = bounds_of(row_arrangement(), common.written("c"), Variant("c", "left", "sum"))
    for line in common.text_set("his pages", reading).lines:
        if not line or line[0].page != "f66r" or line[0].locus not in ("f66r.54", "f66r.55", "f66r.56"):
            continue

        parts = []
        for w in line:
            notes = []
            for left, right, length in runs_of(w.units):
                be = sum(x for x in (after_e.get(left, np.nan) if left else np.nan, before_e.get(right, np.nan) if right else np.nan) if not np.isnan(x))
                bc = sum(x for x in (after_c.get(left, np.nan) if left else np.nan, before_c.get(right, np.nan) if right else np.nan) if not np.isnan(x))
                notes.append(f"{left or '·'}[{'e' * length}]{right or '·'} {be:.0f}|{bc:.0f}{'' if length <= be else ' !e'}{'' if length <= bc else ' !c'}")
            parts.append(f"{w.written} ({'; '.join(notes) or 'no e'})")
        print(f"  {line[0].locus}: " + "  ".join(parts))


def fmt(x: float | None) -> str:
    return "-" if x is None or np.isnan(x) else f"{x:.0f}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--sets", nargs="+", default=list(common.TEXT_SETS))
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
