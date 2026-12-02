"""
Is the link of i_mean and ch_share over the pages of quires M and T a setting of the page, or the arc of the quire twice?

Question  bifolio_mirror found both quantities low on the outermost and the innermost bifolium of quires M (13) and T
          (20) and a correlation of the two over pages inside the quire (+0.633). If both simply follow the same arc
          over the quire, that correlation is the mirror once more. Does the link stay when the position is taken off?
Measure   i_mean and ch_share of a page as in bifolio_common (first lines of paragraphs left out; all lines beside):
          (1) residuals after the mean of the bifolium (all its pages), their correlation; null: one quantity dealt
              anew among the pages of its bifolium;
          (2) MAIN: per leaf the difference recto - verso of both, the correlation of the differences through the
              origin over the leaves with both sides (21); null: the signs of one quantity's differences flipped;
              beside it Pearson of the differences against the leaves dealt anew inside the quire;
          (3) the correlation over pages inside the quire against one quantity shifted in a circle along the quire's
              pages, every combination of shifts (neighbouring pages stay neighbours, I202);
          (0) the same correlation against the pages dealt anew inside the quire (the number of the first run).
          Every p is one sided (a positive link).
Verdict   written before: "setting of the page" when (2) gives p < 0.01, or (2) p < 0.05 and (1) p < 0.01; "arc of the
          quire" when (1) and (2) both give p > 0.1; otherwise "undecided". When the planted setting is not seen by
          (2), the verdict is "undecided, the test has no power".
Control   on the words of M and T dealt among the pages of their quire, CONTROL_DRAWS draws: (i) an arc planted on
          both quantities by the position in the quire (the outermost and the innermost bifolium down, the others up)
          with a setting of each page of its own for each quantity, no shared one: (0) must report, the verdict must
          not say "setting"; (ii) one hidden value a page moving both quantities, of the strength that gives a
          correlation over pages of about 0.6, alone and on top of the arc: the verdict must say "setting".
Merges    nothing.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-12-02_dvojlist ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-02_dvojlist/bifolio_page_link.py > results/2026-12-02_bifolio_i_bench/bifolio_page_link_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
from dataclasses import dataclass

import numpy as np

from box import control
from box import sources
from analysis.stranka import bifolio_page_memory as binding_of_i209

import bifolio_common as common
import bifolio_mirror as probe
import bifolio_position as position

SEED = 2026120202
CONTROL_DRAWS = 20
ARC = {"ch": 0.08, "i": 0.20}
OWN = {"ch": 0.04, "i": 0.08}
JOINT = {"ch": 0.045, "i": 0.11}
HOLDS = "setting > 0.5"
PREDICTION = """\
Written before any number of these measures on the manuscript (known from the first run: the mirror, the leaf table
and the page correlation +0.633, +0.681 in M and +0.648 in T, T without its four long pages +0.518):
I expect the link to stay in part: (1) r about +0.3 to +0.5 with p < 0.05, (2) r about +0.3 to +0.4 with p between
0.01 and 0.1, (3) p under 0.05. The arc explains a part of +0.633, not all of it; by the rule that is most likely
"undecided", "setting" if (1) comes under 0.01. f108 (recto ch 0.882, verso 0.655) should be among the leaves that
carry (2) if its i goes the same way (1.633 against 1.519: it does)."""
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("no link", "words dealt", HOLDS, "at most 0.1"),
        control.Check("arc, not setting", "arc", HOLDS, "at most 0.1"),
        control.Check("arc, original", "arc", "p0 < 0.01", "at least 0.9"),
        control.Check("joint", "joint", HOLDS, "at least 0.8"),
        control.Check("arc + joint", "arc + joint", HOLDS, "at least 0.8"),
    ),
    power=None,
    show=("r0", "p0", "r1", "p1", "r2", "p2", "p3", "setting", "arc"),
    prediction=PREDICTION,
    changes=(
        "a run of the controls alone came before this registration (the strengths as they stand, chosen once: the\n"
        "joint plant gives a median correlation over pages of +0.645); no manuscript number of these measures was seen."
    ),
)


@dataclass
class Case:
    pages: list[common.PageText]
    bifolia: dict
    order: dict[str, int]
    drop_first: bool = True


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    binding = binding_of_i209.bind()
    pages, text = common.load_pages()
    run = control.Control("bifolio_page_link", RULE, measure, SEED, None, __file__, streams="row")
    print(run.header(sources.banner(text)), flush=True)
    order = {name: place.index for name, place in binding.items()}
    quire_of = {name: place.quire for name, place in binding.items()}
    groups = probe.groups_of(pages, binding)
    both = Case(groups["M"].pages + groups["T"].pages, {q: groups[q].bifolia[q] for q in probe.MAIN_QUIRES}, order)

    print("\nCONTROL on the words of M and T dealt among the pages of their quire", flush=True)
    controls(run, both, quire_of)
    if args.control_only:
        print(run.report())
        return

    print("\nMANUSCRIPT", flush=True)
    run.manuscript("M + T | no first line", both)
    for name, case in cases(groups, order).items():
        run.manuscript(name, case, verdict=False)
    print(run.report(), flush=True)
    print(describe_rows(run))
    print(describe_leaves(both))


def cases(groups: dict, order: dict[str, int]) -> dict[str, Case]:
    out = {}
    for quire in probe.MAIN_QUIRES:
        out[f"{quire} | no first line"] = Case(groups[quire].pages, {quire: groups[quire].bifolia[quire]}, order)
    out["T without its 4 long pages | no first line"] = Case(
        groups["T cut"].pages, {"T": groups["T cut"].bifolia["T"]}, order
    )
    for name, case in list(out.items()) + [
        (
            "M + T | no first line",
            Case(groups["M"].pages + groups["T"].pages, {q: groups[q].bifolia[q] for q in probe.MAIN_QUIRES}, order),
        )
    ]:
        out[name.replace("no first line", "all lines")] = Case(case.pages, case.bifolia, case.order, False)
    return out


def measure(case: Case, rng: random.Random) -> dict[str, float]:
    """The four links of i_mean and ch_share of the case and the two words of the verdict rule as 0 / 1."""
    np_rng = np.random.default_rng(rng.getrandbits(63))
    x = common.column(case.pages, "i_mean", case.drop_first)
    y = common.column(case.pages, "ch_share", case.drop_first)
    by_quire, by_bifolium = [], []
    for pairs in case.bifolia.values():
        names = sorted((p for pair in pairs for leaf in pair for p in leaf.pages), key=case.order.get)
        by_quire.append(arrays(names, x, y))
        by_bifolium += [arrays([p for leaf in pair for p in leaf.pages], x, y) for pair in pairs]
    dx, dy, _ = differences(case.bifolia, x, y)

    original = position.residual_link(by_quire, np_rng)
    residual = position.residual_link(by_bifolium, np_rng)
    difference = position.difference_link(dx, dy, np_rng)
    shifted = position.shift_link(by_quire)
    pearson, p_pearson = difference_pearson(case.bifolia, x, y, np_rng)
    setting = difference.p < 0.01 or (difference.p < 0.05 and residual.p < 0.01)
    return {
        "r0": original.r,
        "p0": original.p,
        "r1": residual.r,
        "p1": residual.p,
        "r2": difference.r,
        "p2": difference.p,
        "leaves": difference.n,
        "r2 pearson": pearson,
        "p2 pearson": p_pearson,
        "r3": shifted.r,
        "p3": shifted.p,
        "shifts": shifted.nulls,
        "pages": original.n,
        "setting": float(setting),
        "arc": float(residual.p > 0.1 and difference.p > 0.1),
    }


def arrays(names: list[str], x: common.Column, y: common.Column) -> tuple[np.ndarray, np.ndarray]:
    kept = [n for n in names if math.isfinite(x.get(n, math.nan)) and math.isfinite(y.get(n, math.nan))]
    return np.array([x[n] for n in kept]), np.array([y[n] for n in kept])


def differences(bifolia: dict, x: common.Column, y: common.Column) -> tuple[np.ndarray, np.ndarray, list[common.Leaf]]:
    """Recto minus verso of both quantities for the leaves that have both sides."""
    dx, dy, leaves = [], [], []
    for pairs in bifolia.values():
        for leaf in (leaf for pair in pairs for leaf in pair):
            xr, xv = common.leaf_sides(leaf, x)
            yr, yv = common.leaf_sides(leaf, y)
            if all(math.isfinite(v) for v in (xr, xv, yr, yv)):
                dx.append(xr - xv)
                dy.append(yr - yv)
                leaves.append(leaf)

    return np.array(dx), np.array(dy), leaves


def difference_pearson(
    bifolia: dict, x: common.Column, y: common.Column, rng: np.random.Generator
) -> tuple[float, float]:
    """Pearson of the differences (quire means of the differences off) against the leaves dealt anew inside the quire."""
    groups = []
    for quire, pairs in bifolia.items():
        dx, dy, _ = differences({quire: pairs}, x, y)
        groups.append((dx, dy))
    found = position.residual_link(groups, rng)
    return found.r, found.p


def controls(run: control.Control, case: Case, quire_of: dict[str, str]) -> None:
    arc = position.arc_of(case.bifolia)
    names = [p.name for p in case.pages]
    for draw in range(CONTROL_DRAWS):
        rng = run.stream("control", draw)
        base = common.dealt_words(case.pages, quire_of, rng)
        hidden = {name: rng.gauss(0, 1) for name in names}
        own = {family: {name: rng.gauss(0, 1) for name in names} for family in ARC}
        shifts = {
            "words dealt": {family: {} for family in ARC},
            "arc": {f: {n: ARC[f] * arc[n] + OWN[f] * own[f][n] for n in names} for f in ARC},
            "joint": {f: {n: JOINT[f] * hidden[n] for n in names} for f in ARC},
            "joint, half": {f: {n: 0.5 * JOINT[f] * hidden[n] for n in names} for f in ARC},
            "arc + joint": {f: {n: ARC[f] * arc[n] + JOINT[f] * hidden[n] for n in names} for f in ARC},
        }
        for name, by_family in shifts.items():
            written = base
            for family, shift_of in by_family.items():
                written = position.planted_values(written, shift_of, quire_of, family, rng)
            run.candidate(name, f"draw {draw}", Case(written, case.bifolia, case.order))
    print(f"  control: {CONTROL_DRAWS} draws done", file=sys.stderr, flush=True)

    for name in dict.fromkeys(r.name for r in run.rows):
        rows = [r.values for r in run.rows if r.name == name]
        print(
            f"  {name:13} median r0 {med(rows, 'r0'):+.3f}  (0) p < 0.01: {count(rows, 'p0', 0.01):2d}; "
            f"(1) r {med(rows, 'r1'):+.3f} p < 0.01: {count(rows, 'p1', 0.01):2d}; "
            f"(2) r {med(rows, 'r2'):+.3f} p < 0.01: {count(rows, 'p2', 0.01):2d}, p < 0.05: {count(rows, 'p2', 0.05):2d}; "
            f"(3) p < 0.05: {count(rows, 'p3', 0.05):2d}; says setting {sum(r['setting'] > 0.5 for r in rows):2d}, "
            f"says arc {sum(r['arc'] > 0.5 for r in rows):2d}  of {len(rows)}"
        )


def med(rows: list[dict], key: str) -> float:
    return float(np.median([float(r[key]) for r in rows]))


def count(rows: list[dict], key: str, level: float) -> int:
    return sum(float(r[key]) < level for r in rows)


def describe_rows(run: control.Control) -> str:
    out = ["", "EVERY ROW OF THE MANUSCRIPT (p one sided)"]
    for row in run.rows:
        if row.kind not in ("manuscript", "beside"):
            continue

        v = row.values
        word = "setting of the page" if v["setting"] else "arc of the quire" if v["arc"] else "undecided"
        out += [
            f"  {row.name}{'  <- decides' if row.kind == 'manuscript' else ''}",
            f"    (0) pages in the quire, pages dealt      r {v['r0']:+.3f}  p {v['p0']:.4f}  ({v['pages']} pages)",
            f"    (1) residuals after the bifolium mean     r {v['r1']:+.3f}  p {v['p1']:.4f}",
            f"    (2) recto - verso, signs flipped (MAIN)   r {v['r2']:+.3f}  p {v['p2']:.4f}  ({v['leaves']} leaves); Pearson, leaves dealt r {v['r2 pearson']:+.3f} p {v['p2 pearson']:.4f}",
            f"    (3) pages in the quire, circular shifts   r {v['r3']:+.3f}  p {v['p3']:.4f}  ({v['shifts']} combinations of shifts, least p {1 / v['shifts']:.4f})",
            f"    by the rule: {word}",
        ]
    return "\n".join(out)


def describe_leaves(case: Case) -> str:
    x = common.column(case.pages, "i_mean", True)
    y = common.column(case.pages, "ch_share", True)
    n = common.column(case.pages, "n_words", True)
    dx, dy, leaves = differences(case.bifolia, x, y)
    scale = math.sqrt(float((dx * dx).sum()) * float((dy * dy).sum()))
    out = [
        "",
        "LEAVES of (2): recto - verso (first lines left out); share = the leaf's part of r (2), they sum to r",
        f"  {'leaf':6}{'bif':>5}{'d i_mean':>10}{'d ch_share':>12}{'d n_words':>11}{'share of r':>12}",
    ]
    for leaf, a, b in zip(leaves, dx, dy):
        nr, nv = common.leaf_sides(leaf, n)
        out.append(
            f"  {leaf.pages[0][:-1]:6}{leaf.quire + leaf.sheet:>5}{a:+10.3f}{b:+12.3f}{nr - nv:+11.0f}{a * b / scale:+12.3f}"
        )
    same = int(np.sum(dx * dy > 0))
    out.append(f"  leaves where both differences have the same sign: {same} of {len(dx)}")
    for left_out in ("f108",):
        keep = np.array([leaf.pages[0][:-1] != left_out for leaf in leaves])
        found = position.difference_link(dx[keep], dy[keep], np.random.default_rng(SEED))
        out.append(f"  (2) without {left_out} (post hoc): r {found.r:+.3f} p {found.p:.4f} ({found.n} leaves)")
    return "\n".join(out)


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="The page link of i_mean and ch_share with the position in the quire taken off."
    )
    parser.add_argument(
        "--control-only", action="store_true", help="stop after the planted controls, before the manuscript"
    )
    return parser.parse_args(argv)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
