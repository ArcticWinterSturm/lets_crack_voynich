"""
The table and the steps of the reading 'pravidla', applied as written.

Step of the proposal: for every group of two or three marks count the signs that are o, r or s; vs and ar
are two groups. A group reads when it holds exactly one. Groups come from pack.json by rule (marks.py), not
from the proposal's list; the leaf groups are the signs of one column word.

Parts: ring 1 (built on), ring 3 and the leaf (unseen, named by the proposal), and parts of my own: the same
rings under other word breaks, ring 4, and every run of two or three single signs elsewhere in the book.
Null: the same signs dealt anew among the same group places, 20 000 deals; "distinct" deals again until no
group holds one sign twice (only where the real groups hold none twice and are at most 30).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import sys
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))

from marks import HUB
from marks import PACK
from marks import Group
from marks import shown
from marks import counted
from marks import members
from book import read_loci
from marks import VOWEL_LIKE
from marks import dealt_share
from marks import exactly_one
from marks import mark_groups
from marks import all_distinct
from marks import exact_share
from book import single_sign_runs

DEALS = 20000
RING_LOCI = {"f57v.2": "ring 1", "f57v.4": "ring 3"}


def main() -> None:
    rng = random.Random(1)
    ring1 = counted(mark_groups(PACK["ring1"]))
    ring3 = counted(mark_groups(PACK["ring3"]))

    print("PART BUILT ON")
    report("ring 1", ring1, rng)

    print("\nUNSEEN PARTS NAMED BY THE PROPOSAL")
    report("ring 3", ring3, rng)
    report("rings 1 and 3", ring1 + ring3, rng)
    joined = [g for ring in ("ring1", "ring3") for g in mark_groups(PACK[ring], joined=True) if len(g) >= 2]
    report("rings 1 and 3, vs ar as one group of four", joined, rng)
    report("leaf, project reading", leaf_groups(PACK["leaf_project"]), rng)
    report("leaf, first six blocks as RemoteFox reads them", leaf_groups(PACK["leaf_remotefox"]), rng)

    print("\nPARTS OF MY OWN CHOICE")
    print("(a) the same two rings with the word breaks drawn otherwise")
    both = ring1 + ring3
    report("each different group once", different(both), rng)
    report("the groups that hold no v (v is not written in the text of the book)", [g for g in both if "v" not in g], rng)
    report("project reading before 8 Oct (sa and the marks l y where saly is read now)", both + [["l", "y"]], rng)
    report("rings read as the loop of known fact 4 (the v that ends ring 3 with the v that begins ring 1)", both + [["v", "v"]], rng)
    report("both of the last two", both + [["l", "y"], ["v", "v"]], rng)
    for comma_breaks in (True, False):
        breaks = "every space a break" if comma_breaks else "only the sure space a break"
        report(f"rings 1 and 3 as the transcription ZL stands, {breaks}", transcription_groups(comma_breaks), rng)

    print("\n(b) ring 4 of the same wheel")
    ring4_report(rng)

    print("\n(c) runs of two or three single signs elsewhere in the book")
    for comma_breaks in (False, True):
        book_report(comma_breaks, rng)


def report(name: str, groups: list[Group], rng: random.Random) -> None:
    one = exactly_one(groups, HUB)
    more = sum(members(g, HUB) >= 2 for g in groups)
    none = [" ".join(g) for g in groups if members(g, HUB) == 0]
    print(f"  {name}: {len(groups)} groups, {sum(len(g) for g in groups)} signs")
    if len(groups) <= 30:
        print("    " + " | ".join(f"{' '.join(g)}: {' '.join(s for s in g if s in HUB) or 'none'}" for g in groups))

    free = dealt_share(groups, HUB, DEALS, rng)
    distinct = "not run"
    if all_distinct(groups) and len(groups) <= 30:
        distinct = f"{dealt_share(groups, HUB, DEALS, rng, distinct=True):.4f}"

    print(f"    o / r / s: exactly one in {one} of {len(groups)}, two or more in {more}, none in {len(none)}{' (' + ', '.join(none) + ')' if 0 < len(none) <= 8 else ''}; dealt anew as many in {free:.4f}{exact(groups, HUB)}; dealt with no sign twice in a group: {distinct}")
    print(f"    o / a / y: exactly one in {exactly_one(groups, VOWEL_LIKE)} of {len(groups)}; dealt anew as many in {dealt_share(groups, VOWEL_LIKE, DEALS, rng):.4f}{exact(groups, VOWEL_LIKE)}")


def exact(groups: list[Group], hub: frozenset[str]) -> str:
    share = exact_share(groups, hub)
    return "" if share is None else f" (exactly {share:.4f})"


def leaf_groups(blocks: list[dict]) -> list[Group]:
    groups = [[line["sign"] for line in block["lines"]] for block in blocks]
    return [g for g in groups if len(g) >= 2]


def different(groups: list[Group]) -> list[Group]:
    seen: list[Group] = []
    for group in groups:
        if group not in seen:
            seen.append(group)

    return seen


def transcription_groups(comma_breaks: bool) -> list[Group]:
    """Runs of two or three single signs in the two text rings as the transcription itself breaks them."""
    groups = []
    for locus in read_loci(comma_breaks=comma_breaks):
        if locus.name in RING_LOCI:
            groups += counted(single_sign_runs(locus.items))

    return groups


def ring4_report(rng: random.Random) -> None:
    runs = mark_groups(PACK["ring4"], joined=True)
    print(f"  runs of marks between words: {shown(runs)}")
    print(f"  sizes {[len(run) for run in runs]}; of two or three signs: {shown(counted(runs)) or 'none'}")
    pairs = [[a, b] for run in runs for a, b in zip(run, run[1:])]
    print("  neighbouring marks inside those runs, taken two by two (my cut, not the proposal's):")
    report("ring 4 neighbours, r? not counted as the hook", pairs, rng)
    report("ring 4 neighbours, r? counted as r", [["r" if s == "r?" else s for s in pair] for pair in pairs], rng)


def book_report(comma_breaks: bool, rng: random.Random) -> None:
    breaks = "dot and comma are breaks" if comma_breaks else "only the sure space (dot) is a break"
    found: list[tuple[str, str, Group]] = []
    for locus in read_loci(comma_breaks=comma_breaks):
        if locus.page == "f57v" or not any(len(item) >= 2 for item in locus.items):
            continue

        for run in single_sign_runs(locus.items):
            if 2 <= len(run) <= 3 and "?" not in run:
                found.append((locus.name, locus.kind, run))

    groups = [run for _, _, run in found]
    kinds = Counter(kind[0] for _, kind, _ in found)
    print(f"  {breaks}: {len(groups)} runs in lines that also hold a word, outside f57v; by kind of locus {dict(kinds)}")
    print("    " + "; ".join(f"{name} {' '.join(run)}" for name, _, run in found[:70]) + (" ..." if len(found) > 70 else ""))
    report("book runs", groups, rng)
    print(f"    commonest signs in them: {Counter(s for g in groups for s in g).most_common(12)}")


if __name__ == "__main__":
    main()
