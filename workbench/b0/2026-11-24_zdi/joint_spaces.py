"""
Is a joint (the border of two pieces of the wheel inside a word) the same thing as a space, once written and once
not? And is the space put after a finished item rather than after a mark?

Signs    joints.signs_of with a bench read as its bare gallows (what is merged); the wheel: rings 1 to 4 of
         box.wheel.windows. A pair of neighbouring signs is an item pair when some item has it inside, a joint
         when it stands inside a word and no item has it (I344).
Words    `pages`, `A`, `B` of box.language.bench_seam (his four pages and ZL), every line cut at a drawing (/); the four
         pages are left out of `A` and `B` (bench_seam gives them there too, in ZL).
pairs    per pair of signs: times inside a word, times over a space, item pair or joint, the mistakes of the pair rule
         of spaces_rule.py (learnt on one half of the pages, measured on the other). Then the table of what follows a
         sign at joints against at seams (the last sign of a word, the first of the next; I90): the distance of the
         two (half the sum of the differences of the shares, weighted by the sign's joints), against seams of the
         words of each line in a new order (null 1), against joints of a wheel with the signs of every item in a
         new order (null 2: it changes which pairs an item has) and of a wheel of words of the text (null 3, see
         ends). The `matched` wheel of box.wheel.dealt_items is no null here: it moves whole items to places of
         their length, so the pairs inside items and every cut stay the same (`matched`, `matched --dealt`).
ends     the line poured into its stream without spaces is cut into the fewest pieces of the wheel (the rule of
         windows.fewest over the whole stream); a sign l, r, s is the end of a longer piece, a piece of one sign, or
         inside a piece. Rules that put a space: at every border of pieces; after a piece that is the end of an item of
         two signs or more (a finished item); the same also after a mark. Against the pair rule from the signs alone.
         The space after l al r s ar: bits a gap on held-out pages (add 0.5) given the sign, the sign and the next,
         and those with the kind of piece; the same with the wheel of null 2 and of null 3 (every item of two signs
         or more replaced by a word of the text of as many signs, drawn by its count: items that end as words end).
show     f66r lines 5 to 7 (f66r.54 to .56) as a stream of pieces: | a border of pieces with a space, . a border
         without one, _ a space inside a piece; and the mistakes of the pair rule (+ a space it adds, - one it misses).
plant    a text written as a stream of pieces (the pieces of the manuscript's cut and their order as a chain of
         pairs), a space put after every finished item: the pair rule must give back about what it gives on the
         manuscript; Latin in its words (spaces_rule) is the other side.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/joint_spaces.py pairs
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/joint_spaces.py ends
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/joint_spaces.py show
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/joint_spaces.py plant
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/joint_spaces.py matched; ... matched --dealt
"""

from __future__ import annotations

import sys
import math
import hashlib
import random
import argparse
import functools
import itertools
import collections
from pathlib import Path

import numpy as np

from box import sources
from box.wheel import windows
from analysis.kolo import joints
from box.language import bench_seam

sys.path.insert(0, str(Path(__file__).parent))

import spaces_rule

SEED = 24
FAKE_WHEELS = 20
SHOWN_PAIRS = 40
END_SIGNS = ("l", "r", "s")
SHOW_LOCI = ("f66r.54", "f66r.55", "f66r.56")
PLANT_WORDS = 35000
WORD_WHEELS = 20

Sign = str
Signs = tuple[Sign, ...]
TextLine = spaces_rule.TextLine


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("pairs", "ends", "show", "plant", "matched"))
    parser.add_argument("--dealt", action="store_true")
    args = parser.parse_args()
    if args.command == "matched":
        matched(args.dealt)
        return

    print(sources.banner(sources.pages(reading="zl")))
    {"pairs": pairs, "ends": ends, "show": show, "plant": plant}[args.command]()


def pairs() -> None:
    pages = text_pages()
    items = wheel_items()
    inside = item_pairs(items)
    counts = gap_counts(pages)
    errors = rule_errors(pages)
    in_word, over = counts
    print(
        f"gaps inside words {sum(in_word.values())}, over a space {sum(over.values())}; item pairs (rings 1 to 4) {len(inside)}"
    )
    print(
        "\npair | inside a word | over a space | share over a space | item pair or joint | pair rule: extra spaces / missed spaces"
    )
    for pair in sorted(set(in_word) | set(over), key=lambda pair: -(in_word[pair] + over[pair]))[:SHOWN_PAIRS]:
        kind = "item" if pair in inside else "JOINT"
        total = in_word[pair] + over[pair]
        print(
            f"  {pair[0]:>3}|{pair[1]:<3} | {in_word[pair]:5d} | {over[pair]:5d} | {over[pair] / total:.2f} | {kind:5s} | {errors['extra'][pair]:4d} / {errors['missed'][pair]:4d}"
        )

    print(
        "\nby kind of gap inside a word: gaps | share of their pair's gaps over a space | extra spaces of the pair rule (rate)"
    )
    for name, test in (("item pair", lambda pair: pair in inside), ("joint", lambda pair: pair not in inside)):
        gaps = sum(times for pair, times in in_word.items() if test(pair))
        spaced = sum(over[pair] for pair in in_word if test(pair))
        extra = sum(errors["extra"][pair] for pair in in_word if test(pair))
        print(f"  {name:9s} | {gaps:6d} | {spaced / (spaced + gaps):.3f} | {extra:5d} ({extra / gaps:.3f})")
    missed_joint = sum(errors["missed"][pair] for pair in over if pair not in inside and pair in in_word)
    missed_never = sum(errors["missed"][pair] for pair in over if pair not in in_word)
    missed_item = sum(errors["missed"][pair] for pair in over if pair in inside)
    print(
        f"missed spaces of the pair rule at a pair that is inside words an item pair {missed_item}, a joint {missed_joint}, never inside a word {missed_never}"
    )

    print(
        "\nwhat follows a sign at joints and at seams: distance of the two tables (0 the same, 1 nothing shared), weighted by the joints of the left sign"
    )
    real = table_distance(joint_table(in_word, inside), seam_table(pages, shuffled=False))
    item_vs_seam = table_distance(item_table(in_word, inside), seam_table(pages, shuffled=False))
    rng = random.Random(SEED)
    null_words = [
        table_distance(joint_table(in_word, inside), seam_table(pages, shuffled=True, rng=rng))
        for _ in range(FAKE_WHEELS)
    ]
    null_wheel = []
    for _ in range(FAKE_WHEELS):
        fake = item_pairs(fake_items(items, rng))
        null_wheel.append(table_distance(joint_table(in_word, fake), seam_table(pages, shuffled=False)))
    null_words_wheel = []
    for _ in range(FAKE_WHEELS):
        fake = item_pairs(word_items(items, pages, rng))
        null_words_wheel.append(table_distance(joint_table(in_word, fake), seam_table(pages, shuffled=False)))
    print(f"  joints against seams {real:.3f}; item pairs against seams {item_vs_seam:.3f}")
    print(
        f"  null 1, seams of the words of a line in a new order: {np.mean(null_words):.3f} ({min(null_words):.3f} to {max(null_words):.3f}), {sum(one <= real for one in null_words)}/{FAKE_WHEELS} as close"
    )
    print(
        f"  null 2, joints of a wheel with the signs of its items in a new order: {np.mean(null_wheel):.3f} ({min(null_wheel):.3f} to {max(null_wheel):.3f}), {sum(one <= real for one in null_wheel)}/{FAKE_WHEELS} as close"
    )
    print(
        f"  null 3, joints of a wheel with its items replaced by words of the text of as many signs: {np.mean(null_words_wheel):.3f} ({min(null_words_wheel):.3f} to {max(null_words_wheel):.3f}), {sum(one <= real for one in null_words_wheel)}/{FAKE_WHEELS} as close"
    )
    print_left_tables(in_word, inside, pages)


def ends() -> None:
    pages = text_pages()
    items = wheel_items()
    print(
        "rules of the space from the cut of the stream into pieces, over all the text: precision | recall | words whole"
    )
    rng = random.Random(SEED)
    wheels = {"drawn wheel": items} | {f"null 2 wheel {k + 1}": fake_items(items, rng) for k in range(3)}
    scores: dict[str, list[tuple[float, float]]] = collections.defaultdict(list)
    for name, some in wheels.items():
        known = runs_of(some)
        finished = item_ends(some)
        marks = {item for item in some if len(item) == 1}
        for rule in ("every border of pieces", "after a finished item", "after a finished item or a mark"):
            score = spaces_rule.Score()
            for line in all_lines(pages):
                cut = pieces_of(line.stream, known)
                score.add(line, rule_cut(cut, rule, finished, marks))
            print(f"  {name:16s} | {rule:32s} | {score.describe()}")
            scores[rule].append((score.hit / score.put, score.hit / score.spaces))
    print(
        f"  null 3, {WORD_WHEELS} wheels with their items of two signs or more replaced by words of the text of as many signs (drawn by count):"
    )
    for k in range(WORD_WHEELS):
        some = word_items(items, pages, rng)
        known = runs_of(some)
        finished = item_ends(some)
        marks = {item for item in some if len(item) == 1}
        for rule in ("every border of pieces", "after a finished item"):
            score = spaces_rule.Score()
            for line in all_lines(pages):
                score.add(line, rule_cut(pieces_of(line.stream, known), rule, finished, marks))
            scores[f"null 3 {rule}"].append((score.hit / score.put, score.hit / score.spaces))
    for rule in ("every border of pieces", "after a finished item"):
        drawn = scores[rule][0]
        null = scores[f"null 3 {rule}"]
        precision = [one[0] for one in null]
        recall = [one[1] for one in null]
        print(
            f"    {rule:32s} drawn {drawn[0]:.3f} / {drawn[1]:.3f}; null 3 precision {np.mean(precision):.3f} ({min(precision):.3f} to {max(precision):.3f}), {sum(one >= drawn[0] for one in precision)}/{WORD_WHEELS} as high;"
            f" recall {np.mean(recall):.3f} ({min(recall):.3f} to {max(recall):.3f}), {sum(one >= drawn[1] for one in recall)}/{WORD_WHEELS} as high"
        )
    for name, splits in (("pair rule, two halves of the pages", halves(pages)),):
        score = spaces_rule.Score()
        for train, test in splits:
            table = spaces_rule.learn(train)
            for line in test:
                score.add(line, spaces_rule.predict(table, line.stream, 1))
        print(f"  {name:51s} | {score.describe()}")

    print("\nthe space after l al r s ar: kind of the sign in the cut of the stream (drawn wheel)")
    known = runs_of(items)
    rows = end_rows(pages, known)
    kinds = collections.Counter((row[0], row[2]) for row in rows)
    spaced = collections.Counter((row[0], row[2]) for row in rows if row[4])
    print("  sign | kind | places | share followed by a space")
    for (sign, kind), times in sorted(kinds.items()):
        print(f"  {sign:3s} | {kind:22s} | {times:5d} | {spaced[(sign, kind)] / times:.3f}")
    print(f"\n  held-out bits a place (pages in two halves, add 0.5), {len(rows)} places")
    for name, features in (
        ("the sign", (0,)),
        ("the sign and the next", (0, 1)),
        ("the sign and its kind", (0, 2)),
        ("the sign, the next and its kind", (0, 1, 2)),
    ):
        print(f"  {name:34s} {held_out_bits(rows, features):.3f}")
    for name, make in (
        ("null 2", lambda rng: fake_items(items, rng)),
        ("null 3", lambda rng: word_items(items, pages, rng)),
    ):
        for k in range(3):
            fake_rows = end_rows(pages, runs_of(make(random.Random(SEED + k))))
            print(
                f"  {name} wheel {k + 1}: the sign, the next and its kind {held_out_bits(fake_rows, (0, 1, 2)):.3f}; the sign and its kind {held_out_bits(fake_rows, (0, 2)):.3f}"
            )


def show() -> None:
    pages = text_pages()
    items = wheel_items()
    known = runs_of(items)
    train = [line for page, lines in pages.items() if page != "f66r" for line in lines]
    table = spaces_rule.learn(train)
    print(
        "| a border of pieces with a space, . without one, _ a space inside a piece; + the pair rule adds a space, - it misses one"
    )
    for line in pages["f66r"]:
        if line.locus not in SHOW_LOCI:
            continue

        cut = pieces_of(line.stream, known)
        borders = set(itertools.accumulate(len(piece) for piece in cut))
        rule = spaces_rule.predict(table, line.stream, 1)
        out, marks = [], []
        for at, sign in enumerate(line.stream):
            out.append(sign)
            marks.append(" " * len(sign))
            if at == len(line.stream) - 1:
                break

            border = at + 1 in borders
            space = line.spaces[at]
            gap = "|" if border and space else "." if border else "_" if space else ""
            mistake = "+" if rule[at] and not space else "-" if space and not rule[at] else ""
            out.append(gap)
            marks.append(mistake.ljust(len(gap)) if gap else mistake)
        print(f"\n{line.locus}  as written: {spaces_rule.spell(line.stream, line.spaces)}")
        print(f"  pieces:  {''.join(out)}")
        print(f"  rule:    {''.join(marks)}")
        print(f"  the pieces and their items: {' '.join(''.join(piece) + where(piece, items) for piece in cut)}")


def plant() -> None:
    pages = text_pages()
    items = wheel_items()
    known = runs_of(items)
    finished = item_ends(items)
    chain, starts = piece_chain(pages, known)
    lengths = [len(line.stream) for line in all_lines(pages)]
    rng = random.Random(SEED)
    planted: dict[str, list[TextLine]] = collections.defaultdict(list)
    words = 0
    number = 0
    while words < PLANT_WORDS:
        stream_length = rng.choice(lengths)
        pieces = [rng.choice(starts)]
        while sum(len(piece) for piece in pieces) < stream_length:
            pieces.append(rng.choice(chain[pieces[-1]]) if chain[pieces[-1]] else rng.choice(starts))
        line_words, current = [], []
        for at, piece in enumerate(pieces):
            current.extend(piece)
            if piece in finished or at == len(pieces) - 1:
                line_words.append(tuple(current))
                current = []
        planted[f"plant{number % 200}"].append(TextLine.of(f"plant.{number}", line_words, [False] * len(line_words)))
        words += len(line_words)
        number += 1
    texts = {
        "manuscript (these signs)": halves(pages),
        "planted: pieces, a space after a finished item": spaces_rule.halves_of_pages(planted),
        "Latin, own letters (spaces_rule)": spaces_rule.halves_of_blocks(
            spaces_rule.language_lines("latin", fold=False)
        ),
    }
    print("text | rule | gaps | spaces | precision | recall | words whole | -")
    for name, splits in texts.items():
        for rule, width in (("pair", 1), ("window", 2)):
            score = spaces_rule.Score()
            shapes = collections.Counter()
            for train, test in splits:
                table = spaces_rule.learn(train)
                for line in test:
                    cut = spaces_rule.predict(table, line.stream, width)
                    score.add(line, cut)
                    for at, (truth, put) in enumerate(zip(line.spaces, cut)):
                        if truth != put:
                            shapes[("extra" if put else "missed", line.stream[at], line.stream[at + 1])] += 1
            print(f"{name:48s} | {rule:6s} | {score.describe()}")
            if rule == "pair":
                print(
                    "   most mistakes: "
                    + ", ".join(f"{kind} {a}|{b} {times}" for (kind, a, b), times in shapes.most_common(10))
                )


def matched(dealt: bool) -> None:
    """
    The runs inside items of the drawn or of the matched dealt wheel (install must come before anything is cut, so
    one process each): the matched wheel moves whole items, the runs inside them stay.
    """
    from box.wheel import dealt_items

    if dealt:
        dealt_items.install(SEED, matched=True)
    runs = sorted("".join(run) for run in windows.inside_runs())
    print(
        f"{'matched dealt' if dealt else 'drawn'} wheel: {len(runs)} runs inside items, sha {hashlib.sha256(' '.join(runs).encode()).hexdigest()[:12]}"
    )
    print(f"ring 1 in this wheel's order: {' '.join(''.join(item) for item in windows.ring_items(1))[:120]}")


@functools.cache
def text_pages() -> dict[str, list[TextLine]]:
    """The lines of pages, A and B by page, in the signs of joints with benches as bare gallows, cut at a drawing."""
    out: dict[str, list[TextLine]] = collections.defaultdict(list)
    for which in ("pages", "A", "B"):
        for line in bench_seam.manuscript_words(which):
            if which != "pages" and line[0].page in bench_seam.PAGES:
                continue

            words, uncertain = [], []
            for word in line:
                if word.before == "/" and words:
                    out[line[0].page].append(TextLine.of(line[0].locus, words, uncertain))
                    words, uncertain = [], []
                signs = bare(joints.signs_of(word.written))
                if signs:
                    words.append(signs)
                    uncertain.append(word.before == ",")
            if words:
                out[line[0].page].append(TextLine.of(line[0].locus, words, uncertain))
    return dict(out)


def bare(signs: Signs) -> Signs:
    return tuple(joints.BENCHED.get(sign, sign) for sign in signs)


def all_lines(pages: dict[str, list[TextLine]]) -> list[TextLine]:
    return [line for lines in pages.values() for line in lines]


def halves(pages: dict[str, list[TextLine]]) -> list[tuple[list[TextLine], list[TextLine]]]:
    return spaces_rule.halves_of_pages(pages)


@functools.cache
def wheel_items() -> tuple[Signs, ...]:
    return tuple(item for ring in (1, 2, 3, 4) for item in windows.ring_items(ring))


def fake_items(items: tuple[Signs, ...], rng: random.Random) -> tuple[Signs, ...]:
    """The wheel with the signs of every item in a new order: lengths and signs of an item kept, its pairs changed."""
    return tuple(tuple(rng.sample(item, len(item))) for item in items)


def word_items(items: tuple[Signs, ...], pages: dict[str, list[TextLine]], rng: random.Random) -> tuple[Signs, ...]:
    """
    The wheel with every item of two signs or more replaced by a word of the text of as many signs, drawn by its
    count: its items end the way words end, but they are not the wheel's (the caveat that items end like words).
    """
    by_length: dict[int, list[Signs]] = collections.defaultdict(list)
    for word in (word for line in all_lines(pages) for word in words_of(line)):
        by_length[len(word)].append(word)
    return tuple(
        item if len(item) == 1 or not by_length[len(item)] else rng.choice(by_length[len(item)]) for item in items
    )


def item_pairs(items: tuple[Signs, ...]) -> frozenset[tuple[Sign, Sign]]:
    return frozenset(pair for item in items for pair in itertools.pairwise(item))


def runs_of(items: tuple[Signs, ...]) -> frozenset[Signs]:
    return frozenset(
        item[start:end] for item in items for start in range(len(item)) for end in range(start + 1, len(item) + 1)
    )


def item_ends(items: tuple[Signs, ...]) -> frozenset[Signs]:
    """The pieces that end an item of two signs or more: its last signs, one or more."""
    return frozenset(item[start:] for item in items if len(item) > 1 for start in range(len(item)))


def pieces_of(stream: Signs, known: frozenset[Signs]) -> tuple[Signs, ...]:
    """
    The stream cut into the fewest pieces, each a run inside one item, then the longest pieces, then the first from
    the left: the rule of windows.fewest, here over any wheel (windows.fewest is bound to the drawn one).
    """
    best: list[tuple[int, int, tuple[Signs, ...]] | None] = [None] * (len(stream) + 1)
    best[0] = (0, 0, ())
    for end in range(1, len(stream) + 1):
        for start in range(max(0, end - windows.LONGEST), end):
            before = best[start]
            piece = stream[start:end]
            if before is None or (len(piece) > 1 and piece not in known):
                continue

            found = (before[0] + 1, before[1] - len(piece) ** 2, (*before[2], piece))
            if best[end] is None or found[:2] < best[end][:2]:
                best[end] = found
    return best[-1][2]


def rule_cut(cut: tuple[Signs, ...], rule: str, finished: frozenset[Signs], marks: set[Signs]) -> tuple[bool, ...]:
    out = []
    for piece in cut:
        out.extend([False] * (len(piece) - 1))
        if rule == "every border of pieces":
            out.append(True)
        elif rule == "after a finished item":
            out.append(piece in finished)
        else:
            out.append(piece in finished or piece in marks)
    return tuple(out[:-1])


def gap_counts(pages: dict[str, list[TextLine]]) -> tuple[collections.Counter, collections.Counter]:
    in_word: collections.Counter = collections.Counter()
    over: collections.Counter = collections.Counter()
    for line in all_lines(pages):
        for at, space in enumerate(line.spaces):
            (over if space else in_word)[(line.stream[at], line.stream[at + 1])] += 1
    return in_word, over


def rule_errors(pages: dict[str, list[TextLine]]) -> dict[str, collections.Counter]:
    out = {"extra": collections.Counter(), "missed": collections.Counter()}
    for train, test in halves(pages):
        table = spaces_rule.learn(train)
        for line in test:
            for at, (truth, put) in enumerate(zip(line.spaces, spaces_rule.predict(table, line.stream, 1))):
                if truth != put:
                    out["extra" if put else "missed"][(line.stream[at], line.stream[at + 1])] += 1
    return out


def joint_table(in_word: collections.Counter, inside: frozenset) -> dict[Sign, collections.Counter]:
    out: dict[Sign, collections.Counter] = collections.defaultdict(collections.Counter)
    for (a, b), times in in_word.items():
        if (a, b) not in inside:
            out[a][b] += times
    return out


def item_table(in_word: collections.Counter, inside: frozenset) -> dict[Sign, collections.Counter]:
    out: dict[Sign, collections.Counter] = collections.defaultdict(collections.Counter)
    for (a, b), times in in_word.items():
        if (a, b) in inside:
            out[a][b] += times
    return out


def seam_table(
    pages: dict[str, list[TextLine]], shuffled: bool, rng: random.Random | None = None
) -> dict[Sign, collections.Counter]:
    out: dict[Sign, collections.Counter] = collections.defaultdict(collections.Counter)
    for line in all_lines(pages):
        words = words_of(line)
        if shuffled:
            words = rng.sample(words, len(words))
        for first, second in itertools.pairwise(words):
            out[first[-1]][second[0]] += 1
    return out


def words_of(line: TextLine) -> list[Signs]:
    edges = [*line.starts, len(line.stream)]
    return [line.stream[a:b] for a, b in itertools.pairwise(edges)]


def table_distance(first: dict[Sign, collections.Counter], second: dict[Sign, collections.Counter]) -> float:
    """Half the sum of the differences of the shares of what follows, per left sign, weighted by the first table."""
    total = sum(sum(row.values()) for row in first.values())
    out = 0.0
    for sign, row in first.items():
        other = second.get(sign)
        if not other:
            out += sum(row.values())
            continue

        n, m = sum(row.values()), sum(other.values())
        distance = 0.5 * sum(abs(row[b] / n - other[b] / m) for b in set(row) | set(other))
        out += distance * n
    return out / total


def print_left_tables(in_word: collections.Counter, inside: frozenset, pages: dict[str, list[TextLine]]) -> None:
    joint = joint_table(in_word, inside)
    seam = seam_table(pages, shuffled=False)
    print("\n  left sign | joints | seams | distance | after it at joints | after it at seams")
    for sign, row in sorted(joint.items(), key=lambda pair: -sum(pair[1].values()))[:10]:
        other = seam.get(sign, collections.Counter())
        n, m = sum(row.values()), sum(other.values())
        distance = table_distance({sign: row}, {sign: other}) if other else 1.0
        shown = " ".join(f"{b} {times / n:.2f}" for b, times in row.most_common(5))
        shown_seam = " ".join(f"{b} {times / m:.2f}" for b, times in other.most_common(5)) if m else "-"
        print(f"  {sign:5s} | {n:5d} | {m:5d} | {distance:.2f} | {shown} | {shown_seam}")


def end_rows(pages: dict[str, list[TextLine]], known: frozenset[Signs]) -> list[tuple[str, str, str, str, bool]]:
    """Every gap after l, r, s: (the sign with a before it as al / ar, the next sign, the kind in the cut, the page, a space)."""
    rows = []
    for page, lines in pages.items():
        for line in lines:
            cut = pieces_of(line.stream, known)
            at = 0
            for piece in cut:
                for k, sign in enumerate(piece):
                    place = at + k
                    if sign in END_SIGNS and place < len(line.spaces):
                        name = f"a{sign}" if sign != "s" and place > 0 and line.stream[place - 1] == "a" else sign
                        kind = (
                            "inside a piece"
                            if k < len(piece) - 1
                            else "a piece of one sign" if len(piece) == 1 else "end of a longer piece"
                        )
                        rows.append((name, line.stream[place + 1], kind, page, line.spaces[place]))
                at += len(piece)
    return rows


def held_out_bits(rows: list[tuple[str, str, str, str, bool]], features: tuple[int, ...]) -> float:
    """Bits a place of the space given the features, learnt on one half of the pages and read on the other (add 0.5)."""
    names = sorted({row[3] for row in rows})
    side = {name: number % 2 for number, name in enumerate(names)}
    bits = 0.0
    for test_side in (0, 1):
        counts: dict[tuple, list[float]] = collections.defaultdict(lambda: [0.5, 0.5])
        for row in rows:
            if side[row[3]] != test_side:
                counts[tuple(row[k] for k in features)][row[4]] += 1
        for row in rows:
            if side[row[3]] == test_side:
                no, yes = counts[tuple(row[k] for k in features)]
                bits -= math.log2((yes if row[4] else no) / (no + yes))
    return bits / len(rows)


def piece_chain(
    pages: dict[str, list[TextLine]], known: frozenset[Signs]
) -> tuple[dict[Signs, list[Signs]], list[Signs]]:
    """The pieces of the manuscript's cut as a chain: what follows each piece, and the first pieces of lines."""
    chain: dict[Signs, list[Signs]] = collections.defaultdict(list)
    starts = []
    for line in all_lines(pages):
        cut = pieces_of(line.stream, known)
        starts.append(cut[0])
        for first, second in itertools.pairwise(cut):
            chain[first].append(second)
    return chain, starts


def where(piece: Signs, items: tuple[Signs, ...]) -> str:
    """Where a piece stands: the shortest item holding it ({...}), = when it is a whole item, > when it ends one."""
    holding = [
        item for item in items if any(item[k : k + len(piece)] == piece for k in range(len(item) - len(piece) + 1))
    ]
    if not holding:
        return "{-}"
    if piece in holding:
        return "{=}"
    item = min(holding, key=len)
    end = ">" if any(item[-len(piece) :] == piece for item in holding if len(item) > 1) else ""
    return "{" + "".join(item) + "}" + end


if __name__ == "__main__":
    main()
