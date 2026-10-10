"""
What does the count go with in the text?

The count is the length of the run of e in a word (0 to 3) and the number of strokes i after a (0 to 3).
A word is cut into frame + count: front (all before the run of e), the run, back (all after it); words with two
runs of e are kept apart. Raw EVA, nothing merged, paragraph lines only, by hand.

Tables: count by frame; count by the last sign of the word before; by place in the line; by the first sign of
the word after; strokes of i the same way.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict

import label_pages

RUN = re.compile(r"^([^e]*)(e+)([^e]*)$")
A_FAMILY = re.compile(r"^(.*)a(i*)([nrlm])$")
HANDS = ("1", "2", "3", "4", "5")


def main() -> None:
    pages = label_pages.read()
    lines = [(page.hand, page.name, line) for page in pages.values() for line in page.lines if line.kind.startswith("P")]
    print(f"paragraph lines: {len(lines)}")

    for hands in (("1",), ("2",), ("3",), ("2", "3"), ("5",)):
        text = [[join(word) for word in line.words] for hand, _, line in lines if hand in hands]
        print(f"\n\n================ hand {'+'.join(hands)}: {sum(map(len, text))} words in {len(text)} lines")
        by_frame(text)
        by_neighbour(text)
        strokes(text)


def join(word: tuple[str, ...]) -> str:
    return "".join(word)


def cut(word: str) -> tuple[str, int, str] | None:
    """
    Front, length of the run of e, back; None for a word with two runs of e.
    """
    if "e" not in word:
        return word, 0, ""
    found = RUN.match(word)
    if not found:
        return None
    return found.group(1), len(found.group(2)), found.group(3)


def by_frame(text: list[list[str]]) -> None:
    frames: dict[tuple[str, str], Counter] = defaultdict(Counter)
    fronts: dict[str, Counter] = defaultdict(Counter)
    backs: dict[str, Counter] = defaultdict(Counter)
    two_runs = 0
    for line in text:
        for word in line:
            parts = cut(word)
            if parts is None:
                two_runs += 1
                continue
            front, count, back = parts
            if count:
                frames[front, back][count] += 1
                fronts[front][count] += 1
                backs[back][count] += 1

    whole = Counter(word for line in text for word in line)
    for (front, back), counts in frames.items():
        counts[0] = whole[front + back]

    print(f"words with two runs of e: {two_runs}")
    print("\n-- count by frame (front + e-run + back), frames with 40 and more words: none / e / ee / eee")
    for (front, back), counts in sorted(frames.items(), key=lambda item: -sum(item[1].values())):
        total = sum(counts.values())
        if total < 40:
            continue
        print(f"{front or '-':>8} _ {back or '-':<6} {counts[0]:5d} {counts[1]:5d} {counts[2]:5d} {counts[3]:4d}   ee of e+ee {share(counts[2], counts[1] + counts[2])}")

    print("\n-- count by the last sign of the front (what stands right before the run): e / ee / eee, share of ee")
    last = defaultdict(Counter)
    for front, counts in fronts.items():
        key = glyph_end(front)
        last[key].update(counts)
    for key, counts in sorted(last.items(), key=lambda item: -sum(item[1].values())):
        if sum(counts.values()) >= 20:
            print(f"{key or '(start)':>8} {counts[1]:5d} {counts[2]:5d} {counts[3]:4d}   ee {share(counts[2], counts[1] + counts[2])}   eee {share(counts[3], sum(counts.values()))}")

    print("\n-- count by the back (what stands right after the run): e / ee / eee, share of ee")
    for back, counts in sorted(backs.items(), key=lambda item: -sum(item[1].values())):
        if sum(counts.values()) >= 20:
            print(f"{back or '(end)':>8} {counts[1]:5d} {counts[2]:5d} {counts[3]:4d}   ee {share(counts[2], counts[1] + counts[2])}   eee {share(counts[3], sum(counts.values()))}")


def glyph_end(front: str) -> str:
    for tail in ("ckh", "cth", "cph", "cfh", "ch", "sh"):
        if front.endswith(tail):
            return tail
    return front[-1:] if front else ""


def by_neighbour(text: list[list[str]]) -> None:
    """
    The share of ee among e and ee by what stands around the word; counted inside the kind of word (last sign of
    the front and the back together) so that the kind does not speak for the neighbour.
    """
    before = defaultdict(lambda: defaultdict(Counter))
    after = defaultdict(lambda: defaultdict(Counter))
    place = defaultdict(lambda: defaultdict(Counter))
    start = defaultdict(lambda: defaultdict(Counter))
    for line in text:
        for index, word in enumerate(line):
            parts = cut(word)
            if parts is None or parts[1] not in (1, 2):
                continue
            front, count, back = parts
            kind = (glyph_end(front), back)
            where = "first" if index == 0 else "last" if index == len(line) - 1 else "inside"
            place[kind][where][count] += 1
            start[kind][first_part(front)][count] += 1
            if index:
                before[kind][end_sign(line[index - 1])][count] += 1
            if index < len(line) - 1:
                after[kind][first_sign(line[index + 1])][count] += 1

    for name, table in (("the last sign of the word before", before), ("the first sign of the word after", after), ("the place in the line", place), ("the start of the word itself", start)):
        print(f"\n-- share of ee among e+ee by {name}: observed ee, expected ee if only the kind of word spoke, ratio")
        observed, expected, totals = Counter(), Counter(), Counter()
        for kind, groups in table.items():
            ones = sum(counts[1] for counts in groups.values())
            twos = sum(counts[2] for counts in groups.values())
            if ones + twos < 30:
                continue
            rate = twos / (ones + twos)
            for group, counts in groups.items():
                observed[group] += counts[2]
                expected[group] += rate * (counts[1] + counts[2])
                totals[group] += counts[1] + counts[2]
        for group, total in totals.most_common():
            if total >= 40:
                print(f"{group or '-':>8} words {total:5d}   ee {observed[group]:5d}   expected {expected[group]:7.1f}   ratio {observed[group] / expected[group]:.2f}")


def first_part(front: str) -> str:
    for start in ("qo", "o", "q", "d", "y", "s"):
        if front.startswith(start) and len(front) > len(start):
            if start == "s" and front.startswith("sh"):
                continue
            return start
    return "-"


def end_sign(word: str) -> str:
    return word[-1]


def first_sign(word: str) -> str:
    for head in ("ckh", "cth", "cph", "cfh", "ch", "sh"):
        if word.startswith(head):
            return head
    return word[0]


def strokes(text: list[list[str]]) -> None:
    table = defaultdict(Counter)
    before = defaultdict(Counter)
    place = defaultdict(Counter)
    for line in text:
        for index, word in enumerate(line):
            found = A_FAMILY.match(word)
            if not found:
                continue
            count, end = len(found.group(2)), found.group(3)
            table[end][count] += 1
            if end == "n" and count in (1, 2):
                where = "first" if index == 0 else "last" if index == len(line) - 1 else "inside"
                place[where][count] += 1
                if index:
                    before[end_sign(line[index - 1])][count] += 1

    print("\n-- strokes of i after a, by the end sign: none / i / ii / iii")
    for end in "nrlm":
        counts = table[end]
        print(f"   a_{end}  {counts[0]:5d} {counts[1]:5d} {counts[2]:5d} {counts[3]:4d}")

    for name, groups in (("the last sign of the word before", before), ("the place in the line", place)):
        ones = sum(counts[1] for counts in groups.values())
        twos = sum(counts[2] for counts in groups.values())
        print(f"\n-- ain against aiin by {name}: all ain {ones}, aiin {twos}, share of aiin {share(twos, ones + twos)}")
        for group, counts in sorted(groups.items(), key=lambda item: -sum(item[1].values())):
            if counts[1] + counts[2] >= 30:
                print(f"{group:>8} ain {counts[1]:5d} aiin {counts[2]:5d}   share of aiin {share(counts[2], counts[1] + counts[2])}")


def share(part: int, whole: int) -> str:
    return f"{100 * part / whole:5.1f} %" if whole else "    - "


if __name__ == "__main__":
    sys.exit(main())
