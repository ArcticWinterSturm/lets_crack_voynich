"""
Does another circular text of the book, put in the place of the wheel, give what f57v gives?

The measures by which the book is "a print of the wheel", run unchanged (scripts/analysis/kolo/ring_windows.py,
joints.py) with the ring replaced:

  windows  I327: the types of words a ring writes with one or two windows only over a border of two neighbouring
           items, against the same items in new orders (ring_windows.against_orders, all the text, 200 orders).
  borders  I327: how many times the text writes the borders of the ring (last sign of an item, first of the next)
           inside a word and as the seam of two words, against new orders (ring_windows.border_pairs, 1000 orders).
  joints   I344: the share of the pairs of signs inside the words of the text that stand inside an item of the
           ring (joints.text_of, pages, A, B together). A description in I344; here against the rings of (b).

Rings    f57v: rings 1, 3, 4 (box.wheel.windows.ring_items). (a) the circular texts of the other pages of ZL (loci
         C), the loci of a page in their order, cut into stretches of as many words as ring 1, 3 and 4 have items
         (51, 31, 36), every stretch read round as a ring; a word whose signs the wheel does not have is left out
         and the next taken. (b) stretches of the running text (his four pages and ZL, the order of ring_windows
         `all`) of the same numbers of items laid round. The ring's own words are words of the book in (a) and (b);
         nothing is merged that ring_windows does not merge (a bench as its bare gallows).
strange  2c: for f57v and every page of ZL (all its loci) the share of its types of words (at least two signs,
         canon units of box.sources) that stand nowhere else in the book; f57v also as his reading of rings 1, 3,
         4 (box.sources.wheel), and every circular locus apart. The types of the wheel the book does not have.
rows     do the other circular diagrams have anything like the row of single signs (ring 2)? Every locus of the
         circular pages: its words of one sign, the longest run of them and the repeated runs.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/foreign_circles.py measure --orders 200 --stretches 30
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/foreign_circles.py strange
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/foreign_circles.py rows
"""

from __future__ import annotations

import random
import argparse
import functools
import itertools
import collections
from dataclasses import dataclass

import numpy as np

from box import sources
from box.wheel import windows
from analysis.kolo import joints
from analysis.kolo import ring_windows

WHEEL_PAGE = "f57v"
RING_SIZES = {1: 51, 3: 31, 4: 36}
SEED = 24
BORDER_ORDERS = 1000
WHEEL_LOCI = {"f57v.2": 1, "f57v.3": 2, "f57v.4": 3, "f57v.5": 4}
CIRCULAR = "CR"
LEAST_RUN = 4

Signs = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    measure_command = commands.add_parser("measure")
    measure_command.add_argument("--orders", type=int, default=200)
    measure_command.add_argument("--stretches", type=int, default=30)
    commands.add_parser("strange")
    commands.add_parser("rows")
    args = parser.parse_args()
    print(sources.banner(sources.pages(reading="zl")))
    {"measure": measure, "strange": strange, "rows": rows}[args.command](args)


def measure(args: argparse.Namespace) -> None:
    window_args = argparse.Namespace(longest=windows.LONGEST, windows=2, orders=args.orders)
    types = ring_windows.vocabulary("all")
    words = [one.spellings[0] for one in ring_windows.running("all")]
    pairs = pair_counts(words)
    inner = inner_pairs()
    print(f"text: {len(words)} words, {len(types)} types; pairs inside words for joints: {sum(inner.values())}")
    print(
        "ring | items | signs | windows: types only over a border, new orders mean, z, orders at least as many | borders inside a word: times, z, orders at least | as a seam: times, z, orders at least | joints: share of pairs inside an item | first items"
    )
    rows_by_size: dict[int, dict[str, list[Row]]] = collections.defaultdict(lambda: collections.defaultdict(list))
    for ring, size in RING_SIZES.items():
        rings = {"f57v": [(f"f57v ring {ring}", windows.ring_items(ring))]}
        rings["(a) circles"] = foreign_rings(size)
        rings["(b) text"] = text_rings(size, args.stretches)
        for group, named in rings.items():
            for name, items in named:
                row = measure_ring(name, items, types, pairs, inner, window_args)
                rows_by_size[ring][group].append(row)
                print(row.line(), flush=True)
    print("\n== summary: where f57v stands among the rings of the same number of items")
    print(
        "ring | measure | f57v | (a) circles: n, median (range), share at least as high as f57v | (b) text: n, median (range), share at least as high"
    )
    for ring, groups in rows_by_size.items():
        wheel = groups["f57v"][0]
        for measure_name in Row.MEASURES:
            out = [f"ring {ring} | {measure_name:24s} | {getattr(wheel, measure_name):7.2f}"]
            for group in ("(a) circles", "(b) text"):
                values = [getattr(row, measure_name) for row in groups[group]]
                at_least = sum(value >= getattr(wheel, measure_name) for value in values)
                out.append(
                    f"{len(values):3d}, {np.median(values):7.2f} ({min(values):.2f} to {max(values):.2f}), {at_least}/{len(values)}"
                )
            print(" | ".join(out))


@dataclass
class Row:
    name: str
    items: list[Signs]
    windows_own: int
    windows_null: float
    windows_z: float
    windows_rank: int
    inside_own: int
    inside_z: float
    inside_rank: int
    seam_own: int
    seam_z: float
    seam_rank: int
    joints_share: float

    MEASURES = ("windows_z", "windows_own", "inside_z", "seam_z", "joints_share")

    def line(self) -> str:
        signs = sum(len(item) for item in self.items)
        first = " ".join("".join(item) for item in self.items[:6])
        return (
            f"{self.name:22s} | {len(self.items):3d} | {signs:4d} | {self.windows_own:4d}, {self.windows_null:6.1f}, z {self.windows_z:5.2f}, {self.windows_rank:3d}"
            f" | {self.inside_own:6d}, z {self.inside_z:5.2f}, {self.inside_rank:4d} | {self.seam_own:6d}, z {self.seam_z:5.2f}, {self.seam_rank:4d} | {self.joints_share:.3f} | {first}"
        )


def measure_ring(
    name: str,
    items: list[Signs],
    types: list,
    pairs: dict[str, collections.Counter],
    inner: collections.Counter,
    window_args: argparse.Namespace,
) -> Row:
    own, null = ring_windows.against_orders(items, types, window_args)
    rng = random.Random(SEED)
    orders = [rng.sample(items, len(items)) for _ in range(BORDER_ORDERS)]
    borders = {}
    for kind, counted in pairs.items():
        written = ring_windows.border_pairs(counted, items, 1)
        nulls = [ring_windows.border_pairs(counted, order, 1) for order in orders]
        borders[kind] = (written, z_of(written, nulls), sum(one >= written for one in nulls))
    inside_items = {pair for item in items for pair in itertools.pairwise(item)}
    share = sum(times for pair, times in inner.items() if pair in inside_items) / sum(inner.values())
    return Row(
        name,
        items,
        len(own),
        float(np.mean(null)),
        z_of(len(own), null),
        sum(one >= len(own) for one in null),
        *borders["inside"],
        *borders["seam"],
        share,
    )


def z_of(own: float, null: list[int]) -> float:
    return float((own - np.mean(null)) / (np.std(null) + 1e-9))


def pair_counts(words: list[Signs]) -> dict[str, collections.Counter]:
    return {
        "inside": collections.Counter(pair for word in words for pair in itertools.pairwise(word)),
        "seam": collections.Counter((first[-1], second[0]) for first, second in itertools.pairwise(words)),
    }


@functools.cache
def inner_pairs() -> collections.Counter:
    """The pairs of signs inside the words of joints' texts (pages, A, B), benches as their bare gallows like the rings."""
    out: collections.Counter = collections.Counter()
    for which in ("pages", "A", "B"):
        for line in joints.text_of(which):
            for word in line:
                bare = tuple(joints.BENCHED.get(sign, sign) for sign in word)
                out.update(itertools.pairwise(bare))
    return out


def foreign_rings(size: int) -> list[tuple[str, list[Signs]]]:
    """Every page's circular loci in order, cut into stretches of `size` words with spellings on the wheel."""
    out = []
    for page, words in circular_pages().items():
        for number, at in enumerate(range(0, len(words) - size + 1, size)):
            out.append((f"{page} #{number + 1}", list(words[at : at + size])))
    return out


@functools.cache
def circular_pages() -> dict[str, tuple[Signs, ...]]:
    out: dict[str, list[Signs]] = collections.defaultdict(list)
    for word in sources.words(reading="zl", kind="C"):
        if word.page == WHEEL_PAGE:
            continue

        spellings = ring_windows.spelled(word.variants)
        if spellings:
            out[word.page].append(spellings[0])
    return {page: tuple(words) for page, words in out.items()}


def text_rings(size: int, stretches: int) -> list[tuple[str, list[Signs]]]:
    rng = random.Random(SEED + size)
    row = ring_windows.running("all")
    out = []
    for number in range(stretches):
        start = rng.randrange(len(row))
        out.append((f"text {number + 1} @{start}", [row[(start + k) % len(row)].spellings[0] for k in range(size)]))
    return out


def strange(args: argparse.Namespace) -> None:
    book = book_types()
    print("2c: share of a page's types of words (at least two signs, canon units) that stand nowhere else in the book")
    shares = {}
    for page, types in book.items():
        elsewhere = other_types(book, page)
        shares[page] = (len(types - elsewhere), len(types))
    ranked = sorted(shares, key=lambda page: -shares[page][0] / shares[page][1])
    values = [unique / total for unique, total in shares.values()]
    print(
        f"pages {len(shares)}, median {np.median(values):.3f}, quartiles {np.percentile(values, 25):.3f} to {np.percentile(values, 75):.3f}"
    )
    print(
        f"f57v (ZL, all its loci): {describe_share(*shares[WHEEL_PAGE])}, place {ranked.index(WHEEL_PAGE) + 1} of {len(ranked)} from the most strange"
    )
    near = [page for page in shares if abs(shares[page][1] - shares[WHEEL_PAGE][1]) <= 30]
    near_values = [shares[page][0] / shares[page][1] for page in near]
    print(
        f"pages with {shares[WHEEL_PAGE][1] - 30} to {shares[WHEEL_PAGE][1] + 30} types: {len(near)}, median {np.median(near_values):.3f} ({min(near_values):.3f} to {max(near_values):.3f})"
    )
    print("the most strange pages: " + ", ".join(f"{page} {shares[page][0]}/{shares[page][1]}" for page in ranked[:12]))

    elsewhere = other_types(book, WHEEL_PAGE)
    print("\nf57v ring by ring, against the book without f57v")
    print("reading | ring | types | not in the book | share")
    for ring in (1, 2, 3, 4):
        zl = zl_wheel_types(ring)
        his = his_wheel_types(ring)
        for name, types in (("ZL", zl), ("his", his)):
            if not types:
                continue

            missing = sorted("".join(one) for one in types - elsewhere)
            print(
                f"{name:3s} | ring {ring} | {len(types):3d} | {len(missing):3d} | {len(missing) / len(types):.3f} | {' '.join(missing)}"
            )
    his_all = set().union(*(his_wheel_types(ring) for ring in (1, 3, 4)))
    zl_all = set().union(*(zl_wheel_types(ring) for ring in (1, 3, 4)))
    for name, types in (("his rings 1, 3, 4", his_all), ("ZL rings 1, 3, 4", zl_all)):
        print(f"{name}: {describe_share(len(types - elsewhere), len(types))}")
    print(f"types ZL has and his reading not: {' '.join(sorted(''.join(one) for one in zl_all - his_all))}")
    print(f"types his reading has and ZL not: {' '.join(sorted(''.join(one) for one in his_all - zl_all))}")

    print("\nevery circular locus of the other pages: types, not elsewhere in the book (outside its page), share")
    loci = circular_locus_types()
    locus_values = []
    for locus, types in sorted(loci.items(), key=lambda pair: (pair[0].split(".")[0], int(pair[0].split(".")[1]))):
        page = locus.split(".")[0]
        if page == WHEEL_PAGE or len(types) < 10:
            continue

        missing = types - other_types(book, page)
        locus_values.append(len(missing) / len(types))
        print(f"  {locus:10s} {len(types):3d} {len(missing):3d} {len(missing) / len(types):.3f}")
    wheel_rings = [len(his_wheel_types(ring) - elsewhere) / len(his_wheel_types(ring)) for ring in (1, 3, 4)]
    print(
        f"circular loci with at least 10 types: {len(locus_values)}, median {np.median(locus_values):.3f} ({min(locus_values):.3f} to {max(locus_values):.3f})"
    )
    print(
        "rings of f57v (his reading) 1 / 3 / 4: "
        + " / ".join(
            f"{value:.3f}, {sum(one >= value for one in locus_values)} of {len(locus_values)} loci at least as strange"
            for value in wheel_rings
        )
    )


def describe_share(unique: int, total: int) -> str:
    return f"{unique} of {total} types ({unique / total:.3f})"


@functools.cache
def book_types() -> dict[str, frozenset[Signs]]:
    out: dict[str, set[Signs]] = collections.defaultdict(set)
    for word in sources.words(reading="zl", kind="PLCR"):
        units = canon(word)
        if len(units) >= 2:
            out[word.page].add(units)
    return {page: frozenset(types) for page, types in out.items()}


def other_types(book: dict[str, frozenset[Signs]], page: str) -> set[Signs]:
    return set().union(*(types for name, types in book.items() if name != page))


def canon(word: sources.Word) -> Signs:
    return tuple(word.readings()[0]) if word.written else ()


def zl_wheel_types(ring: int) -> set[Signs]:
    locus = next(name for name, number in WHEEL_LOCI.items() if number == ring)
    return {
        units
        for word in sources.words(reading="zl", kind="C", page=WHEEL_PAGE)
        if word.locus == locus and len(units := canon(word)) >= 2
    }


def his_wheel_types(ring: int) -> set[Signs]:
    out = set()
    for item in sources.wheel.items(ring):
        units = tuple(unit[0][0] for unit in item.units)
        if len(units) >= 2 and all(sign.isascii() for sign in units):
            out.add(units)
    return out


@functools.cache
def circular_locus_types() -> dict[str, frozenset[Signs]]:
    out: dict[str, set[Signs]] = collections.defaultdict(set)
    for word in sources.words(reading="zl", kind="C"):
        units = canon(word)
        if len(units) >= 2:
            out[word.locus].add(units)
    return {locus: frozenset(types) for locus, types in out.items()}


def rows(args: argparse.Namespace) -> None:
    """Runs of words of one sign in the loci of every page that has a circular locus."""
    pages = {word.page for word in sources.words(reading="zl", kind="C")}
    loci: dict[str, list[str]] = collections.defaultdict(list)
    for word in sources.words(reading="zl", kind="PLCR"):
        if word.page in pages and word.written:
            loci[f"{word.locus} {word.kind}"].append("".join(canon(word)))
    print(
        f"pages with a circular locus: {len(pages)}; loci with a run of at least {LEAST_RUN} words of one sign, or of a repeated run"
    )
    print("locus kind | words | words of one sign | longest run of them | the runs | a run of 3 written twice or more")
    for name, words in sorted(loci.items()):
        single = [len(word) == 1 for word in words]
        runs, current = [], []
        for word, one in zip(words, single):
            if one:
                current.append(word)
                continue

            if current:
                runs.append(current)
            current = []
        if current:
            runs.append(current)
        longest = max((len(run) for run in runs), default=0)
        threes = collections.Counter(tuple(run[at : at + 3]) for run in runs for at in range(len(run) - 2))
        repeated = {three: times for three, times in threes.items() if times > 1}
        if longest < LEAST_RUN and not repeated:
            continue

        shown = " | ".join(" ".join(run) for run in runs if len(run) >= 3)
        print(
            f"{name:12s} | {len(words):3d} | {sum(single):3d} | {longest:3d} | {shown} | {' '.join(f'{' '.join(three)} x{times}' for three, times in repeated.items())}"
        )


if __name__ == "__main__":
    main()
