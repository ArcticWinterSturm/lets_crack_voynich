"""
Do two quantities of a page of Currier B mirror by bifolia inside a quire?

Question  (a claim of a second reading, an independent pass; repeated here on our reading and rules) the mean number of
          `i` in `ain` / `aiin` / `aiiin` and the share of `ch` against `sh` of a leaf are more alike on the conjugate leaf
          of the same bifolium than on other leaves of the quire; reported for quires 13 (f75 to f84) and 20 (f103 to
          f116). The number of `e` does not mirror (I209).
Measure   bifolio_common.mirror: r = the pooled correlation of conjugate leaves standardised inside their quire, a leaf
          = the mean of its pages; the main variant leaves out the first line of every paragraph (I396). Beside: the first
          lines kept; pages paired by side (recto with recto) and by the face of the flat sheet (recto with verso).
Null      the leaves dealt anew inside their quire (recto and verso stay together), 10 000 deals, p one sided.
Scope     main: every quire with at least 3 complete bifolia of language B, together (in ZL's binding these are quires M
          = 13 and T = 20 only), hands 2 and 3 apart; beside: quires with at least 2 (E, F join), the five herbal
          bifolia of hand 2 as one group (leaves dealt across them: the position in the book is not held), language A
          of hand 1 with the same rule.
Control   on the real pages of the main quires, CONTROL_DRAWS draws each, for ch_share and i_mean: (i) the words dealt
          among the pages of the quire, and the real pages with the leaves dealt anew: must not report; (ii) a setting
          per bifolium (+ or - a shift, `sh` <-> `ch` or `ain` <-> `aiin` rewritten in that share of the units): on
          the words dealt at ABSOLUTE_SHIFT, on the real pages with the leaves dealt at CHECK_SD times the sd of the
          quire's leaves (the bifolium then carries about 0.8 of the leaves' variance): must report; (iii) the same
          setting drawn per page and per leaf: must not. Other strengths are printed as the power curve.
Density   the same on the residuals of a line on n_words inside the quire; the page correlation of i_mean and ch_share
          with n_words taken off; quire T without f108v, f111r, f111v, f116r.
Words     ch_share for word pairs that differ in `ch` / `sh` only, i_mean for pairs that differ in `ain` / `aiin`, the
          rest, and the split of a page's value into its skeletons' part and its own excess (adjusted_columns).
Link      the correlation of i_mean and ch_share over pages inside a quire, one of them dealt among the quire's pages.
Reading   the share of a page's words that ZL marks as an alternative `[a:b]` or unreadable `?`, from the raw file:
          does it mirror, does it go with i_mean or ch_share. There is no second transliteration in the repository.
Merges    nothing; `ch` and `sh` are units of the canonical reading, a word with both counts on both sides.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-12-02_dvojlist ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-02_dvojlist/bifolio_mirror.py > results/2026-12-02_bifolio_i_bench/bifolio_mirror_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import random
import argparse
import collections
from dataclasses import dataclass

import numpy as np

from box import control
from box import sources
from q_marker import LOCUS
from box.sources import paths
from box.control import streams
from q_marker import PAGE_HEADER
from analysis.stranka import bifolio_page_memory as binding_of_i209

import bifolio_common as common

SEED = 20261202
CONTROL_DRAWS = 20
ABSOLUTE_SHIFT = 0.15
CHECK_SD = 2.0
POWER_SHIFTS = (0.04, 0.075)
POWER_SDS = (1.0, 1.5)
MAIN_QUIRES = ("M", "T")
QUIRE_NUMBER = {"M": 13, "T": 20}
T_LEFT_OUT = ("f108v", "f111r", "f111v", "f116r")
FAMILIES = {"ch": "ch_share", "i": "i_mean"}
SHOWN = ("i_mean", "ch_share", "e_mean", "k_share", "n_words", "i_any")
HOLDS = "p < 0.01"
WORD = re.compile(r"(?:\[[^\]]*\]|[^.,\[])+")
TAG = re.compile(r"<[^>]*>")
PREDICTION = """\
Written before any number of the manuscript was seen (the binding and the page sizes were):
main (quires M and T together, first lines of paragraphs left out): I expect ch_share to hold (p < 0.01) and i_mean to be
weaker (0.01 to 0.1), both mostly from quire T; e_mean and k_share not (I209); n_words to mirror in T (the second
reading says so). After n_words is taken off I expect ch_share to stay and i_mean in T to weaken. Language A: nothing.
The herbal bifolia of hand 2: too few (5) to say. Vocabulary: the mirror of ch_share to stand in the adjusted part
(inside skeletons), not in the vocabulary part. The share of uncertain readings: no mirror.
Verdict rule: "holds" when the main test gives p < 0.01 for i_mean or ch_share, every check passes and the effect
survives n_words taken off (p < 0.05 on the residuals); otherwise "only in the two quires" (they are the whole main
scope: then the word is about M and T apart), "density" or "no"."""

CHANGES = """\
The first registration (rule 8821877e, control only, the manuscript not measured; kept as
bifolio_mirror_control1_run.txt) failed its checks on power, not on false reports: nulls and settings per page and per
leaf reported 0 of 20 everywhere, but a setting per bifolium of +-0.075 was seen 18 of 20 (ch) and 9 of 20 (i) on the
words dealt, and only 2 and 0 of 20 on the real pages with the leaves dealt (+-0.15 there: 16 and 1 of 20). With 11
bifolia p < 0.01 needs r of about 0.68, and +-0.075 is small beside the real spread of the leaves. The strength of the
plant on the real pages is now in units of that spread (the sd of the quire's leaves, printed), the check stands on
+-2 sd (the bifolium carries about 0.8 of the leaves' variance; the claim to repeat is r 0.68 to 0.78) and on +-0.15
on the words dealt; settings per page and per leaf are planted on both bases too. The measure, the null, the scope and
the verdict rule are as they were."""


@dataclass
class Case:
    """What the measure takes: page values (or counts to pool by leaf), the bifolia and how a leaf is read."""

    bifolia: dict
    values: common.Column
    mode: str = "leaf"
    min_bifolia: int = common.MIN_BIFOLIA
    counts: common.Counts | None = None
    covariate: common.Column | None = None


@dataclass
class Group:
    name: str
    pages: list[common.PageText]
    bifolia: dict
    min_bifolia: int = common.MIN_BIFOLIA


def rule() -> control.Rule:
    checks = []
    for family in FAMILIES:
        checks += [
            control.Check(f"words dealt [{family}]", f"words dealt [{family}]", HOLDS, "at most 0.1"),
            control.Check(f"leaves dealt [{family}]", f"leaves dealt [{family}]", HOLDS, "at most 0.1"),
            control.Check(
                f"page, words [{family}]",
                f"plant page {ABSOLUTE_SHIFT} on words dealt [{family}]",
                HOLDS,
                "at most 0.1",
            ),
            control.Check(
                f"leaf, words [{family}]",
                f"plant leaf {ABSOLUTE_SHIFT} on words dealt [{family}]",
                HOLDS,
                "at most 0.1",
            ),
            control.Check(
                f"page, leaves [{family}]", f"plant page {CHECK_SD} sd on leaves dealt [{family}]", HOLDS, "at most 0.1"
            ),
            control.Check(
                f"leaf, leaves [{family}]", f"plant leaf {CHECK_SD} sd on leaves dealt [{family}]", HOLDS, "at most 0.1"
            ),
            control.Check(
                f"plant, words [{family}]",
                f"plant bifolium {ABSOLUTE_SHIFT} on words dealt [{family}]",
                HOLDS,
                "at least 0.9",
            ),
            control.Check(
                f"plant, leaves [{family}]",
                f"plant bifolium {CHECK_SD} sd on leaves dealt [{family}]",
                HOLDS,
                "at least 0.8",
            ),
        ]
    return control.Rule(
        holds=HOLDS,
        checks=tuple(checks),
        power=None,
        show=("r", "p", "null sd", "bifolia", "quires"),
        prediction=PREDICTION,
        changes=CHANGES,
    )


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    binding = binding_of_i209.bind()
    pages, text = common.load_pages()
    run = control.Control("bifolio_mirror", rule(), measure, SEED, None, __file__, streams="row")
    print(run.header(sources.banner(text)), flush=True)
    quire_of = {name: place.quire for name, place in binding.items()}
    groups = groups_of(pages, binding)
    print(describe_binding(groups, pages), flush=True)

    print("\n(4) CONTROL on the real pages of the main quires, before the manuscript", flush=True)
    controls(run, groups["B"], binding, quire_of)
    if args.control_only:
        print(run.report())
        return

    print("\n(3) MAIN TEST and the rows beside", flush=True)
    main_rows(run, groups)
    verdict = run.verdict()
    print(run.report(verdict), flush=True)
    print(describe_main(run))
    print(describe_quires(groups))
    print(describe_density(groups, quire_of))
    print(describe_vocabulary(groups, quire_of))
    print(describe_link(groups, pages, quire_of))
    print(describe_reading(groups, pages, quire_of))


def groups_of(pages: list[common.PageText], binding: dict) -> dict[str, Group]:
    def group(name: str, chosen: list[common.PageText], min_bifolia: int = common.MIN_BIFOLIA) -> Group:
        return Group(name, chosen, common.leaves_of(binding, [p.name for p in chosen]), min_bifolia)

    b = [p for p in pages if p.language == "B" and p.name in binding]
    out = {
        "B": group("B, quires with >= 3 bifolia", b),
        "hand 2": group("B hand 2", [p for p in b if p.hand == "2"]),
        "hand 3": group("B hand 3", [p for p in b if p.hand == "3"]),
        "B >= 2": group("B, quires with >= 2 bifolia", b, 2),
        "A": group("A hand 1", [p for p in pages if p.language == "A" and p.hand == "1" and p.name in binding]),
    }
    for quire in MAIN_QUIRES:
        out[quire] = group(f"quire {quire} ({QUIRE_NUMBER[quire]})", [p for p in b if binding[p.name].quire == quire])
    out["T cut"] = group(
        "quire T without " + " ".join(T_LEFT_OUT), [p for p in out["T"].pages if p.name not in T_LEFT_OUT]
    )
    herbal = [p for p in b if p.hand == "2" and binding[p.name].quire not in MAIN_QUIRES]
    pairs = [pair for found in common.leaves_of(binding, [p.name for p in herbal]).values() for pair in found]
    out["herbal"] = Group("herbal B hand 2, bifolia of all quires as one group", herbal, {"herbal": pairs})
    return out


def measure(case: Case, rng: random.Random) -> dict[str, float]:
    """The mirror of one page quantity over the bifolia of the case."""
    found = common.mirror(blocks_of(case), np.random.default_rng(rng.getrandbits(63)), face=case.mode == "face")
    return {"r": found.r, "p": found.p, "null sd": found.null_sd, "bifolia": found.bifolia, "quires": found.quires}


def blocks_of(case: Case) -> dict[str, np.ndarray]:
    if case.counts is not None:
        return common.quire_arrays(case.bifolia, lambda leaf: common.leaf_pooled(leaf, case.counts), case.min_bifolia)
    if case.mode != "leaf":
        return common.quire_arrays(case.bifolia, lambda leaf: common.leaf_sides(leaf, case.values), case.min_bifolia)
    if case.covariate is None:
        return common.quire_arrays(case.bifolia, lambda leaf: common.leaf_value(leaf, case.values), case.min_bifolia)

    return residual_blocks(case)


def residual_blocks(case: Case) -> dict[str, np.ndarray]:
    """The leaves' values with a line on the covariate taken off inside the quire, over the complete bifolia."""
    both = common.quire_arrays(
        case.bifolia,
        lambda leaf: (common.leaf_value(leaf, case.values), common.leaf_value(leaf, case.covariate)),
        0,
    )
    blocks, covariate = {}, {}
    for quire, block in both.items():
        kept = block[np.isfinite(block).all(axis=(1, 2))]
        if len(kept) >= max(case.min_bifolia, 2):
            blocks[quire] = kept[:, :, :1]
            covariate[quire] = kept[:, :, 1:]

    return common.residuals(blocks, covariate)


def controls(run: control.Control, group: Group, binding: dict, quire_of: dict[str, str]) -> None:
    bifolia = {q: pairs for q, pairs in group.bifolia.items() if q in MAIN_QUIRES}
    names = {p for pairs in bifolia.values() for pair in pairs for leaf in pair for p in leaf.pages}
    pages = [p for p in group.pages if p.name in names]
    by = {
        "bifolium": {p.name: binding[p.name].bifolium for p in pages},
        "leaf": {p.name: binding[p.name].leaf for p in pages},
        "page": {p.name: p.name for p in pages},
    }
    for family, variable in FAMILIES.items():
        spread = common.leaf_sd(bifolia, common.column(pages, variable, True))
        print(
            f"  {variable}: the sd of the leaves of a quire (real pages, the unit of the plants in sd): "
            + ", ".join(f"{q} {v:.4f}" for q, v in spread.items())
        )
        for draw in range(CONTROL_DRAWS):
            rng = run.stream("control", family, draw)
            bases = {
                "words dealt": common.dealt_words(pages, quire_of, rng),
                "leaves dealt": common.dealt_leaves(pages, bifolia, rng),
            }
            texts = {f"{name} [{family}]": base for name, base in bases.items()}
            for unit in ("page", "leaf", "bifolium"):
                absolute = (ABSOLUTE_SHIFT, *POWER_SHIFTS) if unit == "bifolium" else (ABSOLUTE_SHIFT,)
                for shift in absolute:
                    texts[f"plant {unit} {shift} on words dealt [{family}]"] = common.planted(
                        bases["words dealt"], by[unit], quire_of, family, shift, rng
                    )
                for sds in (CHECK_SD, *POWER_SDS) if unit == "bifolium" else (CHECK_SD,):
                    texts[f"plant {unit} {sds} sd on leaves dealt [{family}]"] = common.planted(
                        bases["leaves dealt"], by[unit], quire_of, family, {q: sds * v for q, v in spread.items()}, rng
                    )
            for name, written in texts.items():
                run.candidate(name, f"draw {draw}", Case(bifolia, common.column(written, variable, True)))
        print(f"  control {family}: {CONTROL_DRAWS} draws done", file=sys.stderr, flush=True)

    print(f"  candidates measured: {len(run.rows)} (the table and the checks stand under the main test)")
    for family in FAMILIES:
        for name in dict.fromkeys(r.name for r in run.rows if r.name.endswith(f"[{family}]")):
            ps = [float(r.values["p"]) for r in run.rows if r.name == name]
            rs = [float(r.values["r"]) for r in run.rows if r.name == name]
            print(
                f"  {name:56} reports (p < 0.01) {sum(p < 0.01 for p in ps):2d} of {len(ps)}; median r {np.median(rs):+.3f}, median p {np.median(ps):.4f}"
            )


def main_rows(run: control.Control, groups: dict[str, Group]) -> None:
    for key in ("B", "hand 2", "hand 3", "B >= 2", "herbal", "A"):
        group = groups[key]
        for variable in SHOWN:
            for drop in (True, False):
                values = common.column(group.pages, variable, drop)
                for mode in ("leaf", "side", "face"):
                    if mode != "leaf" and key != "B":
                        continue

                    decides = key == "B" and drop and mode == "leaf" and variable in FAMILIES.values()
                    unit = row_name(group.name, variable, drop, mode)
                    run.manuscript(unit, Case(group.bifolia, values, mode, group.min_bifolia), verdict=decides)


def row_name(group: str, variable: str, drop: bool, mode: str) -> str:
    return f"{group} | {variable} | {'no first line' if drop else 'all lines'} | {mode}"


def describe_binding(groups: dict[str, Group], pages: list[common.PageText]) -> str:
    out = ["", "BINDING (ZL $Q $B $F through analysis.stranka.bifolio_page_memory.bind, the map of I209)"]
    for group in groups.values():
        kept = {q: pairs for q, pairs in group.bifolia.items() if len(pairs) >= group.min_bifolia}
        said = "; ".join(
            f"{q}: " + " ".join(f"{a.pages[0][:-1]}~{b.pages[0][:-1]}" for a, b in pairs) for q, pairs in kept.items()
        )
        out.append(f"  {group.name}: {len(group.pages)} pages; quires kept: {said or 'none'}")
    hands = collections.Counter((p.language, p.hand) for p in groups["B"].pages)
    out.append(f"  pages of language B by hand: {dict(hands)}")
    out.append(
        "  f109 and f110 (the innermost bifolium of quire T) are lost and not in ZL: f108 ~ f111 is the bifolium ZL numbers 6."
    )
    out.append(
        "  f116v has no paragraph text: leaf f116 is its recto. f115r has no hand in ZL: it is in 'B' and in quire T, not in 'B hand 3'."
    )
    unreadable = sum("?" in u for p in pages for t in p.tokens for u in t.units)
    out.append(
        f"  words kept as box.sources gives them without layers: units '?' in the text {unreadable} (a word with ? stays, ZL's [a:b] enters as its first)."
    )
    return "\n".join(out)


def describe_main(run: control.Control) -> str:
    out = ["", "(3) EVERY ROW: group | variable | lines | pairing: r, p, bifolia, quires"]
    for row in run.rows:
        if row.kind in ("manuscript", "beside"):
            v = row.values
            mark = "  <- decides" if row.kind == "manuscript" else ""
            out.append(
                f"  {row.name:78} r {v['r']:+.3f}  p {v['p']:.4f}  bifolia {v['bifolia']}  quires {v['quires']}{mark}"
            )
    return "\n".join(out)


def describe_quires(groups: dict[str, Group]) -> str:
    out = ["", "(3b) QUIRES 13 AND 20 APART (the repetition; the verdict stands on the main test)"]
    for quire in MAIN_QUIRES:
        group = groups[quire]
        out.append(
            f"  {group.name}: leaves dealt inside the quire; with {len(group.bifolia[quire])} bifolia there are {pairings(len(group.bifolia[quire]))} ways to pair the leaves"
        )
        for variable in SHOWN:
            for drop in (True, False):
                values = common.column(group.pages, variable, drop)
                cells = []
                for mode in ("leaf", "side", "face"):
                    found = stat(group, values, mode, "quire", quire, variable, drop)
                    cells.append(f"{mode} r {found.r:+.3f} p {found.p:.4f}")
                pearson, n = same_side_pearson(group.bifolia[quire], values)
                out.append(
                    f"    {variable:9} {'no first line' if drop else 'all lines    '}  "
                    + "  ".join(cells)
                    + f"  | Pearson of same side page pairs {pearson:+.3f} (n {n})"
                )
        out += leaf_table(group, quire)
    return "\n".join(out)


def stat(
    group: Group, values: common.Column, mode: str, *parts: object, covariate: common.Column | None = None
) -> common.Mirror:
    case = Case(group.bifolia, values, mode, group.min_bifolia, covariate=covariate)
    return common.mirror(blocks_of(case), streams.np_rng(SEED, "detail", group.name, mode, *parts), face=mode == "face")


def pairings(bifolia: int) -> int:
    return math.prod(range(1, 2 * bifolia, 2))


def same_side_pearson(pairs: list, values: common.Column) -> tuple[float, int]:
    """Pearson of (page, the page of the same side on the conjugate leaf): the statistic of the second reading."""
    xs, ys = [], []
    for first, second in pairs:
        for a, b in zip(common.leaf_sides(first, values), common.leaf_sides(second, values)):
            if math.isfinite(a) and math.isfinite(b):
                xs.append(a)
                ys.append(b)
    if len(xs) < 4:
        return math.nan, len(xs)

    return float(np.corrcoef(xs, ys)[0, 1]), len(xs)


def leaf_table(group: Group, quire: str) -> list[str]:
    columns = {v: common.column(group.pages, v, True) for v in ("i_mean", "ch_share", "e_mean", "k_share", "n_words")}
    uncertain = uncertain_share()
    out = [
        "    leaf by leaf (first lines of paragraphs left out; a leaf = the mean of its pages; bifolia from the outermost in):",
        f"    {'bif':4}{'leaf':7}{'pages':16}{'n_words':>8}{'i r':>7}{'i v':>7}{'i leaf':>8}{'ch r':>7}{'ch v':>7}{'ch leaf':>8}{'e leaf':>8}{'k leaf':>8}{'unc':>7}",
    ]
    for first, second in group.bifolia[quire]:
        for leaf in (first, second):
            i_r, i_v = common.leaf_sides(leaf, columns["i_mean"])
            ch_r, ch_v = common.leaf_sides(leaf, columns["ch_share"])
            cells = [
                common.leaf_value(leaf, columns[v]) for v in ("n_words", "i_mean", "ch_share", "e_mean", "k_share")
            ]
            out.append(
                f"    {leaf.sheet:4}{leaf.pages[0][:-1]:7}{' '.join(leaf.pages):16}{cells[0]:8.0f}{i_r:7.3f}{i_v:7.3f}{cells[1]:8.3f}"
                f"{ch_r:7.3f}{ch_v:7.3f}{cells[2]:8.3f}{cells[3]:8.3f}{cells[4]:8.3f}{common.leaf_value(leaf, uncertain):7.3f}"
            )
        a = [common.leaf_value(first, columns[v]) for v in ("i_mean", "ch_share")]
        b = [common.leaf_value(second, columns[v]) for v in ("i_mean", "ch_share")]
        out.append(
            f"    {'':27}bifolium mean: i {np.mean([a[0], b[0]]):.3f} (apart {abs(a[0] - b[0]):.3f}), ch {np.mean([a[1], b[1]]):.3f} (apart {abs(a[1] - b[1]):.3f})"
        )
    return out


def describe_density(groups: dict[str, Group], quire_of: dict[str, str]) -> str:
    out = [
        "",
        "(5) DENSITY: the mirror after a line on n_words is taken off the leaves inside the quire (first lines left out)",
    ]
    for key in ("B", "M", "T", "T cut"):
        group = groups[key]
        n_words = common.column(group.pages, "n_words", True)
        found = stat(group, n_words, "leaf", "n_words")
        out.append(f"  {group.name}: n_words itself r {found.r:+.3f} p {found.p:.4f} ({found.bifolia} bifolia)")
        for variable in FAMILIES.values():
            values = common.column(group.pages, variable, True)
            raw = stat(group, values, "leaf", "raw", variable)
            left = stat(group, values, "leaf", "residual", variable, covariate=n_words)
            r_leaf = leaf_correlation(group, values, n_words)
            r_page, p_page, n = page_link(group.pages, quire_of, values, n_words, None, (group.name, variable, "n"))
            out.append(
                f"    {variable:9} raw r {raw.r:+.3f} p {raw.p:.4f}; n_words taken off r {left.r:+.3f} p {left.p:.4f}; "
                f"with n_words inside the quire: leaves r {r_leaf:+.3f}, pages r {r_page:+.3f} (p {p_page:.4f}, n {n})"
            )
    return "\n".join(out)


def leaf_correlation(group: Group, values: common.Column, other: common.Column) -> float:
    """The correlation of two leaf quantities inside the quires (quire means taken off), no null."""
    both = common.quire_arrays(
        group.bifolia, lambda leaf: (common.leaf_value(leaf, values), common.leaf_value(leaf, other)), 0
    )
    xs, ys = [], []
    for block in both.values():
        kept = block[np.isfinite(block).all(axis=(1, 2))]
        if len(kept) >= max(group.min_bifolia, 2):
            flat = kept.reshape(-1, 2)
            xs.append(flat[:, 0] - flat[:, 0].mean())
            ys.append(flat[:, 1] - flat[:, 1].mean())
    if not xs:
        return math.nan

    return float(np.corrcoef(np.concatenate(xs), np.concatenate(ys))[0, 1])


def page_link(
    pages: list[common.PageText],
    quire_of: dict[str, str],
    x: common.Column,
    y: common.Column,
    covariate: common.Column | None,
    parts: tuple,
) -> tuple[float, float, int]:
    """The correlation of two page quantities inside the quires; with a covariate, a line on it taken off both first."""
    by_quire: dict[str, list[tuple[float, ...]]] = collections.defaultdict(list)
    for page in pages:
        cells = (x.get(page.name, math.nan), y.get(page.name, math.nan), covariate[page.name] if covariate else 0.0)
        if all(math.isfinite(c) for c in cells) and page.name in quire_of:
            by_quire[quire_of[page.name]].append(cells)

    found = []
    for rows in by_quire.values():
        block = np.array(rows)
        if len(block) < 4:
            continue

        a, b = block[:, 0], block[:, 1]
        if covariate:
            a, b = common.line_residual(a, block[:, 2]), common.line_residual(b, block[:, 2])
        found.append((a, b))
    return common.within_correlation(found, streams.np_rng(SEED, "link", *parts))


def describe_vocabulary(groups: dict[str, Group], quire_of: dict[str, str]) -> str:
    out = [
        "",
        "(6) VOCABULARY OR SETTING (first lines left out; pairs pooled over the leaf, a leaf needs 5 words of the pair)",
    ]
    for key in ("B", "M", "T"):
        group = groups[key]
        out.append(f"  {group.name}")
        for family, pairs in (("ch", common.CH_PAIRS), ("i", common.I_PAIRS)):
            for variable in [f"pair:{a}/{b}" for a, b in pairs] + [f"rest:{family}"]:
                counts = common.page_counts(group.pages, variable, True)
                case = Case(group.bifolia, {}, min_bifolia=group.min_bifolia, counts=counts)
                found = common.mirror(blocks_of(case), streams.np_rng(SEED, "pair", group.name, variable))
                total = sum(n for _, n in counts.values())
                out.append(
                    f"    {variable:22} r {found.r:+.3f} p {found.p:.4f}  bifolia {found.bifolia} in {found.quires} quires; tokens {total:.0f}"
                )
            setting, vocabulary = common.adjusted_columns(group.pages, quire_of, family, True)
            for name, values in (
                ("own excess inside skeletons", setting),
                ("skeletons' part (vocabulary)", vocabulary),
            ):
                found = stat(group, values, "leaf", "adjusted", family, name)
                out.append(
                    f"    {FAMILIES[family]:9} {name:30} r {found.r:+.3f} p {found.p:.4f}  bifolia {found.bifolia}"
                )
    return "\n".join(out)


def describe_link(groups: dict[str, Group], pages: list[common.PageText], quire_of: dict[str, str]) -> str:
    out = [
        "",
        "(7) LINK of i_mean and ch_share over pages inside a quire (two sided p; one of them dealt among the quire's pages)",
    ]
    elsewhere = [p for p in pages if p.language == "B" and quire_of.get(p.name) not in (None, *MAIN_QUIRES)]
    sets = [(groups[k].name, groups[k].pages) for k in ("M", "T", "T cut")]
    sets.insert(0, ("quires M and T", groups["M"].pages + groups["T"].pages))
    sets += [("B pages of the other quires", elsewhere), (groups["A"].name, groups["A"].pages)]
    for name, chosen in sets:
        for drop in (True, False):
            i_mean = common.column(chosen, "i_mean", drop)
            ch_share = common.column(chosen, "ch_share", drop)
            n_words = common.column(chosen, "n_words", drop)
            r, p, n = page_link(chosen, quire_of, i_mean, ch_share, None, (name, drop, "raw"))
            r_left, p_left, _ = page_link(chosen, quire_of, i_mean, ch_share, n_words, (name, drop, "partial"))
            out.append(
                f"  {name:44} {'no first line' if drop else 'all lines    '} r {r:+.3f} p {p:.4f} (n {n}); n_words taken off r {r_left:+.3f} p {p_left:.4f}"
            )
    return "\n".join(out)


def describe_reading(groups: dict[str, Group], pages: list[common.PageText], quire_of: dict[str, str]) -> str:
    uncertain = uncertain_share()
    out = [
        "",
        "(8) THE TRANSLITERATION",
        "  (a) a second independent transliteration of these pages: none in the repository (data/ holds ZL and files made of it;",
        "      box.sources reads ZL and his readings of f49v, f66r); quires M and T are ZL only, not read from the scan.",
        "  (b) the share of a page's paragraph words that ZL marks as an alternative [a:b] or with ?, from the raw file:",
    ]
    for key in ("B", "M", "T"):
        group = groups[key]
        found = stat(group, uncertain, "leaf", "uncertain")
        marked = [uncertain[p.name] for p in group.pages if p.name in uncertain]
        out.append(
            f"    {group.name}: mean share {np.mean(marked):.4f} (pages {len(marked)}, from {min(marked):.4f} to {max(marked):.4f}); mirror r {found.r:+.3f} p {found.p:.4f}"
        )
        for variable in FAMILIES.values():
            for drop in (True, False):
                values = common.column(group.pages, variable, drop)
                r, p, n = page_link(group.pages, quire_of, values, uncertain, None, (group.name, variable, drop, "unc"))
                out.append(
                    f"      (c) pages inside the quire, {variable:9} {'no first line' if drop else 'all lines    '} with the uncertain share: r {r:+.3f} p {p:.4f} (n {n})"
                )
    out.append(
        "      a lost thin stroke would give fewer `i` (r < 0 with i_mean) and `ch` for `sh` (r > 0 with ch_share) on the worse pages."
    )
    return "\n".join(out)


def uncertain_share() -> common.Column:
    """Page -> the share of its paragraph words with an alternative reading [a:b] or an unreadable sign ?, raw ZL."""
    marked: collections.Counter = collections.Counter()
    words: collections.Counter = collections.Counter()
    for raw in paths.ZL.read_text(encoding="latin-1").splitlines():
        locus = LOCUS.match(raw)
        if locus is None or PAGE_HEADER.match(raw) or locus.group(4) != "P":
            continue

        text = TAG.sub("", locus.group(6).replace("<->", "."))
        for word in WORD.findall(text):
            words[locus.group(1)] += 1
            marked[locus.group(1)] += "[" in word or "?" in word

    return {page: marked[page] / n for page, n in words.items()}


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="The bifolium mirror of i_mean and ch_share, registered with box.control."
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
