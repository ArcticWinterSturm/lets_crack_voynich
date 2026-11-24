"""
Is the number of e after ch, sh and a bench set by the neighbours of place 16 in the row, as e_placeholder (S8,
branch znak_1124, commit 59749e41) found for the written signs of the row in language A?

Asked by the controller (24 Nov 2026) as part C of the bench brief, from the anomaly of e_placeholder: in B the runs
of e break on ch / sh + e + d (ch_d 1 508 runs of one e against 123 of two). Its subagent's hypothesis: ch writes the
sign of place 16 (c, his reading of 26 Oct: "co jsem normalizoval jako `e`, je znak `c`"), whose right neighbour 172
is never written, so exactly one e may follow ch. Here: (1) does that bound hold after ch, sh and a bench as well as
after the other written signs; what is sh (the plume as 172?); (2) is a bench cXh "c (16) + X" with the run of e
around it bounded by what both allow, and does the bench go with how many unwritten neighbours its gallows has?

Row      o l d r v x k m f/p 169v t s 170 171 y 16 172 (from 1); unwritten v x 169v 170 171 172. Place 16 is a
         written sign, written as ch (16=c: e is not on the row, a run of e is what the measure bounds).
Units    a sign of the row is itself; ch = 16; sh = 16 with its plume: the plume is the first unwritten neighbour of
         16 on the right (172 in the row of f57v), so its right count is one less (0 at least); a bench cXh: axis
         sum (16 and X both written, a bound is the bound of 16 plus the bound of X on that side), X (only X), 16
         (only 16). Everything else (q, the family a, i, n, bare c before a gallows, an unwritten x or v in the
         text) is off the row: a run beside it takes the bound of its other side only, a run with no side on the row
         is not scored.
Measure  e_placeholder's, unchanged: a run of e between L and R may be at most A(L) + B(R) long, A and B the
         unwritten neighbours on the side the orientation names (left: both nL; right: both nR; mirror: after nR,
         before nL; cross: after nL, before nR). V = share of the scored runs (occurrences) longer than the bound;
         per class of the run (after ch, after sh, after a bench, after another sign; the same before) and over all.
Null     e_placeholder's: the 17 labels of the row dealt on the cycle (how many written and unwritten kept), DRAWS
         draws; p = rank of the row of f57v; p corrected = the best of the four orientations against the best of the
         four in every draw.
Control  box.control, e_placeholder's plant: the words of ZL A or B with every run clipped to the bound of a secret
         random row under this mapping (mirror, bench sum); must give p <= 0.01 in 9 of 10; negatives: the base and
         the clipped runs moved to random gaps of their word, p <= 0.01 in at most 1 of 10.
(2)      the share of the gallows that begin a run of e written as a bench (bench_choice G sites), k / t / f-p,
         against nL and nR of the gallows; the Spearman of share and count over the three, ranked among the dealt
         rows.
Copied   neighbours() is e_placeholder.neighbours() (not on main yet), the cycle and the null as there.

Run from data/: OMP_NUM_THREADS=1 PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_lavice/bench_row.py
"""

from __future__ import annotations

import sys
import random
import argparse
import collections
from dataclasses import dataclass

import numpy as np
from box import control
from box import sources

SEED = 24_11_16
DRAWS = 1_000
PLANTS = 10
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "fp", "169v", "t", "s", "170", "171", "y", "16", "172")
WRITTEN = frozenset({"o", "l", "d", "r", "k", "m", "fp", "t", "s", "y", "16"})
LABEL = {label: k for k, label in enumerate(ROW)}
SIZE = len(ROW)
GALLOWS = {"k": "k", "t": "t", "p": "fp", "f": "fp"}
BENCHES = {"ckh": "k", "cth": "t", "cph": "fp", "cfh": "fp"}
KINDS = (*ROW, "ch", "sh", "bench k", "bench t", "bench fp")
KIND = {kind: k for k, kind in enumerate(KINDS)}
OFF = len(KINDS)
ORIENTATIONS = ("left", "right", "mirror", "cross")
BENCH_AXES = ("sum", "X", "16")
CLASSES = ("all", "after ch", "after sh", "after bench", "after sign", "before ch", "before sh", "before bench", "before sign")
TEXT_SETS = ("his pages", "ZL A", "ZL B")
HOLDS = "p corrected <= 0.01"
PREDICTION = """Written before any number of this probe was seen (e_placeholder's numbers were known: A p 0.0016 left sum,
B 0.10; ch_d + e 1 508 runs of one e, 123 of two; sh_d + e 748 against 128).
Plants: p corrected <= 0.01 in >= 9 of 10, base and moved in <= 1 of 10.
(1) after ch: under right and mirror the bound after ch is 1 (172), which the one e of -chedy fits; under left it is
0. The agent expects "after ch" to rank well under right / mirror (p corrected <= 0.01 in B), but those orientations
break the runs after k (kee: nR(k) = 0), so "all" will not improve on e_placeholder's left. sh with the plume as
172: bound 0 after sh under right / mirror, against 748 runs of one e after sh before d: sh as 16 + 172 fails
(V after sh over 0.5). (2) bench sum: bounds are wide (left 0 + 2 for ckh), V after a bench low under every axis
and the dealt rows as low: no rank (p > 0.05). Bench share against unwritten neighbours: k has nL 2, t 1, f-p 0;
shares k 0.15, t 0.26, f-p 0.21: no order with nL; with nR (f-p 1, k 0, t 0) neither; Spearman unranked."""


CHANGES = """A dry run with 200 draws (all bench axes on every class) was seen before this one: plants p corrected 0.005
in 10 of 10, base 0.48 and moved 0.30 in the median; his pages after ch V 0.06 p corrected 0.27; ZL A 0.39, ZL B 0.17.
Changed after it: DRAWS 1 000 (the run had to fit a few minutes on one core; e_placeholder used 5 000), the axes X
and 16 of the bench only on the classes of the bench."""


def main() -> None:
    args = parse_args()
    rule = control.Rule(
        holds=HOLDS,
        checks=(control.Check("plant", "plant", "p corrected <= 0.01", "at least 0.9"), control.Check("base", "base", "p corrected <= 0.01", "at most 0.1"), control.Check("moved", "moved", "p corrected <= 0.01", "at most 0.1")),
        power=None,
        show=("V", "null mean", "z", "p", "p corrected", "runs"),
        prediction=PREDICTION,
        changes=CHANGES,
    )
    run = control.Control("bench_row", rule, measure, SEED, script=__file__, streams="row")
    sets = {name: text_set(name) for name in TEXT_SETS}
    print(run.header(*dict.fromkeys(banner for _, banner in sets.values())))
    print(f"\nnull: {args.draws} dealt rows; plant: {PLANTS} texts, every run clipped to a secret row (mirror, bench sum); verdict rows: class 'after ch'\n")

    for k in range(PLANTS):
        rng = run.stream("plant", k)
        name = ("ZL A", "ZL B")[k % 2]
        base = sets[name][0]
        secret = random_row(rng)
        planted = [clip(units, secret, "mirror", "sum") for units in base]
        moved = [move_runs(units, rng) for units in planted]
        for candidate, words in (("plant", planted), ("base", base), ("moved", moved)):
            run.candidate(candidate, f"plant {k} on {name}", (Runs.of(words), secret, "all", "sum", args.draws))
    for name in TEXT_SETS:
        runs = Runs.of(sets[name][0])
        for axis in BENCH_AXES:
            for cls in CLASSES if axis == "sum" else ("after bench", "before bench"):
                data = (runs, np.arange(SIZE), cls, axis, args.draws)
                if axis == "sum" and cls == "after ch":
                    run.manuscript(name, data)
                else:
                    run.manuscript(f"{name} | bench {axis} | {cls}", data, verdict=False)
        print(f"  measured {name}", file=sys.stderr, flush=True)
    print(run.report())
    print_classes(run)
    print_bounds()
    print_runs(sets)
    print_bench_share(args.draws)


@dataclass
class Runs:
    """Runs of e as (left kind, right kind, length, count); OFF = no kind on the row beside."""

    left: np.ndarray
    right: np.ndarray
    length: np.ndarray
    count: np.ndarray

    @classmethod
    def of(cls, words: list[tuple[str, ...]]) -> Runs:
        table = collections.Counter(run for units in words for run in runs_of(units))
        keys = list(table)
        return cls(np.array([k[0] for k in keys]), np.array([k[1] for k in keys]), np.array([k[2] for k in keys]), np.array([table[k] for k in keys], dtype=float))


def kind_of(unit: str) -> int:
    if unit in GALLOWS:
        return KIND[GALLOWS[unit]]
    if unit in BENCHES:
        return KIND[f"bench {BENCHES[unit]}"]
    if unit in ("ch", "sh"):
        return KIND[unit]
    if unit in LABEL and unit != "16":
        return KIND[unit]
    return OFF


def runs_of(units: tuple[str, ...]):
    k = 0
    while k < len(units):
        if units[k] != "e":
            k += 1
            continue

        start = k
        while k < len(units) and units[k] == "e":
            k += 1
        yield kind_of(units[start - 1]) if start > 0 else OFF, kind_of(units[k]) if k < len(units) else OFF, k - start


def neighbours(label_at: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Unwritten neighbours on the left and right of every label (NaN for an unwritten label); e_placeholder's."""
    unwritten = np.array([label not in WRITTEN for label in ROW])
    at = unwritten[label_at]
    left = np.zeros(label_at.shape)
    right = np.zeros(label_at.shape)
    alive_l = np.ones(label_at.shape, dtype=bool)
    alive_r = np.ones(label_at.shape, dtype=bool)
    for k in range(1, SIZE):
        alive_l &= np.roll(at, k, axis=1)
        alive_r &= np.roll(at, -k, axis=1)
        left += alive_l
        right += alive_r

    nl = np.full((label_at.shape[0], SIZE), np.nan)
    nr = np.full((label_at.shape[0], SIZE), np.nan)
    np.put_along_axis(nl, label_at, left, axis=1)
    np.put_along_axis(nr, label_at, right, axis=1)
    nl[:, unwritten] = np.nan
    nr[:, unwritten] = np.nan
    return nl, nr


def kind_counts(nl: np.ndarray, nr: np.ndarray, axis: str) -> tuple[np.ndarray, np.ndarray]:
    """nL and nR of every kind (draws x KINDS + 1 for OFF, NaN off the row)."""
    draws = nl.shape[0]
    kl = np.full((draws, OFF + 1), np.nan)
    kr = np.full((draws, OFF + 1), np.nan)
    kl[:, :SIZE] = nl
    kr[:, :SIZE] = nr
    s = LABEL["16"]
    kl[:, KIND["ch"]] = nl[:, s]
    kr[:, KIND["ch"]] = nr[:, s]
    kl[:, KIND["sh"]] = nl[:, s]
    kr[:, KIND["sh"]] = np.maximum(nr[:, s] - 1, 0)
    for x in ("k", "t", "fp"):
        g = LABEL[x]
        bench = KIND[f"bench {x}"]
        if axis == "sum":
            kl[:, bench] = nl[:, s] + nl[:, g]
            kr[:, bench] = nr[:, s] + nr[:, g]
        elif axis == "X":
            kl[:, bench] = nl[:, g]
            kr[:, bench] = nr[:, g]
        else:
            kl[:, bench] = nl[:, s]
            kr[:, bench] = nr[:, s]
    return kl, kr


def bounds(label_at: np.ndarray, orientation: str, axis: str) -> tuple[np.ndarray, np.ndarray]:
    kl, kr = kind_counts(*neighbours(label_at), axis)
    after = kl if orientation in ("left", "cross") else kr
    before = kl if orientation in ("left", "mirror") else kr
    return after, before


def in_class(runs: Runs, cls: str) -> np.ndarray:
    benches = np.isin(runs.left, [KIND[f"bench {x}"] for x in ("k", "t", "fp")])
    benches_r = np.isin(runs.right, [KIND[f"bench {x}"] for x in ("k", "t", "fp")])
    signs = np.isin(runs.left, [KIND[x] for x in ROW if x in WRITTEN and x != "16"])
    signs_r = np.isin(runs.right, [KIND[x] for x in ROW if x in WRITTEN and x != "16"])
    return {
        "all": np.ones(len(runs.left), dtype=bool),
        "after ch": runs.left == KIND["ch"],
        "after sh": runs.left == KIND["sh"],
        "after bench": benches,
        "after sign": signs,
        "before ch": runs.right == KIND["ch"],
        "before sh": runs.right == KIND["sh"],
        "before bench": benches_r,
        "before sign": signs_r,
    }[cls]


def violations(runs: Runs, label_at: np.ndarray, orientation: str, axis: str, cls: str) -> np.ndarray:
    after, before = bounds(label_at, orientation, axis)
    a = after[:, runs.left]
    b = before[:, runs.right]
    bound = np.where(np.isnan(a), b, np.where(np.isnan(b), a, a + b))
    scored = ~np.isnan(bound) & in_class(runs, cls)[None, :]
    bad = scored & (runs.length[None, :] > bound)
    return (bad * runs.count).sum(axis=1) / np.maximum((scored * runs.count).sum(axis=1), 1)


def measure(data: tuple[Runs, np.ndarray, str, str, int], rng: random.Random) -> dict:
    runs, row, cls, axis, draws = data
    np_rng = np.random.default_rng(rng.getrandbits(64))
    null = np.array([np_rng.permutation(SIZE) for _ in range(draws)])
    out = {}
    own_z, null_z = [], []
    for orientation in ORIENTATIONS:
        own = violations(runs, row[None, :], orientation, axis, cls)[0]
        nv = violations(runs, null, orientation, axis, cls)
        mean, sd = nv.mean(), nv.std()
        own_z.append((mean - own) / sd if sd else 0.0)
        null_z.append((mean - nv) / sd if sd else np.zeros(draws))
        out[f"V {orientation}"] = own
        out[f"p {orientation}"] = (1 + (nv <= own).sum()) / (draws + 1)
        out[f"null {orientation}"] = mean
    best = int(np.argmax(own_z))
    out["best orientation"] = best
    out["V"] = out[f"V {ORIENTATIONS[best]}"]
    out["null mean"] = out[f"null {ORIENTATIONS[best]}"]
    out["z"] = own_z[best]
    out["p"] = out[f"p {ORIENTATIONS[best]}"]
    out["p corrected"] = (1 + (np.max(np.array(null_z), axis=0) >= max(own_z)).sum()) / (draws + 1)
    out["runs"] = float(runs.count[in_class(runs, cls)].sum())
    return out


def random_row(rng: random.Random) -> np.ndarray:
    order = list(range(SIZE))
    rng.shuffle(order)
    return np.array(order)


def clip(units: tuple[str, ...], row: np.ndarray, orientation: str, axis: str) -> tuple[str, ...]:
    after, before = bounds(row[None, :], orientation, axis)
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
        a = after[0, kind_of(units[start - 1])] if start > 0 else np.nan
        b = before[0, kind_of(units[k])] if k < len(units) else np.nan
        sides = [x for x in (a, b) if not np.isnan(x)]
        length = min(k - start, int(sum(sides))) if sides else k - start
        out += ["e"] * length
    return tuple(out)


def move_runs(units: tuple[str, ...], rng: random.Random) -> tuple[str, ...]:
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


def text_set(name: str) -> tuple[list[tuple[str, ...]], str]:
    if name == "his pages":
        text = sources.pages(only=frozenset(sources.read_pages()))
    else:
        text = sources.pages("zl", language=name.removeprefix("ZL "))
    return [tuple(w.readings()[0]) for w in text.words()], sources.banner(text)


def print_classes(run: control.Control) -> None:
    print("\nCLASSES (row of f57v; V per orientation left / right / mirror / cross, p per orientation, p corrected)")
    for r in run.rows:
        if r.kind not in ("manuscript", "beside"):
            continue
        v = r.values
        label = r.name if "|" in r.name else f"{r.name} | bench sum | after ch"
        vs = " ".join(f"{v[f'V {o}']:.3f}" for o in ORIENTATIONS)
        ps = " ".join(f"{v[f'p {o}']:.4f}" for o in ORIENTATIONS)
        print(f"  {label:42} runs {v['runs']:6.0f}  V {vs}  p {ps}  p corr {v['p corrected']:.4f}")


def print_bounds() -> None:
    print("\nBOUNDS of the row of f57v: nL / nR of every kind (bench sum)")
    kl, kr = kind_counts(*neighbours(np.arange(SIZE)[None, :]), "sum")
    print("  " + "  ".join(f"{kind} {fmt(kl[0, k])}/{fmt(kr[0, k])}" for kind, k in KIND.items() if not np.isnan(kl[0, k])))


def print_runs(sets: dict) -> None:
    print("\nRUNS of e after and before ch, sh and the benches: lengths 1 / 2 / 3 / 4+, by the unit on the other side (most common)")
    for name in TEXT_SETS:
        print(f"  {name}")
        words = sets[name][0]
        for side in ("after", "before"):
            for unit in ("ch", "sh", "ckh", "cth", "cph", "cfh"):
                table: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
                for units in words:
                    k = 0
                    while k < len(units):
                        if units[k] != "e":
                            k += 1
                            continue
                        start = k
                        while k < len(units) and units[k] == "e":
                            k += 1
                        left = units[start - 1] if start > 0 else "^"
                        right = units[k] if k < len(units) else "$"
                        if (side == "after" and left == unit) or (side == "before" and right == unit):
                            table[right if side == "after" else left][min(k - start, 4)] += 1
                total = collections.Counter()
                for c in table.values():
                    total.update(c)
                if not total:
                    continue
                top = sorted(table.items(), key=lambda kv: -sum(kv[1].values()))[:4]
                shown = "  ".join(f"{u}: {'/'.join(str(c[n]) for n in (1, 2, 3, 4))}" for u, c in top)
                print(f"    {side} {unit:4} all {'/'.join(str(total[n]) for n in (1, 2, 3, 4)):16} {shown}")


def print_bench_share(draws: int) -> None:
    """(2): share of the gallows beginning a run of e written as a bench, against nL and nR of the gallows."""
    text = sources.pages()
    counts = {x: [0, 0] for x in ("k", "t", "fp")}
    for w in text.words():
        units = ["".join(u[0]) for u in w.units]
        for i, u in enumerate(units):
            if u in BENCHES:
                counts[BENCHES[u]][0] += 1
            elif u in GALLOWS and i + 1 < len(units) and units[i + 1] in ("e", "ch", "sh"):
                counts[GALLOWS[u]][1] += 1
    share = np.array([counts[x][0] / sum(counts[x]) for x in ("k", "t", "fp")])
    nl, nr = neighbours(np.arange(SIZE)[None, :])
    idx = [LABEL[x] for x in ("k", "t", "fp")]
    print("\n(2) BENCH SHARE against unwritten neighbours of the gallows (bench_choice G sites, box.sources default)")
    for x, s, i in zip(("k", "t", "fp"), share, idx):
        print(f"  {x:3} benches {counts[x][0]:5d} / {sum(counts[x]):5d} = {s:.3f}  nL {fmt(nl[0, i])}  nR {fmt(nr[0, i])}")
    rng = np.random.default_rng(SEED)
    null = np.array([rng.permutation(SIZE) for _ in range(draws)])
    dl, dr = neighbours(null)
    for side, own, dealt in (("nL", nl, dl), ("nR", nr, dr)):
        r_own = spearman(own[0, idx], share)
        r_null = np.array([spearman(dealt[d, idx], share) for d in range(draws)])
        finite = r_null[~np.isnan(r_null)]
        at_least = (1 + (finite >= r_own).sum()) / (len(finite) + 1) if not np.isnan(r_own) else np.nan
        print(f"  Spearman(share, {side}) {r_own:+.2f}; dealt rows with a value {len(finite)} of {draws}, at least as high {at_least:.3f}")


def spearman(x: np.ndarray, y: np.ndarray) -> float:
    rx = np.argsort(np.argsort(x, kind="stable"), kind="stable").astype(float)
    if np.all(x == x[0]):
        return np.nan
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def fmt(x: float) -> str:
    return "-" if np.isnan(x) else f"{x:.0f}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS)
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
