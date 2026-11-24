"""
Does a final y jump over the space onto the next word when that word begins with a high sign?

Signs, words and the wheel as joint_spaces.py; high signs k t p f ch sh (benches read as their bare gallows); a word
of the book is a type written at least twice.

rests    (1) the words on a high sign after a word on -y, against the rest of a word on y + high sign without its y
         (ykeody -> keody), against words on a high sign after a word not on -y: the commonest forms, the distance
         of the shares (half the sum of the differences). (2) the first sign cut off: how often is the rest a word
         of the book, by first sign before a high sign (y, o, d, l, s, q ...), and how near the rests after y are
         to the rests after each other first sign. Then the end of the word before
         against the start of the next: for next words on y + high sign, on a bare high sign and on anything else,
         the last sign of the word before, and how often the word before with a y added is a commoner word of the
         book than itself (a y missing at its end).
lines    (3) the last word of a line on -y and the first word of the next line on y: the shares, and whether a line
         that begins with y follows a line whose last word lacks its y more often than other lines do.
plant    (4) pieces with a space after a finished item (l left out as in l_joints.py), and a final y moved onto
         the next word on a high sign with the manuscript's share: the pair rule must miss y|k, and the table of (2)
         must turn like the manuscript's.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/y_joints.py rests
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/y_joints.py lines
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/y_joints.py plant
"""

from __future__ import annotations

import sys
import random
import argparse
import itertools
import collections
from pathlib import Path

from box import sources

sys.path.insert(0, str(Path(__file__).parent))

import l_joints
import spaces_rule
import joint_spaces

SEED = 24
HIGH = ("k", "t", "p", "f", "ch", "sh")
LEAST_COUNT = 2
SHOWN = 12
L_LEFT_OUT = 0.348

Signs = tuple[str, ...]
Pages = dict[str, list[spaces_rule.TextLine]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("rests", "lines", "plant"))
    args = parser.parse_args()
    print(sources.banner(sources.pages(reading="zl")))
    {"rests": rests, "lines": lines, "plant": plant}[args.command]()


def rests() -> None:
    pages = joint_spaces.text_pages()
    print_rests(pages, "manuscript")
    print_turn(pages, "manuscript")


def print_rests(pages: Pages, name: str) -> None:
    counts = l_joints.word_counts(pages)
    words = {word for word, times in counts.items() if times >= LEAST_COUNT}
    after_y: collections.Counter = collections.Counter()
    after_other: collections.Counter = collections.Counter()
    stripped: collections.Counter = collections.Counter()
    for word_before, word in neighbours(pages):
        if word[0] in HIGH:
            (after_y if word_before[-1] == "y" else after_other)[word] += 1
    for word, times in counts.items():
        if len(word) > 2 and word[0] == "y" and word[1] in HIGH:
            stripped[word[1:]] += times
    print(
        f"\n== {name}: (1) words on a high sign after -y, rests of y + high sign without y, words on a high sign after another end"
    )
    for label, table in (("after -y", after_y), ("y cut off", stripped), ("after another end", after_other)):
        total = sum(table.values())
        print(
            f"  {label:18s} {total:5d}: "
            + " ".join(f"{''.join(word)} {times / total:.3f}" for word, times in table.most_common(SHOWN))
        )
    print(
        f"  distance: after -y vs y cut off {distance(after_y, stripped):.3f}; after another end vs y cut off {distance(after_other, stripped):.3f}; after -y vs after another end {distance(after_y, after_other):.3f}"
    )

    print("\n  (2) the first sign cut off a word on that sign + a high sign: the rest a word of the book (tokens)")
    firsts: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    for word, times in counts.items():
        if len(word) > 2 and word[1] in HIGH:
            firsts[word[0]][0] += times
            firsts[word[0]][1] += times * (word[1:] in words)
    for sign, (total, rest) in sorted(firsts.items(), key=lambda pair: -pair[1][0])[:10]:
        print(f"    {sign:3s} {total:6d} {rest / total:.3f}")
    rests_by_first: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for word, times in counts.items():
        if len(word) > 2 and word[1] in HIGH:
            rests_by_first[word[0]][word[1:]] += times
    shown = [sign for sign, _ in sorted(firsts.items(), key=lambda pair: -pair[1][0])[:6] if sign != "y"]
    print(
        "  the rests after y against the rests after another first sign (distance): "
        + ", ".join(f"{sign} {distance(rests_by_first['y'], rests_by_first[sign]):.3f}" for sign in shown)
    )
    print(
        "  the rests after o against the rests after the others: "
        + ", ".join(
            f"{sign} {distance(rests_by_first['o'], rests_by_first[sign]):.3f}" for sign in shown if sign != "o"
        )
    )


def print_turn(pages: Pages, name: str) -> None:
    counts = l_joints.word_counts(pages)
    lasts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    missing: collections.Counter = collections.Counter()
    for word_before, word in neighbours(pages):
        kind = (
            "y + high sign"
            if len(word) > 1 and word[0] == "y" and word[1] in HIGH
            else "bare high sign" if word[0] in HIGH else "other"
        )
        lasts[kind][word_before[-1]] += 1
        with_y = (*word_before, "y")
        missing[kind] += word_before[-1] != "y" and counts[with_y] > counts[word_before]
    print(f"\n== {name}: the end of the word before against the start of the next")
    print("  next word | words | last sign of the word before (shares) | the word before + y is a commoner word")
    for kind in ("y + high sign", "bare high sign", "other"):
        total = sum(lasts[kind].values())
        print(
            f"  {kind:15s} | {total:6d} | "
            + " ".join(f"{sign} {times / total:.3f}" for sign, times in lasts[kind].most_common(8))
            + f" | {missing[kind] / total:.3f}"
        )


def neighbours(pages: Pages) -> list[tuple[Signs, Signs]]:
    return [
        (first, second)
        for line in joint_spaces.all_lines(pages)
        for first, second in zip(joint_spaces.words_of(line), joint_spaces.words_of(line)[1:])
    ]


def distance(first: collections.Counter, second: collections.Counter) -> float:
    n, m = sum(first.values()), sum(second.values())
    return 0.5 * sum(abs(first[word] / n - second[word] / m) for word in set(first) | set(second))


def lines() -> None:
    pages = joint_spaces.text_pages()
    print_lines(pages, "manuscript")


def print_lines(pages: Pages, name: str) -> None:
    """Whole lines (a line cut at a drawing put together again by its locus), line after line on a page."""
    ends = starts = total = 0
    end_by_start: dict[bool, list[int]] = {True: [0, 0], False: [0, 0]}
    first_y_high = first_y = 0
    inner_y = inner_total = inner_end_y = 0
    for page_lines in pages.values():
        whole = joined_lines(page_lines)
        for number, line in enumerate(whole):
            total += 1
            ends += line[-1][-1] == "y"
            starts += line[0][0] == "y"
            first_y += line[0][0] == "y"
            first_y_high += len(line[0]) > 1 and line[0][0] == "y" and line[0][1] in HIGH
            inner_total += max(0, len(line) - 2)
            inner_y += sum(word[0] == "y" for word in line[1:-1])
            inner_end_y += sum(word[-1] == "y" for word in line[1:-1])
            if number:
                before = whole[number - 1]
                pair = end_by_start[line[0][0] == "y"]
                pair[0] += 1
                pair[1] += before[-1][-1] == "y"
    print(f"\n== {name}: {total} lines")
    print(
        f"  first word of a line on y {first_y / total:.3f} (on y + high sign {first_y_high / total:.3f}); a word inside a line on y {inner_y / max(inner_total, 1):.3f}"
    )
    print(
        f"  last word of a line on -y {ends / total:.3f}; a word inside a line on -y {inner_end_y / max(inner_total, 1):.3f}"
    )
    for begins, (count, ending) in end_by_start.items():
        print(
            f"  the next line begins {'with y' if begins else 'otherwise'}: {count} lines, the line before ends on -y {ending / max(count, 1):.3f}"
        )


def joined_lines(page_lines: list[spaces_rule.TextLine]) -> list[list[Signs]]:
    out: list[list[Signs]] = []
    locus = None
    for line in page_lines:
        if line.locus == locus:
            out[-1].extend(joint_spaces.words_of(line))
        else:
            out.append(list(joint_spaces.words_of(line)))
        locus = line.locus
    return out


def plant() -> None:
    pages = joint_spaces.text_pages()
    share = y_share(pages)
    print(
        f"manuscript: of the places where a word on -y meets a word on a high sign or a word begins with y + high sign, the y stands on the next word in {share:.3f}"
    )
    items = joint_spaces.wheel_items()
    chain, starts = joint_spaces.piece_chain(pages, joint_spaces.runs_of(items))
    lengths = [len(line.stream) for line in joint_spaces.all_lines(pages)]
    finished = joint_spaces.item_ends(items)
    texts = {"manuscript": pages}
    for name, moved in (("plant, l left out, no y moved", 0.0), (f"plant, l left out, y moved in {share:.2f}", share)):
        texts[name] = moved_y(l_joints.planted(chain, starts, lengths, finished, L_LEFT_OUT), moved)
    print(
        "text | gaps | spaces | precision | recall | words whole | - || missed y|k, y|t, y|ch; the pair rule's commonest mistakes"
    )
    for name, some in texts.items():
        score = spaces_rule.Score()
        shapes: collections.Counter = collections.Counter()
        for train, test in spaces_rule.halves_of_pages(some):
            table = spaces_rule.learn(train)
            for line in test:
                cut = spaces_rule.predict(table, line.stream, 1)
                score.add(line, cut)
                for at, (truth, put) in enumerate(zip(line.spaces, cut)):
                    if truth != put:
                        shapes[("extra" if put else "missed", line.stream[at], line.stream[at + 1])] += 1
        print(
            f"{name:40s} | {score.describe()} || {shapes[('missed', 'y', 'k')]}, {shapes[('missed', 'y', 't')]}, {shapes[('missed', 'y', 'ch')]}"
        )
        print("   " + ", ".join(f"{kind} {a}|{b} {times}" for (kind, a, b), times in shapes.most_common(10)))
        if name != "manuscript":
            print_turn(some, name)
            print_rests(some, name)


def y_share(pages: Pages) -> float:
    moved = stayed = 0
    for word_before, word in neighbours(pages):
        if len(word) > 1 and word[0] == "y" and word[1] in HIGH:
            moved += 1
        elif word_before[-1] == "y" and word[0] in HIGH:
            stayed += 1
    return moved / (moved + stayed)


def moved_y(pages: Pages, share: float) -> Pages:
    """Every word on -y before a word on a high sign gives its y to that word with the given chance."""
    rng = random.Random(SEED)
    out: Pages = {}
    for name, page_lines in pages.items():
        out[name] = []
        for line in page_lines:
            words = [list(word) for word in joint_spaces.words_of(line)]
            for first, second in itertools.pairwise(words):
                if len(first) > 1 and first[-1] == "y" and second[0] in HIGH and rng.random() < share:
                    first.pop()
                    second.insert(0, "y")
            signs = [tuple(word) for word in words]
            out[name].append(spaces_rule.TextLine.of(line.locus, signs, [False] * len(signs)))
    return out


if __name__ == "__main__":
    main()
