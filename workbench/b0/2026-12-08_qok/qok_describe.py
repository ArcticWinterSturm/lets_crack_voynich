"""
The tables of the description of `qok-` as one fixed place of the wheel, from the sums of qok_measure.py and from the
ways of the drawn wheel. No verdict and no reader.

Question, measure, nulls: qok_common and qok_measure. "x | m (n)" is the drawn wheel, the mean of the draws of a
null and how many of the draws the drawn wheel stands strictly above.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech:../workbench/b0/2026-12-08_qok ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_qok/qok_describe.py --sums results/2026-12-08_qok_fixed_place/sums.npz > results/2026-12-08_qok_fixed_place/describe_run.txt
"""

from __future__ import annotations

import argparse
import itertools
import collections
from pathlib import Path

import numpy as np

import skip_common
import qok_common as common
from box.wheel import two_discs

SHOWN_LEVELS = (0, 1, 2, 3, 5, 6)
SOURCE_LEVEL = 3
MASKED = ("e", "e", "o", "d", "y")
A_FAMILY = ("aiin", "ain", "al", "ar", "am", "air")
MASK_STEMS = ("qok", "qot", "ok", "ot", "ch", "sh", "lk", "ol", "che", "she", "d", "s", "l")
TOP_ENDS = 45


class Sums:
    def __init__(self, path: Path) -> None:
        self.store = np.load(path)
        self.stems = tuple(str(stem) for stem in self.store["stems"])

    def drawn(self, name: str) -> np.ndarray:
        return self.store[f"drawn/0/{name}"]

    def null(self, kind: str, name: str) -> np.ndarray:
        """[draw][...] the statistic of every draw of a null."""
        draws = sorted({int(key.split("/")[1]) for key in self.store.files if key.startswith(f"{kind}/")})
        return np.array([self.store[f"{kind}/{draw}/{name}"] for draw in draws])


def against(value: float, nulls: np.ndarray) -> str:
    return f"{np.mean(nulls):7.1f} ({skip_common.above(value, nulls):2d})"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sums", type=Path, required=True)
    args = parser.parse_args()

    sums = Sums(args.sums)
    frame = common.Frame(skip_common.layout())
    discs = two_discs.Discs.drawn()
    ways = common.ways_of(discs, frame.vocabulary)

    print_place(discs)
    print_coverage(sums, frame)
    print_stems(sums, frame, discs)
    for cut in ("qok", "qo"):
        print_ends(cut, ways, discs, frame)
    print_sources(ways, discs, frame)
    print_sequences(sums, frame)
    print_paths(sums, frame)
    print_path_shares(sums, frame)
    print_unique(sums, frame)
    print_masks(frame)


def print_place(discs: two_discs.Discs) -> None:
    print("== the fixed place: the spokes of qokar and the stems they give (slack 0.5)")
    standing = discs.standing(0, slack=common.SLACK)
    items = discs.items(two_discs.OUTER_RING)
    for place in range(two_discs.PLACES):
        for lying in standing.outer[place]:
            if "".join(items[lying.item]) != common.FIXED:
                continue
            stems = " ".join(f"{kind}={lying.piece(kind)}" for kind in common.STEM_KINDS)
            print(
                f"  place {place:2d} sign {discs.row[place]} q{place // two_discs.LETTERS + 1} "
                f"slid {lying.slid:+.1f}  under `{lying.signs[lying.under]}`  {stems}"
            )
    print()


def print_coverage(sums: Sums, frame: common.Frame) -> None:
    print("== 1. q-words with at least one turn of the inner disc that writes them from the spokes of qokar")
    print("   tokens (types); nulls: tokens, mean of the draws (how many of 20 the drawn wheel stands above)")
    drawn = sums.drawn("coverage")
    for unit, name in enumerate(frame.unit_names):
        for klass, cut in enumerate(common.CUTS):
            total = int(((frame.unit_of == unit) & (frame.klass == klass)).sum())
            print(f"\n  {name}: words on `{cut}-`{' (not on a longer cut)' if klass < 2 else ''}: {total} tokens")
            head = "".join(
                f"{kind:>16s}" for kind in ("inner matched", "inner slip", "inner ring", *skip_common.WHEEL_NULLS)
            )
            print(f"    {'level':30s} {'own cut':>10s} {'any cut':>10s} {'ring 3':>7s} {'ring 4':>7s} |{head}")
            for level in SHOWN_LEVELS:
                own = drawn[unit, level, klass, 0, klass]
                any_cut = drawn[unit, level, common.ANY, :, klass]
                nulls = "".join(
                    f"{against(any_cut[0, 0], sums.null(kind, 'coverage')[:, unit, level, common.ANY, 0, klass, 0]):>16s}"
                    for kind in (*common.INNER_NULLS, *skip_common.WHEEL_NULLS)
                )
                print(
                    f"    {common.LEVELS[level].name:30s} {own[0]:5d} ({own[1]:2d}) {any_cut[0, 0]:5d} ({any_cut[0, 1]:2d})"
                    f" {any_cut[1, 0]:7d} {any_cut[2, 0]:7d} |{nulls}"
                )
    print()


def print_stems(sums: Sums, frame: common.Frame, discs: two_discs.Discs) -> None:
    print("== 1b. the same test for every stem of ring 1: words that begin with the stem and are written with it")
    print("    from the item that gives it; hand 2 + hand 3 + tutorial; against ring 1 as drawn, rings 3 and 4 dealt")
    givers = stem_givers(discs)
    drawn = sums.drawn("stems").sum(axis=-1)
    nulls = {kind: sums.null(kind, "stems").sum(axis=-1) for kind in common.INNER_NULLS}
    shown = (3, common.WIDEST)
    head = "".join(
        f" | {common.LEVELS[level].name:>28s} {'share':>5s} {'inner matched':>13s} {'inner slip':>13s}"
        for level in shown
    )
    print(f"  {'stem':6s} {'begun':>6s}{head}  items of ring 1")
    for number, stem in enumerate(sums.stems):
        begun = int(common.begun(frame, stem).sum())
        row = ""
        for level in shown:
            value = drawn[number, level]
            row += f" | {value:28d} {value / begun:5.2f}"
            row += "".join(f" {against(value, nulls[kind][:, number, level]):>13s}" for kind in common.INNER_NULLS[:2])
        print(f"  {stem:6s} {begun:6d}{row}  {' '.join(sorted(givers[stem]))}")
    print()


def stem_givers(discs: two_discs.Discs) -> dict[str, set[str]]:
    standing = discs.standing(0, slack=common.SLACK)
    items = discs.items(two_discs.OUTER_RING)
    givers: dict[str, set[str]] = collections.defaultdict(set)
    for place in range(two_discs.PLACES):
        for item, stem, _, _ in common.stems_at(standing, place):
            givers[stem].add("".join(items[item]))
    return givers


def print_ends(cut: str, ways: dict[str, set[common.Way]], discs: two_discs.Discs, frame: common.Frame) -> None:
    print(f"== 1c. the ends of the words on `{cut}-`: end -> the item and the cut it comes from -> the turns")
    print("    tokens: tutorial / hand 2 / hand 3; the first level of qok_common.LEVELS that writes the end, and")
    print("    every item, kind of piece and turn at that level (o- = the `o` of the piece left out)")
    fixed = {n for n, item in enumerate(discs.items(two_discs.OUTER_RING)) if "".join(item) == common.FIXED}
    klass = common.CUTS.index(cut)
    counts: dict[str, np.ndarray] = {}
    for token, unit, mine in zip(frame.tokens, frame.unit_of, frame.klass):
        if mine == klass:
            end = token.readings[0][len(cut) :]
            counts.setdefault(end, np.zeros(len(frame.unit_names), dtype=int))[unit] += 1
    ordered = sorted(counts, key=lambda end: -counts[end].sum())
    missing = []
    for end in ordered:
        found = [way for way in ways.get(cut + end, ()) if way.outer in fixed and way.stem == cut]
        if not found:
            missing.append(end)
            continue
        if counts[end].sum() < 2 and ordered.index(end) >= TOP_ENDS:
            continue
        level = min(number for way in found for number in common.allowed(way))
        sources: dict[tuple, set[int]] = collections.defaultdict(set)
        for way in found:
            if common.LEVELS[level].allows(way):
                item = "".join(discs.items(way.ring)[way.inner])
                sources[item, way.ring, common.KINDS[way.kind], way.skip].add(way.turn)
        by_item: dict[tuple, list[str]] = collections.defaultdict(list)
        turns: dict[tuple, set[int]] = collections.defaultdict(set)
        for (item, ring, kind, skip), at in sorted(sources.items()):
            by_item[item, ring, skip].append(kind)
            turns[item, ring, skip] |= at
        tokens = "/".join(str(count) for count in counts[end])
        print(f"  -{end or '(nothing)':10s} {tokens:>11s}  level {level} `{common.LEVELS[level].name}`")
        for (item, ring, skip), kinds in by_item.items():
            at = ",".join(str(turn) for turn in sorted(turns[item, ring, skip]))
            print(f"      {item} r{ring}{' o-' if skip else ''}  [{' '.join(kinds)}]  turns {at}")
    written = sum(counts[end] for end in ordered if end not in missing)
    print(
        f"  written at some level: {written} tokens of {sum(counts.values())}, {len(ordered) - len(missing)} ends of {len(ordered)}"
    )
    print(f"  ends that come from nothing under the spokes of qokar at any turn and level ({len(missing)} ends):")
    for end in missing[:TOP_ENDS]:
        print(f"    -{end or '(nothing)':10s} {'/'.join(str(count) for count in counts[end]):>11s}")
    print()


def print_sources(ways: dict[str, set[common.Way]], discs: two_discs.Discs, frame: common.Frame) -> None:
    level = common.LEVELS[SOURCE_LEVEL]
    print(f"== 1d. the items of rings 3 and 4 the words on `qok-` are written from (cut `qok`, level `{level.name}`)")
    print("    words per unit (a word counts at every item that writes it) and the turns that bring the item there")
    fixed = {n for n, item in enumerate(discs.items(two_discs.OUTER_RING)) if "".join(item) == common.FIXED}
    words: dict[tuple[str, int], set[str]] = collections.defaultdict(set)
    turns: dict[tuple[str, int], set[int]] = collections.defaultdict(set)
    for word, found in ways.items():
        for way in found:
            if way.outer in fixed and way.stem == "qok" and level.allows(way):
                key = ("".join(discs.items(way.ring)[way.inner]), way.ring)
                words[key].add(word)
                turns[key].add(way.turn)
    counts = {key: frame.tokens_of(found) for key, found in words.items()}
    print(f"  {'item':12s} {' / '.join(frame.unit_names):>28s}  turns | words")
    for key in sorted(counts, key=lambda key: (-counts[key].sum(), key)):
        at = ",".join(str(turn) for turn in sorted(turns[key]))
        print(
            f"  {key[0]:9s} r{key[1]} {' / '.join(str(count) for count in counts[key]):>28s}  {at} | {' '.join(sorted(words[key]))}"
        )
    print()


def print_sequences(sums: Sums, frame: common.Frame) -> None:
    print(
        f"== 2a. q-words with 1 to {common.FEW} fixed turns that follow each other: the least distance of their turns"
    )
    print(f"    pairs per bin {common.BINS} places; `q places` = the q-words of a page dealt among their places (mean)")
    drawn = sums.drawn("sequences")
    nulls = {kind: sums.null(kind, "sequences") for kind in ("q places", *common.INNER_NULLS[:2])}
    for unit, name in enumerate(frame.unit_names):
        for level in SHOWN_LEVELS:
            for c, context in enumerate(common.CONTEXTS):
                for d, which in enumerate(("all pairs", "two different words")):
                    here = drawn[unit, level, c, d]
                    if here.sum() == 0:
                        continue
                    row = " ".join(f"{count:4d}" for count in here)
                    close = here[:2].sum() / here.sum()
                    text = f"  {name:9s} {common.LEVELS[level].name:30s} {context:9s} {which:19s} {row}  held or within 2: {close:.2f}"
                    for kind, found in nulls.items():
                        mine = found[:, unit, level, c, d]
                        shares = mine[:, :2].sum(axis=1) / np.maximum(mine.sum(axis=1), 1)
                        text += f" | {kind} {shares.mean():.2f} ({skip_common.above(close, shares):2d}), pairs {mine.sum(axis=1).mean():.0f}"
                    print(text)
    print()


def print_paths(sums: Sums, frame: common.Frame) -> None:
    print("== 2b. the turn of the inner disc as a path: words on the best path of a line / a paragraph when the disc")
    print("    moves by at most `step` places between two words; any stem of ring 1 on the spoke of the piece")
    print("    share of all words of the unit; nulls: mean share (how many of 20 the drawn wheel stands above)")
    drawn = sums.drawn("paths")
    kinds = ("order", "page", "matched", "slip", "ring")
    nulls = {kind: sums.null(kind, "paths") for kind in kinds}
    for unit, name in enumerate(frame.unit_names):
        total = int((frame.unit_of == unit).sum())
        for c, context in enumerate(common.CONTEXTS):
            print(f"\n  {name}, {context} ({total} words)")
            print(
                f"    {'level':30s} {'step':>5s} {'words':>6s} {'share':>6s} "
                + "".join(f"{kind:>14s}" for kind in kinds)
            )
            for level in SHOWN_LEVELS:
                for s, step in enumerate(common.STEPS):
                    value = drawn[unit, level, c, s]
                    row = "".join(
                        f"  {nulls[kind][:, unit, level, c, s].mean() / total:6.3f} ({skip_common.above(value, nulls[kind][:, unit, level, c, s]):2d})"
                        for kind in kinds
                    )
                    label = "free" if step == common.FREE else str(step)
                    print(f"    {common.LEVELS[level].name:30s} {label:>5s} {value:6d} {value / total:6.3f} {row}")
    print()


def print_path_shares(sums: Sums, frame: common.Frame) -> None:
    print("== 2c. the same paths as a share of the words that have a turn at all (step free), so that a wheel is not")
    print("    ahead only because it has more stems; nulls of the wheel: mean share (drawn above how many of 20)")
    drawn = sums.drawn("paths")
    kinds = ("order", "page", "matched", "slip", "ring")
    nulls = {kind: sums.null(kind, "paths") for kind in kinds}
    free = common.STEPS.index(common.FREE)
    for unit, name in enumerate(frame.unit_names):
        for c, context in enumerate(common.CONTEXTS):
            print(f"\n  {name}, {context}")
            print(f"    {'level':30s} {'step':>5s} {'share':>6s} " + "".join(f"{kind:>14s}" for kind in kinds))
            for level in SHOWN_LEVELS:
                for s, step in enumerate(common.STEPS[:-1]):
                    value = drawn[unit, level, c, s] / drawn[unit, level, c, free]
                    row = ""
                    for kind in kinds:
                        found = nulls[kind][:, unit, level, c]
                        shares = found[:, s] / found[:, free]
                        row += f"  {shares.mean():6.3f} ({skip_common.above(value, shares):2d})"
                    print(f"    {common.LEVELS[level].name:30s} {step:5d} {value:6.3f} {row}")
    print()


def print_masks(frame: common.Frame) -> None:
    """A count for the hypothesis of the README, with no null: it describes the ends, it tests nothing."""
    kept = {
        "".join(sign for sign, keep in zip(MASKED, mask) if keep)
        for mask in itertools.product((False, True), repeat=len(MASKED))
        if mask[-1]
    }
    print("== 5. a count for the hypothesis of the break (no null): the end of a word after its stem as the signs")
    print(
        f"    `{' '.join(MASKED)}` of oteeody with some left out and the `y` kept ({len(kept)} forms), or one sign of the"
    )
    print(f"    family of `a` ({' '.join(A_FAMILY)}); words of hand 2 + hand 3 + tutorial that begin with the stem")
    print(
        f"  {'stem':6s} {'begun':>6s} {'masked eeody':>13s} {'family of a':>12s} {'both':>6s} {'share':>6s}  the commonest other ends"
    )
    for stem in MASK_STEMS:
        ends = collections.Counter(
            token.readings[0][len(stem) :]
            for token in frame.tokens
            if token.readings[0].startswith(stem) and len(token.readings[0]) > len(stem)
        )
        if stem == "qo":
            ends = collections.Counter({end: count for end, count in ends.items() if not end.startswith("k")})
        begun = sum(ends.values())
        masked = sum(count for end, count in ends.items() if end in kept)
        family = sum(count for end, count in ends.items() if end in A_FAMILY)
        other = " ".join(
            f"-{end} {count}" for end, count in ends.most_common() if end not in kept and end not in A_FAMILY
        )
        print(
            f"  {stem:6s} {begun:6d} {masked:13d} {family:12d} {masked + family:6d} {(masked + family) / begun:6.2f}  {other[:110]}"
        )
    print()


def print_unique(sums: Sums, frame: common.Frame) -> None:
    print("== 3. does a reader who knows the rule get the turn back from the word?")
    print("    fixed: q-words with a fixed turn, of them with one turn only; any: words with a turn by any stem,")
    print("    with one turn, with one pair of turn and letter (the sign of the row on the spoke)")
    drawn = sums.drawn("unique")
    matched = sums.null("inner matched", "unique")
    for unit, name in enumerate(frame.unit_names):
        for level in SHOWN_LEVELS:
            has, one, any_has, any_one, any_pair = drawn[unit, level]
            null = matched[:, unit, level].mean(axis=0)
            print(
                f"  {name:9s} {common.LEVELS[level].name:30s} fixed {has:4d}, one turn {one:4d}"
                f" (inner matched {null[0]:6.1f}, {null[1]:5.1f}) | any {any_has:5d}, one turn {any_one:4d},"
                f" one turn and letter {any_pair:4d} (inner matched {null[2]:7.1f}, {null[3]:6.1f}, {null[4]:6.1f})"
            )
    print()


if __name__ == "__main__":
    main()
