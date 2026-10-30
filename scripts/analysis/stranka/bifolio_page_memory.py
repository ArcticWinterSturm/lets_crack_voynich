"""
I202 by bifolia: is the page's number of e at the gallows (and bare / k-t) set per bifolium, per page, or does it
follow the order of reading? (RemoteFox 26 Oct 2026: the pages were rebound, Layfield & Davis 2026b see the
bifolium as the unit; I202 measured its memory on the neighbouring page in today's foliation.)

Binding  the bifolia of ZL's page variables ($Q quire, $B bifolium in the quire, $F leaf: a-f first half, u-z second
         half), read through pages.voynich_pages (box.sources does not carry them yet); the order of the pages and
         leaves is ZL's (today's foliation). Two leaves of a bifolium are "adjacent" when they follow each other
         in today's order (the centre of a quire, or leaves lost between them: f58/f65, f108/f111). Quire N (f85,
         the rosettes, f86: one foldout, its leaves a, ? and z) is left out; leaves without their partner (f13,
         lost f12) have no bifolium pair.
Pairs    of pages of one hand (pages with >= MIN_PAGE_TOKENS words with a high sign): L the two sides of one leaf;
         Bn the two leaves of one bifolium that are NOT adjacent today (4 pairs a bifolium; split by the face of
         the flat sheet: same face = first recto with second verso, first verso with second recto); Ba the
         adjacent bifolia; F facing pages of different bifolia (the last page of a leaf and the first of the
         next); Q other pairs of one quire; O other pairs of different quires.
Measure  page_turn_jump.page_values (the I202 measure: per page the mean over the words with a high sign, core of
         lamac_ramstav.core_span: e = the number of e in the core capped at 4, bare = the share of cores without
         e, k/t = the share of k among cores with k or t first); D = the squared difference of two pages' means.
         raw z of a category = (null mean - mean D) / null sd (positive: more alike than two random pages).
         matched (the rule's statistic, z Bn): for every pair of the category the mean D of the hand's pairs of
         DIFFERENT bifolia at the same distance in today's order (+-1, +-2 ... up to MAX_WIDEN pages when none),
         minus its own D, averaged: a bifolium alike beyond what the order of reading gives.
Null     the page means permuted among the hand's pages (NULL_DRAWS), the categories fixed.
Control  box.control, plants on the lines and pages of each hand (plant W, Latin of every latin_* text of
         data/period long enough to cover the whole hand, 4 % local errors), in a share SHARE of the words with a high sign the e of the core set
         per bifolium, per page (gallows_e_setting.set_core_e), drifting along the lines in writing order
         (page_turn_jump.drifted), or not at all (base). Checks per hand: the bifolium plant z Bn >= 3 in at least
         0.9 of the texts; page, drift and base in at most 0.1.
Merges   the numbers of e from 4 up (CORE_CAP).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/bifolio_page_memory.py > bifolio_page_memory_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import numpy
import random
import argparse
import statistics
from pages import voynich_pages
from dataclasses import dataclass
from analysis.stranka import page_turn_jump as ptj
from analysis.stranka import gallows_e_setting as ges

from box import control
from box import sources

SEED = 2620
NULL_DRAWS = 500
SHARE = 0.5
MAX_WIDEN = 4
EXCLUDED_QUIRES = ("N",)
VARIABLES = ("e", "bare", "k/t")
HANDS = ("hand 1", "hand 2", "hand 3")
PLANTS = ("bifolium", "page", "drift", "base")
CATEGORIES = ("L", "Bn", "Bn same face", "Bn other face", "Ba", "F", "Q", "O")
MATCHED = ("L", "Bn", "Bn same face", "Bn other face", "Ba")
FIRST_HALF = "abcdef"
SIDE = re.compile(r"f\d+([rv])")
HOLDS = "z Bn >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=tuple(
        control.Check(f"K {plant} [{hand}]", f"{plant} [{hand}]", HOLDS, "at least 0.9" if plant == "bifolium" else "at most 0.1")
        for hand in HANDS
        for plant in PLANTS
    ),
    power=control.Power(effect="Bn excess", sd="Bn null sd", reference="bifolium [hand 1]", share=0.5),
    show=("n Bn", "D L", "D Bn", "D F", "D Q", "D O", "z L", "z Bn raw", "z F", "z Bn", "z Bn same face", "z L matched"),
    prediction=(
        "voynich-24 (before the run): with a setting per bifolium the non-adjacent sides of one bifolium are as alike as\n"
        "neighbouring pages; otherwise the unit is the page or the order of reading.\n"
        "Mine (before any number of this measure; I202 known: two sides of a leaf about random pages for e, z leaf 1.0 to\n"
        "1.4, neighbouring pages alike in the order): no hand reaches z Bn >= 3 (no setting per bifolium); hand 1 F and L\n"
        "raw z > 0 (order of reading), Bn raw z ~0 to 2; hands 2 and 3 weak (few bifolium pairs: the power is printed)."
    ),
    changes=(
        "a full run (rule bcafeaec, the same rule) failed its checks on the plants' cover, not on the manuscript: Latin texts\n"
        "shorter than the hand covered only its first pages (Bn pairs of the plant down to 2 in hand 1 and 0 in hand 3), so\n"
        "the bifolium plant reached z Bn >= 3 in 22 / 22 / 16 of 25 texts and drift in hand 2 in 3 of 25. Plants now only\n"
        "from texts that cover the whole hand (min_words = the hand's tokens: 20 of 25 texts). The manuscript rows are measured\n"
        "first from the same seed, so their numbers are those of that run: hand 1 / 2 / 3 z Bn +0.5 / +1.3 / +0.1."
    ),
)


@dataclass(frozen=True)
class Place:
    index: int
    quire: str
    bifolium: tuple[str, str]
    leaf: tuple[str, str, str]
    leaf_index: int
    side: str
    face: str


@dataclass
class Data:
    text: object
    variable: str
    binding: dict[str, Place]


def main(argv: list[str] | None = None) -> control.Control:
    args = parse_args(argv)
    binding = bind()
    hands = control.hands(size=10**7)
    spec = control.PlantSpec(language="latin", shape="hand 1", stride=args.stride)
    run = control.Control("bifolio_page_memory", RULE, measure, SEED, spec, __file__)
    print(run.header(sources.banner(*hands.values())))
    print("binding (ZL $Q $B $F through pages.voynich_pages; quire N left out):")
    for hand, text in hands.items():
        pairs = categorise([p for p in dict.fromkeys(text.pages) if p in binding], binding)
        print(f"  {hand}: {len(set(text.pages))} pages; candidate pairs before the page filter " + ", ".join(f"{c} {len(v)}" for c, v in pairs.items()))
    bifolia = sorted({p.bifolium for p in binding.values()})
    print(f"  {len(bifolia)} bifolia; adjacent today: " + " ".join(f"{q}{b}" for q, b in bifolia if adjacent(q, b, binding)))

    for hand, text in hands.items():
        for variable in VARIABLES:
            run.manuscript(hand if variable == "e" else f"{hand}, {variable}", Data(text, variable, binding), verdict=variable == "e")

    book = control.Book.of(hands, run.rng)
    numbers = [ges.count_core_e(w) for hand in hands.values() for line in hand.lines for w in line if ges.has_high(w)]
    start = statistics.fmean(numbers)
    for hand in HANDS:
        size = len(hands[hand].tokens())
        shape = control.PlantSpec(language="latin", shape=hand, size=size, min_words=size, stride=args.stride)
        for k, plant in enumerate(control.plants(shape, book, hands, run.rng), 1):
            base = ptj.without_cycle(plant.base)
            texts = {
                "bifolium": per_bifolium(base, binding, numbers, run.rng),
                "page": ges.set_core_e(base, "page", SHARE, numbers, run.rng),
                "drift": ptj.drifted(base, SHARE, start, ptj.DRIFT_STEP, run.rng),
                "base": base,
            }
            for name, written in texts.items():
                run.candidate(f"{name} [{hand}]", plant.name, Data(written, "e", binding))
            print(f"  {hand} {k} {plant.name}", file=sys.stderr, flush=True)

    verdict = run.verdict()
    print(run.report(verdict))
    print(details(run))
    return run


def bind() -> dict[str, Place]:
    """Page -> its place in the binding (ZL order, quire, bifolium, leaf, side, face of the flat sheet)."""
    pages = [p for p in voynich_pages() if p.quire not in EXCLUDED_QUIRES]
    leaves = list(dict.fromkeys((p.quire, p.sheet, p.leaf) for p in pages))
    out = {}
    for index, p in enumerate(pages):
        found = SIDE.match(p.name)
        if not found or p.leaf == "?":
            continue
        side = found.group(1)
        first_half = p.leaf in FIRST_HALF
        face = "outer" if (side == "r") == first_half else "inner"
        leaf = (p.quire, p.sheet, p.leaf)
        out[p.name] = Place(index, p.quire, (p.quire, p.sheet), leaf, leaves.index(leaf), side, face)
    return out


def adjacent(quire: str, sheet: str, binding: dict[str, Place]) -> bool:
    leaves = sorted({p.leaf_index for p in binding.values() if p.bifolium == (quire, sheet)})
    return len(leaves) == 2 and leaves[1] - leaves[0] == 1


def categorise(pages: list[str], binding: dict[str, Place]) -> dict[str, list[tuple[int, int]]]:
    """The pairs (indices into pages) of every category."""
    out: dict[str, list[tuple[int, int]]] = {c: [] for c in CATEGORIES}
    first_of: dict[tuple, str] = {}
    last_of: dict[tuple, str] = {}
    for name, place in sorted(binding.items(), key=lambda item: item[1].index):
        first_of.setdefault(place.leaf, name)
        last_of[place.leaf] = name
    for i, x in enumerate(pages):
        for j in range(i + 1, len(pages)):
            y = pages[j]
            a, b = binding[x], binding[y]
            if a.leaf == b.leaf:
                if a.side != b.side:
                    out["L"].append((i, j))
                continue
            if a.bifolium == b.bifolium:
                if abs(a.leaf_index - b.leaf_index) == 1:
                    out["Ba"].append((i, j))
                    continue
                out["Bn"].append((i, j))
                out["Bn same face" if a.face == b.face else "Bn other face"].append((i, j))
                continue
            low, high = (a, b) if a.index < b.index else (b, a)
            lo_name, hi_name = (x, y) if a.index < b.index else (y, x)
            if high.leaf_index == low.leaf_index + 1 and last_of[low.leaf] == lo_name and first_of[high.leaf] == hi_name:
                out["F"].append((i, j))
            elif a.quire == b.quire:
                out["Q"].append((i, j))
            else:
                out["O"].append((i, j))
    return out


def measure(data: Data, rng: random.Random) -> dict[str, float]:
    """D per category, its raw z against the page means permuted, and the excess over different bifolia at the same distance."""
    means = means_of(ptj.page_values(data.text, data.variable))
    pages = [p for p in dict.fromkeys(strip(p) for p in data.text.pages) if p in data.binding and p in means]
    m = numpy.array([means[p] for p in pages])
    pairs = categorise(pages, data.binding)
    index = numpy.array([data.binding[p].index for p in pages])
    other = pairs["F"] + pairs["Q"] + pairs["O"]
    matches = {c: matched_pools(pairs[c], other, index) for c in MATCHED}
    np_rng = numpy.random.default_rng(rng.randrange(2**63))

    def stats(values: numpy.ndarray) -> dict[str, float]:
        out = {f"D {c}": mean_d(values, pairs[c]) for c in CATEGORIES}
        out.update({f"x {c}": matched_excess(values, pairs[c], matches[c]) for c in MATCHED})
        return out

    observed = stats(m)
    nulls = [stats(np_rng.permutation(m)) for _ in range(NULL_DRAWS)]
    out: dict[str, float] = {"pages": len(pages)}
    out.update({f"n {c}": len(pairs[c]) for c in CATEGORIES})
    out.update({f"D {c}": observed[f"D {c}"] for c in CATEGORIES})
    for c in CATEGORIES:
        out[raw_key(c)] = z_score(observed[f"D {c}"], [n[f"D {c}"] for n in nulls], lower=True)
    for c in MATCHED:
        null = [n[f"x {c}"] for n in nulls]
        out[matched_key(c)] = z_score(observed[f"x {c}"], null)
        if c == "Bn":
            finite = [x for x in null if math.isfinite(x)]
            out["Bn excess"] = observed["x Bn"] - (statistics.fmean(finite) if finite else math.nan)
            out["Bn null sd"] = statistics.stdev(finite) if len(finite) > 1 else math.nan
    return out


def raw_key(category: str) -> str:
    return "z Bn raw" if category == "Bn" else f"z {category} raw" if category.startswith("Bn") else f"z {category}"


def matched_key(category: str) -> str:
    return "z Bn" if category == "Bn" else f"z {category}" if category.startswith("Bn") else f"z {category} matched"


def strip(page: str) -> str:
    """A plant's page without its pass number ("0:f1r" -> "f1r")."""
    return page.split(":", 1)[1] if ":" in page else page


def means_of(means: dict[str, float]) -> dict[str, float]:
    return {strip(p): v for p, v in means.items()}


def matched_pools(pairs: list[tuple[int, int]], other: list[tuple[int, int]], index: numpy.ndarray) -> list[numpy.ndarray]:
    """For every pair the pairs of different bifolia at the same distance in today's order (widened up to MAX_WIDEN)."""
    distance = {}
    for k, (i, j) in enumerate(other):
        distance.setdefault(abs(int(index[i]) - int(index[j])), []).append(k)
    other_arr = numpy.array(other, dtype=numpy.int64).reshape(-1, 2)
    pools = []
    for i, j in pairs:
        d = abs(int(index[i]) - int(index[j]))
        found: list[int] = []
        for widen in range(MAX_WIDEN + 1):
            found = distance.get(d - widen, []) + (distance.get(d + widen, []) if widen else [])
            if found:
                break
        pools.append(other_arr[found] if found else numpy.empty((0, 2), dtype=numpy.int64))
    return pools


def mean_d(values: numpy.ndarray, pairs: list[tuple[int, int]]) -> float:
    if not pairs:
        return math.nan
    p = numpy.array(pairs)
    return float(numpy.mean((values[p[:, 0]] - values[p[:, 1]]) ** 2))


def matched_excess(values: numpy.ndarray, pairs: list[tuple[int, int]], pools: list[numpy.ndarray]) -> float:
    """Mean over the pairs with a pool: mean D of the pool minus the pair's D (positive: the pair more alike than the order gives)."""
    xs = [float(numpy.mean((values[pool[:, 0]] - values[pool[:, 1]]) ** 2)) - (values[i] - values[j]) ** 2 for (i, j), pool in zip(pairs, pools) if len(pool)]
    return statistics.fmean(xs) if xs else math.nan


def z_score(observed: float, nulls: list[float], lower: bool = False) -> float:
    """(observed - null mean) / null sd; lower=True turns it so that positive means smaller than the null (more alike)."""
    finite = [x for x in nulls if math.isfinite(x)]
    if math.isnan(observed) or len(finite) < 2:
        return math.nan
    sd = statistics.stdev(finite)
    z = (observed - statistics.fmean(finite)) / sd if sd else math.nan
    return -z if lower else z


def per_bifolium(base, binding: dict[str, Place], numbers: list[int], rng: random.Random):
    """The e of the core set per bifolium: set_core_e per page over pages relabelled to their bifolium, then the pages back."""
    label = [("".join(binding[strip(p)].bifolium) if strip(p) in binding else p) for p in base.pages]
    relabelled = type(base)(base.name, base.lines, label, base.paragraphs)
    written = ges.set_core_e(relabelled, "page", SHARE, numbers, rng)
    return type(written)("bifolium setting", written.lines, base.pages, base.paragraphs)


def details(run: control.Control) -> str:
    """Every category per row: n pairs, mean D, raw z; matched z beside."""
    out = ["", "CATEGORIES (medians over the texts for the plants): n pairs / mean D / raw z (positive = more alike than random pages)"]
    out.append(f"  {'row':26}" + "".join(f"{c:>22}" for c in CATEGORIES))
    for kind, name in dict.fromkeys((r.kind, r.name) for r in run.rows):
        rows = [r.values for r in run.rows if r.kind == kind and r.name == name]
        cells = []
        for c in CATEGORIES:
            cells.append(f"{median([r[f'n {c}'] for r in rows]):.0f} {median([r[f'D {c}'] for r in rows]):.3f} {median([r[raw_key(c)] for r in rows]):+.1f}")
        out.append(f"  {name:26}" + "".join(f"{c:>22}" for c in cells))
    out += ["", "MATCHED (excess over pairs of different bifolia at the same distance in today's order; z against the page means permuted)"]
    out.append(f"  {'row':26}{'z L matched':>14}{'z Bn':>8}{'z Bn same face':>16}{'z Bn other face':>17}{'z Ba matched':>14}")
    for kind, name in dict.fromkeys((r.kind, r.name) for r in run.rows):
        rows = [r.values for r in run.rows if r.kind == kind and r.name == name]
        keys = ("z L matched", "z Bn", "z Bn same face", "z Bn other face", "z Ba matched")
        widths = (14, 8, 16, 17, 14)
        out.append(f"  {name:26}" + "".join(f"{median([r[k] for r in rows]):>+{w}.1f}" for k, w in zip(keys, widths)))
    return "\n".join(out)


def median(xs: list) -> float:
    finite = [float(x) for x in xs if math.isfinite(float(x))]
    return statistics.median(finite) if finite else math.nan


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test; the numbers then differ)")
    return parser.parse_args(argv)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
