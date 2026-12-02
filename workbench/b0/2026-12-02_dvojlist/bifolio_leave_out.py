"""
Post hoc, after the look at bifolio_mirror_run.txt: which bifolia carry the mirror of quires M and T?

Question  the registered run found the mirror of ch_share over M and T together. Two kinds of bifolia can be alike
          for another reason than being one sheet: the innermost one of today (its two leaves follow each other in
          the reading order: f79 ~ f80 in M; f108 ~ f111 in T, where f109 and f110 are lost), and the outermost one
          (the first and the last leaf of the quire: f75 ~ f84, f103 ~ f116). I209 kept adjacent bifolia apart for the
          same reason.
Measure   bifolio_common.mirror as registered (first lines of paragraphs left out, a leaf = the mean of its pages), with
          one bifolium left out in turn, without the adjacent ones, without the outermost ones, without both.
Null      the leaves that stay dealt anew inside their quire, 10 000 deals, p one sided.
Control   none of its own: the measure is the registered one; with 4 or fewer bifolia in a quire the test has little
          power (bifolio_mirror_run.txt, the power curve), so a lost mirror here is "weak", not "no".
Nothing here is a verdict: every row is post hoc.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-12-02_dvojlist ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-02_dvojlist/bifolio_leave_out.py > results/2026-12-02_bifolio_i_bench/bifolio_leave_out_run.txt
"""

from __future__ import annotations

import sys

from box import sources
from box.control import streams
from analysis.stranka import bifolio_page_memory as binding_of_i209

import bifolio_common as common
import bifolio_mirror as probe

VARIABLES = ("ch_share", "i_mean", "k_share", "n_words")
ADJACENT = (("M", "5"), ("T", "6"))
OUTERMOST = (("M", "1"), ("T", "1"))


def main() -> None:
    binding = binding_of_i209.bind()
    pages, text = common.load_pages()
    print(sources.banner(text))
    print("POST HOC (after the look at bifolio_mirror_run.txt): no row here is a verdict")
    group = probe.groups_of(pages, binding)["B"]
    bifolia = {q: pairs for q, pairs in group.bifolia.items() if q in probe.MAIN_QUIRES}
    every = [(q, first.sheet) for q, pairs in bifolia.items() for first, _ in pairs]
    sets = {"all 11 bifolia": ()}
    sets.update({f"without {q}{sheet} ({name_of(bifolia, q, sheet)})": ((q, sheet),) for q, sheet in every})
    sets["without the adjacent ones (M5, T6)"] = ADJACENT
    sets["without the outermost ones (M1, T1)"] = OUTERMOST
    sets["without both (M1, M5, T1, T6)"] = ADJACENT + OUTERMOST

    for variable in VARIABLES:
        values = common.column(group.pages, variable, True)
        print(f"\n{variable} (first lines left out): r, p, bifolia; then each quire apart")
        for name, left_out in sets.items():
            kept = without(bifolia, left_out)
            cells = [cell(kept, values, 2, variable, name, "both")]
            cells += [f"{q} " + cell({q: kept[q]}, values, 2, variable, name, q) for q in kept]
            print(f"  {name:38} " + "  | ".join(cells))


def name_of(bifolia: dict, quire: str, sheet: str) -> str:
    first, second = next(pair for pair in bifolia[quire] if pair[0].sheet == sheet)
    return f"{first.pages[0][:-1]}~{second.pages[0][:-1]}"


def without(bifolia: dict, left_out: tuple[tuple[str, str], ...]) -> dict:
    return {q: [pair for pair in pairs if (q, pair[0].sheet) not in left_out] for q, pairs in bifolia.items()}


def cell(bifolia: dict, values: common.Column, min_bifolia: int, *parts: object) -> str:
    blocks = common.quire_arrays(bifolia, lambda leaf: common.leaf_value(leaf, values), min_bifolia)
    found = common.mirror(blocks, streams.np_rng(probe.SEED, "leave out", *parts))
    return f"r {found.r:+.3f} p {found.p:.4f} ({found.bifolia})"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
