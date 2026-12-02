"""
Does the share of `k` against `t` mirror by bifolia, or is it the memory of neighbouring leaves?

Question  bifolio_mirror found, unpredicted, k_share alike on conjugate leaves in language A (hand 1, 17 bifolia in 5
          quires, p 0.0059) and in B (quires M and T, p 0.0051) against the leaves dealt anew inside the quire. That
          null does not keep what is known: neighbouring pages are alike in k / t (I202), and the innermost bifolium
          is two neighbouring leaves. Is the mirror more than the order of the leaves gives?
Measure   bifolio_common.mirror (the mean product of conjugate leaves standardised inside the quire; a leaf = the
          mean of its pages; first lines of paragraphs left out, all lines beside) with two nulls side by side:
          dealt   the leaves dealt anew inside the quire, 10 000 deals;
          shift   the leaves' values shifted in a circle along the order of the quire's leaves (neighbours stay
                  neighbours), every combination of the quires' shifts, exact. A quire of L leaves gives L / 2
                  different pairings, so the least p is 1 / the product of L / 2 over the quires (printed).
Verdict   written before: "bifolium" when p under the circular null is < 0.01; "neighbourhood, not bifolium" when it
          is > 0.1 while the dealt null gave < 0.01; otherwise "undecided". Where the least p of the circular null is
          not under 0.01 the verdict cannot be "bifolium" and the row says so.
Control   on the words of the group's quires dealt among the pages of their quire, CONTROL_DRAWS draws, for A and for
          B apart: (i) nothing planted; (ii) a memory of neighbouring leaves without a bifolium (a random walk along
          the leaves, steps of WALK_STEP sd of the quire's real leaves, `t` <-> `k` rewritten): must not report under
          the circular null; (iii) a setting per bifolium of +-BIFOLIUM_SD sd: must report under the circular null
          where its least p allows (A).
Merges    nothing; benches are not counted, a word with `k` and `t` counts on both sides.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-12-02_dvojlist ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-02_dvojlist/bifolio_k_share.py > results/2026-12-02_bifolio_i_bench/bifolio_k_share_run.txt
"""

from __future__ import annotations

import sys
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

SEED = 2026120203
CONTROL_DRAWS = 20
WALK_STEP = 1.0
BIFOLIUM_SD = 2.0
HOLDS = "p shift < 0.01"
BESIDE = ("ch_share", "i_mean", "e_mean", "n_words")
PREDICTION = """\
Written before any number under the circular null (known: under the dealt null A r +0.418 p 0.0059, B r +0.596
p 0.0051; without the adjacent bifolia of M and T B falls to +0.392 p 0.0600, M alone to -0.147):
B cannot reach p < 0.01 under the circular null (two quires). For A I expect the circular p between 0.01 and 0.1:
"undecided", leaning to neighbourhood, because in M the mirror of k_share stood on the adjacent bifolium."""


@dataclass
class Case:
    pages: list[common.PageText]
    bifolia: dict
    order: dict[str, int]
    variable: str = "k_share"
    drop_first: bool = True
    min_bifolia: int = common.MIN_BIFOLIA


def rule() -> control.Rule:
    return control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("nothing [A]", "words dealt [A]", HOLDS, "at most 0.1"),
            control.Check("walk [A]", "walk [A]", HOLDS, "at most 0.1"),
            control.Check("bifolium [A]", "bifolium [A]", HOLDS, "at least 0.8"),
            control.Check("nothing [B]", "words dealt [B]", "p shift < 0.05", "at most 0.1"),
            control.Check("walk [B]", "walk [B]", "p shift < 0.05", "at most 0.1"),
        ),
        power=None,
        show=("r", "p dealt", "p shift", "least p", "bifolia", "quires"),
        prediction=PREDICTION,
        changes="none",
    )


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    binding = binding_of_i209.bind()
    pages, text = common.load_pages()
    run = control.Control("bifolio_k_share", rule(), measure, SEED, None, __file__, streams="row")
    print(run.header(sources.banner(text)), flush=True)
    order = {name: place.index for name, place in binding.items()}
    quire_of = {name: place.quire for name, place in binding.items()}
    groups = probe.groups_of(pages, binding)
    cases = {
        "A": Case(groups["A"].pages, groups["A"].bifolia, order),
        "B": Case(groups["B"].pages, groups["B"].bifolia, order),
    }
    print(describe_shifts(cases), flush=True)

    print("\nCONTROL on the words of the quires dealt among the pages of their quire", flush=True)
    for name, case in cases.items():
        controls(run, name, case, quire_of)
    if args.control_only:
        print(run.report())
        return

    print("\nMANUSCRIPT", flush=True)
    run.manuscript("A hand 1 | k_share | no first line", cases["A"])
    run.manuscript("B, M + T | k_share | no first line", cases["B"])
    for name, case in cases.items():
        label = "A hand 1" if name == "A" else "B, M + T"
        run.manuscript(
            f"{label} | k_share | all lines", Case(case.pages, case.bifolia, order, drop_first=False), verdict=False
        )
        for variable in BESIDE:
            run.manuscript(
                f"{label} | {variable} | no first line", Case(case.pages, case.bifolia, order, variable), verdict=False
            )
    for quire in probe.MAIN_QUIRES:
        chosen = Case(groups[quire].pages, groups[quire].bifolia, order)
        run.manuscript(f"quire {quire} | k_share | no first line", chosen, verdict=False)
    print(run.report(), flush=True)
    print(describe_rows(run))
    print(describe_quires(cases))


def measure(case: Case, rng: random.Random) -> dict[str, float]:
    """The mirror of the case's quantity under the two nulls."""
    values = common.column(case.pages, case.variable, case.drop_first)
    blocks = common.quire_arrays(case.bifolia, lambda leaf: common.leaf_value(leaf, values), case.min_bifolia)
    dealt = common.mirror(blocks, np.random.default_rng(rng.getrandbits(63)))
    r, p, combinations, least = position.shift_mirror(
        position.ordered_quires(case.bifolia, values, case.order, case.min_bifolia)
    )
    return {
        "r": r,
        "p dealt": dealt.p,
        "p shift": p,
        "least p": least,
        "combinations": combinations,
        "bifolia": dealt.bifolia,
        "quires": dealt.quires,
    }


def controls(run: control.Control, name: str, case: Case, quire_of: dict[str, str]) -> None:
    real = common.column(case.pages, "k_share", True)
    kept = position.ordered_quires(case.bifolia, real, case.order)
    bifolia = {quire: case.bifolia[quire] for quire in kept}
    names = {p for _, _, leaves in kept.values() for leaf in leaves for p in leaf.pages}
    pages = [p for p in case.pages if p.name in names]
    spread = common.leaf_sd(bifolia, real)
    print(
        f"  [{name}] the sd of k_share over the leaves of a quire (real pages, the unit of the plants): "
        + ", ".join(f"{q} {v:.4f}" for q, v in spread.items())
    )
    group_of = {
        p: (leaf.quire, leaf.sheet) for pairs in bifolia.values() for pair in pairs for leaf in pair for p in leaf.pages
    }
    for draw in range(CONTROL_DRAWS):
        rng = run.stream("control", name, draw)
        base = common.dealt_words(pages, quire_of, rng)
        walk = {}
        for quire, (_, _, leaves) in kept.items():
            steps = np.cumsum([rng.gauss(0, WALK_STEP * spread[quire]) for _ in leaves])
            for leaf, value in zip(leaves, steps - steps.mean()):
                walk.update({p: float(value) for p in leaf.pages})
        texts = {
            f"words dealt [{name}]": base,
            f"walk [{name}]": position.planted_values(base, walk, quire_of, "k", rng),
            f"bifolium [{name}]": position.planted_values(
                base,
                {p: rng_sign(group_of[p], draw, name) * BIFOLIUM_SD * spread[quire_of[p]] for p in names},
                quire_of,
                "k",
                rng,
            ),
        }
        for label, written in texts.items():
            run.candidate(label, f"draw {draw}", Case(written, bifolia, case.order))
    print(f"  control {name}: {CONTROL_DRAWS} draws done", file=sys.stderr, flush=True)

    for label in (f"words dealt [{name}]", f"walk [{name}]", f"bifolium [{name}]"):
        rows = [r.values for r in run.rows if r.name == label]
        print(
            f"  {label:18} median r {np.median([r['r'] for r in rows]):+.3f}; dealt null p < 0.01: {sum(r['p dealt'] < 0.01 for r in rows):2d}; "
            f"circular null p < 0.01: {sum(r['p shift'] < 0.01 for r in rows):2d}, p < 0.05: {sum(r['p shift'] < 0.05 for r in rows):2d}  of {len(rows)}"
        )


def rng_sign(group: tuple[str, str], draw: int, name: str) -> int:
    """The sign of a bifolium's setting in a draw, from a stream of its own."""
    return random.Random(f"{SEED} {name} {draw} {group}").choice((-1, 1))


def describe_shifts(cases: dict[str, Case]) -> str:
    out = [
        "",
        "THE CIRCULAR NULL: leaves of the complete bifolia in the order of the book, shifted in a circle inside the quire",
    ]
    for name, case in cases.items():
        values = common.column(case.pages, "n_words", True)
        kept = position.ordered_quires(case.bifolia, values, case.order)
        parts = []
        least = 1.0
        for quire, (found, pairs, leaves) in kept.items():
            share = position.least_share(len(found), pairs)
            least *= share
            parts.append(
                f"{quire}: {len(found)} leaves ({leaves[0].pages[0][:-1]} to {leaves[-1].pages[0][:-1]}), {round(1 / share)} different pairings"
            )
        out.append(f"  [{name}] " + "; ".join(parts))
        out.append(f"       different combinations {round(1 / least)}, the least p that can be reached {least:.4f}")
    return "\n".join(out)


def describe_rows(run: control.Control) -> str:
    out = ["", "EVERY ROW OF THE MANUSCRIPT: r; p under the leaves dealt; p under the circular shifts (its least p)"]
    for row in run.rows:
        if row.kind not in ("manuscript", "beside"):
            continue

        v = row.values
        out.append(
            f"  {row.name:42} r {v['r']:+.3f}  dealt p {v['p dealt']:.4f}  circular p {v['p shift']:.4f} (least {v['least p']:.4f})  "
            f"bifolia {v['bifolia']} in {v['quires']} quires{'  <- decides' if row.kind == 'manuscript' else ''}"
        )
    return "\n".join(out)


def describe_quires(cases: dict[str, Case]) -> str:
    out = ["", "k_share LEAF BY LEAF in the order of the book (first lines left out), and each quire's own mirror"]
    for name, case in cases.items():
        values = common.column(case.pages, "k_share", True)
        for quire, (found, pairs, leaves) in position.ordered_quires(case.bifolia, values, case.order).items():
            r, p, _, least = position.shift_mirror({quire: (found, pairs, leaves)})
            neighbours = float(np.corrcoef(found[:-1], found[1:])[0, 1])
            cells = " ".join(f"{leaf.pages[0][:-1]}={v:.3f}" for leaf, v in zip(leaves, found))
            out.append(f"  [{name}] {quire}: {cells}")
            out.append(
                f"        mirror r {r:+.3f}, circular p {p:.4f} (least {least:.4f}); neighbouring leaves r {neighbours:+.3f}"
            )
    return "\n".join(out)


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="The mirror of k_share by bifolia under two nulls.")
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
