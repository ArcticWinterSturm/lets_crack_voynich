"""
Is a word with l in the middle two words written without a space?

Signs, words and the wheel as joint_spaces.py (joints.signs_of, a bench as its bare gallows, rings 1 to 4; his four
pages and ZL A and B without them). A joint after l is a gap inside a word whose left sign is l and whose pair no
item of the wheel has; kinds by what stands before the l: al, ol, l (else); and r, ar, s, y alike.

cut      every word cut at its joints of a kind: are both halves words of the book (a type written as a word at least
         twice)? Against (a) the same words cut at another gap inside them, drawn at random; (b) the joints after y;
         (c) two words of the same page drawn at random, the first ending in the kind's sign before a joint pair,
         glued and cut by the same rule (what the share is when the glued word really is two words). The twenty
         commonest words that fall into two words of the book, and how many types would go as types of their own.
apart    the same two words side by side with a space (ol chedy) against glued (olchedy), for the pairs whose glued
         form the book writes: by place in the line, by hand, by language; and for every gap after l, y and all
         gaps, the share without a space at a joint pair by fifth of the line (signs along the stream).
plant    pieces with a space after a finished item (joint_spaces plant), the space after a finished item that ends
         in l left out in a share of the manuscript's: the pair rule must then miss l|ch, l|o, l|d like the
         manuscript.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/l_joints.py cut
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/l_joints.py apart
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_zdi/l_joints.py plant
"""

from __future__ import annotations

import sys
import random
import argparse
import collections
from pathlib import Path

from box import sources
from box.language import bench_seam

sys.path.insert(0, str(Path(__file__).parent))

import spaces_rule
import joint_spaces

SEED = 24
KINDS = ("al", "ol", "l", "ar", "r", "s", "y")
SHOWN = 20
FIFTHS = 5
LEAST_COUNT = 2

Signs = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("cut", "apart", "plant"))
    args = parser.parse_args()
    print(sources.banner(sources.pages(reading="zl")))
    {"cut": cut, "apart": apart, "plant": plant}[args.command]()


def cut() -> None:
    pages = joint_spaces.text_pages()
    inside = joint_spaces.item_pairs(joint_spaces.wheel_items())
    counts = word_counts(pages)
    words = {word for word, times in counts.items() if times >= LEAST_COUNT}
    rng = random.Random(SEED)
    print(f"{len(counts)} types, {len(words)} written at least {LEAST_COUNT} times (the words of the book here)")
    print(
        "kind | cuts (tokens) | both halves words | (a) the same words cut elsewhere | (c) two words of the page glued, cut alike"
    )
    splits_by_kind: dict[str, collections.Counter] = {}
    for kind in KINDS:
        cuts = both = other_cuts = other_both = 0
        splits: collections.Counter = collections.Counter()
        for lines in pages.values():
            for line in lines:
                for word in joint_spaces.words_of(line):
                    gaps = joint_gaps(word, kind, inside)
                    if not gaps:
                        continue

                    at = gaps[0]
                    cuts += 1
                    halves = (word[: at + 1], word[at + 1 :])
                    if halves[0] in words and halves[1] in words:
                        both += 1
                        splits[(word, *halves)] += 1
                    elsewhere = [k for k in range(len(word) - 1) if k not in gaps]
                    if elsewhere:
                        k = rng.choice(elsewhere)
                        other_cuts += 1
                        other_both += word[: k + 1] in words and word[k + 1 :] in words
        glued_cuts, glued_both = glued_null(pages, kind, inside, words, rng)
        splits_by_kind[kind] = splits
        print(
            f"{kind:3s} | {cuts:5d} | {both:5d} ({both / max(cuts, 1):.3f}) | {other_both / max(other_cuts, 1):.3f} of {other_cuts}"
            f" | {glued_both / max(glued_cuts, 1):.3f} of {glued_cuts}",
            flush=True,
        )

    l_kinds = ("al", "ol", "l")
    together: collections.Counter = collections.Counter()
    for kind in l_kinds:
        together.update(splits_by_kind[kind])
    print(
        f"\nthe {SHOWN} commonest words with l in the middle that fall at the joint into two words of the book (word = first + second: tokens; first, second as words)"
    )
    for (word, first, second), times in together.most_common(SHOWN):
        print(f"  {''.join(word)} = {''.join(first)} + {''.join(second)}: {times}; {counts[first]}, {counts[second]}")
    types = {word for word, _, _ in together}
    tokens = sum(together.values())
    print(
        f"after l (al, ol, l): {len(types)} types ({tokens} tokens) fall into two words of the book; as types of their own they would go: {len(counts)} -> {len(counts) - len(types)} types ({len(types) / len(counts):.3f})"
    )
    for kind in ("r", "ar", "s", "y"):
        some = {word for word, _, _ in splits_by_kind[kind]}
        print(f"after {kind}: {len(some)} types, {sum(splits_by_kind[kind].values())} tokens")


def joint_gaps(word: Signs, kind: str, inside: frozenset) -> list[int]:
    """The gaps inside a word after a sign of the kind whose pair no item has."""
    out = []
    for at in range(len(word) - 1):
        if (word[at], word[at + 1]) in inside or not is_kind(word, at, kind):
            continue

        out.append(at)
    return out


def is_kind(signs: Signs, at: int, kind: str) -> bool:
    sign = signs[at]
    before = signs[at - 1] if at > 0 else ""
    if kind in ("al", "ol"):
        return sign == "l" and before == kind[0]
    if kind == "l":
        return sign == "l" and before not in ("a", "o")
    if kind == "ar":
        return sign == "r" and before == "a"
    if kind == "r":
        return sign == "r" and before != "a"
    return sign == kind


def glued_null(pages: dict, kind: str, inside: frozenset, words: set[Signs], rng: random.Random) -> tuple[int, int]:
    """Two words of a page drawn at random, the first of the kind at its end before a joint pair, glued and cut alike."""
    cuts = both = 0
    for lines in pages.values():
        page_words = [word for line in lines for word in joint_spaces.words_of(line)]
        firsts = [word for word in page_words if is_kind(word, len(word) - 1, kind)]
        if not firsts:
            continue

        for _ in range(len(firsts)):
            first, second = rng.choice(firsts), rng.choice(page_words)
            glued = first + second
            gaps = joint_gaps(glued, kind, inside)
            if not gaps or (first[-1], second[0]) in inside:
                continue

            at = gaps[0]
            cuts += 1
            both += glued[: at + 1] in words and glued[at + 1 :] in words
    return cuts, both


def word_counts(pages: dict) -> collections.Counter:
    return collections.Counter(
        word for lines in pages.values() for line in lines for word in joint_spaces.words_of(line)
    )


def apart() -> None:
    pages = joint_spaces.text_pages()
    inside = joint_spaces.item_pairs(joint_spaces.wheel_items())
    counts = word_counts(pages)
    words = {word for word, times in counts.items() if times >= LEAST_COUNT}
    who = page_hands()
    pairs = glued_pairs(counts, words, inside)
    print(f"pairs of words of the book whose glued form after l (al, ol, l) the book writes: {len(pairs)}")
    tally: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    shown: collections.Counter = collections.Counter()
    for page, lines in pages.items():
        hand, language = who.get(page, ("?", "?"))
        for line in lines:
            line_words = joint_spaces.words_of(line)
            last = len(line_words) - 1
            for index, word in enumerate(line_words):
                if word in pairs:
                    for name in places(index, last, hand, language):
                        tally[name]["glued"] += 1
                    shown[(pairs[word], "glued")] += 1
                if index < last and (word, line_words[index + 1]) in pairs.values():
                    for name in places(index, last - 1, hand, language):
                        tally[name]["apart"] += 1
                    shown[((word, line_words[index + 1]), "apart")] += 1
    print("where | glued | side by side | share glued")
    for name in sorted(tally, key=lambda name: (name.split()[0], name)):
        glued, side = tally[name]["glued"], tally[name]["apart"]
        print(f"  {name:22s} | {glued:5d} | {side:5d} | {glued / max(glued + side, 1):.3f}")
    print("\nthe commonest such pairs: first second | glued | side by side")
    commonest = sorted(set(pairs.values()), key=lambda pair: (-(shown[(pair, "glued")] + shown[(pair, "apart")]), pair))
    for pair in commonest[:SHOWN]:
        print(f"  {''.join(pair[0])} {''.join(pair[1])} | {shown[(pair, 'glued')]} | {shown[(pair, 'apart')]}")

    print(
        "\nevery gap after a sign at a pair that the text writes both inside words and over a space: share without a space by fifth of the line (signs along the stream)"
    )
    joint_pairs = both_ways(pages)
    print("left | " + " | ".join(f"fifth {k + 1}" for k in range(FIFTHS)) + " | gaps")
    for kind in ("l", "y", "r", "all"):
        glued = [0] * FIFTHS
        total = [0] * FIFTHS
        for line in joint_spaces.all_lines(pages):
            for at, space in enumerate(line.spaces):
                pair = (line.stream[at], line.stream[at + 1])
                if pair not in joint_pairs or (kind != "all" and pair[0] != kind):
                    continue

                fifth = min(FIFTHS - 1, at * FIFTHS // len(line.spaces))
                total[fifth] += 1
                glued[fifth] += not space
        print(f"  {kind:4s} | " + " | ".join(f"{g / max(t, 1):.3f}" for g, t in zip(glued, total)) + f" | {sum(total)}")


def places(index: int, last: int, hand: str, language: str) -> list[str]:
    where = "first word" if index == 0 else "last word" if index >= last else "middle"
    return [f"line: {where}", f"hand: {hand}", f"language: {language}", "all"]


def glued_pairs(counts: collections.Counter, words: set[Signs], inside: frozenset) -> dict[Signs, tuple[Signs, Signs]]:
    """Every type with a joint after l (al, ol, l) that falls there into two words of the book: type -> its halves."""
    out = {}
    for word in counts:
        for kind in ("al", "ol", "l"):
            gaps = joint_gaps(word, kind, inside)
            if gaps:
                first, second = word[: gaps[0] + 1], word[gaps[0] + 1 :]
                if first in words and second in words:
                    out[word] = (first, second)
                break
    return out


def both_ways(pages: dict) -> set[tuple[str, str]]:
    in_word, over = joint_spaces.gap_counts(pages)
    return {pair for pair in in_word if over[pair]}


def page_hands() -> dict[str, tuple[str, str]]:
    out = {}
    for which in ("A", "B"):
        for line in bench_seam.manuscript_words(which):
            out.setdefault(line[0].page, (line[0].hand or "?", line[0].language or "?"))
    return out


def plant() -> None:
    pages = joint_spaces.text_pages()
    items = joint_spaces.wheel_items()
    known = joint_spaces.runs_of(items)
    finished = joint_spaces.item_ends(items)
    chain, starts = joint_spaces.piece_chain(pages, known)
    lengths = [len(line.stream) for line in joint_spaces.all_lines(pages)]
    rows = joint_spaces.end_rows(pages, known)
    l_end = [row for row in rows if row[0] == "l" and row[2] == "end of a longer piece"]
    left_out = 1 - sum(row[4] for row in l_end) / len(l_end)
    print(
        f"manuscript: after an l that ends a longer piece no space in {left_out:.3f} of {len(l_end)} places; the plant leaves the space out after a finished item ending in l in that share"
    )
    texts = {"manuscript (these signs)": joint_spaces.halves(pages)}
    for name, omit in (
        ("plant, a space after every finished item", 0.0),
        (f"plant, after ...l left out in {left_out:.2f}", left_out),
    ):
        texts[name] = spaces_rule.halves_of_pages(planted(chain, starts, lengths, finished, omit))
    print("text | gaps | spaces | precision | recall | words whole | - || the pair rule's commonest mistakes")
    for name, splits in texts.items():
        score = spaces_rule.Score()
        shapes: collections.Counter = collections.Counter()
        for train, test in splits:
            table = spaces_rule.learn(train)
            for line in test:
                cut_line = spaces_rule.predict(table, line.stream, 1)
                score.add(line, cut_line)
                for at, (truth, put) in enumerate(zip(line.spaces, cut_line)):
                    if truth != put:
                        shapes[("extra" if put else "missed", line.stream[at], line.stream[at + 1])] += 1
        print(f"{name:44s} | {score.describe()}")
        print("   " + ", ".join(f"{kind} {a}|{b} {times}" for (kind, a, b), times in shapes.most_common(12)))


def planted(chain: dict, starts: list, lengths: list[int], finished: frozenset, omit: float) -> dict[str, list]:
    rng = random.Random(SEED)
    out: dict[str, list] = collections.defaultdict(list)
    words = number = 0
    while words < joint_spaces.PLANT_WORDS:
        stream_length = rng.choice(lengths)
        pieces = [rng.choice(starts)]
        while sum(len(piece) for piece in pieces) < stream_length:
            pieces.append(rng.choice(chain[pieces[-1]]) if chain[pieces[-1]] else rng.choice(starts))
        line_words, current = [], []
        for at, piece in enumerate(pieces):
            current.extend(piece)
            ends = piece in finished and not (piece[-1] == "l" and rng.random() < omit)
            if ends or at == len(pieces) - 1:
                line_words.append(tuple(current))
                current = []
        out[f"plant{number % 200}"].append(
            joint_spaces.TextLine.of(f"plant.{number}", line_words, [False] * len(line_words))
        )
        words += len(line_words)
        number += 1
    return out


if __name__ == "__main__":
    main()
