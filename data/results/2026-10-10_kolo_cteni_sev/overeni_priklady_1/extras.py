"""
Three small counts for the check of the proposal 'priklady'.

1 SECOND WHEELS  The reader's own way to kill the proposal: a second ring text with marks whose words after the
                 marks are common. Every ring text outside f57v with MARKS single signs or more, together: the
                 words after a mark, before a mark, between two, and the others; times in the book as written,
                 the word itself not counted. Null: the words of every such text dealt over its word places.
2 WITHIN         Entries of rings 1 and 3 with two words or more: the first word against the last, pair by
                 pair. In an entry of one word 'first' and 'last' are the same word.
3 CUTS           The reader says the ring words found nowhere else are not two words written as one (1 of 9
                 after a group, with both halves of two glyphs or more written COMMON = 5 times or more). The
                 same with other floors, for the words after a group and the other ring words found nowhere
                 else, against the words that hand 1 writes once.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > extras_run.txt
"""

from __future__ import annotations

import base
import random
import elsewhere
import statistics

SEED = 5706
MARKS = 3
SHUFFLES = 5000


def main() -> None:
    second_wheels()
    within()
    cuts()


def second_wheels() -> None:
    print(f"1 SECOND WHEELS: ring texts outside f57v with {MARKS} single signs or more")
    rng = random.Random(SEED)
    lines = [line for line in elsewhere.loci() if line.kind == "C" and sum(elsewhere.is_mark(token) for token in line.tokens) >= MARKS]
    classes: dict[str, list[int]] = {"after": [], "before": [], "between": [], "apart": []}
    plan = []
    for line in lines:
        found = elsewhere.touches(line, False)
        for word, touch in found:
            classes[touch].append(base.times(word, "written") - 1)
        plan.append(([base.times(word, "written") - 1 for word, _ in found], [touch in ("after", "between") for _, touch in found]))
    print(f"   {len(lines)} texts on pages {sorted({line.page for line in lines})}")
    for touch, values in classes.items():
        print(f"   {touch:8} {base.summary(values)}")
    after = classes["after"] + classes["between"]
    print(f"   after a mark (with the words between two): {base.summary(after)}")
    real_zero = sum(value <= 0 for value in after)
    real_median = statistics.median(after)
    zeros, medians = [], []
    for _ in range(SHUFFLES):
        drawn = []
        for times, flags in plan:
            mixed = rng.sample(times, len(times))
            drawn += [value for value, flag in zip(mixed, flags) if flag]
        zeros.append(sum(value <= 0 for value in drawn))
        medians.append(statistics.median(drawn))
    print(f"   words dealt inside every text: nowhere else {statistics.mean(zeros):.1f} on average, as many as the {real_zero} here in {sum(z >= real_zero for z in zeros) / SHUFFLES:.1%}; median {statistics.mean(medians):.1f} on average, as low as {real_median} in {sum(m <= real_median for m in medians) / SHUFFLES:.1%}, as high in {sum(m >= real_median for m in medians) / SHUFFLES:.1%}")


def within() -> None:
    print("\n2 WITHIN: entries of rings 1 and 3 with two words or more, first word and last word (times in the book as written)")
    first, last = [], []
    for name in ("ring3", "ring1"):
        for marks, words in base.entries(base.rings()[name]):
            if marks and len(words) > 1:
                first.append(base.times(words[0], "written"))
                last.append(base.times(words[-1], "written"))
                print(f"   [{' '.join(marks):6}] {words[0]:8} {first[-1]:4}   ...   {words[-1]:8} {last[-1]:4}   ({len(words)} words)")
    print(f"   first: {base.summary(first)}")
    print(f"   last:  {base.summary(last)}")
    print(f"   the first is the rarer one in {sum(a < b for a, b in zip(first, last))} entries, the last in {sum(b < a for a, b in zip(first, last))}, equal in {sum(a == b for a, b in zip(first, last))}")
    alone = [base.times(words[0], "written") for name in ("ring3", "ring1") for marks, words in base.entries(base.rings()[name]) if marks and len(words) == 1]
    print(f"   entries of one word: {base.summary(alone)}")


def cuts() -> None:
    print("\n3 CUTS: ring words found nowhere else, cut in two words of the book")
    found = {"after a group": [], "other ring words": []}
    for name in ("ring3", "ring1"):
        for marks, words in base.entries(base.rings()[name]):
            for number, word in enumerate(words):
                if base.times(word, "written") == 0:
                    found["after a group" if marks and number == 0 else "other ring words"].append(word)
    counts = base.counts("written")
    once = sorted(word for word in set(base.pool("P", "1")) if counts[word] == 1 and len(base.glyphs(word)) >= 4)
    for least, floor in ((2, 5), (2, 2), (2, 1), (1, 5), (1, 1)):
        print(f"   both halves of {least} glyph{'s' if least > 1 else ''} or more, each written {floor} time{'s' if floor > 1 else ''} or more")
        for label, words in found.items():
            hit = {word: two(word, counts, least, floor) for word in words}
            print(f"      {label}: {sum(bool(parts) for parts in hit.values())} of {len(words)}: " + "; ".join(f"{word} = {' | '.join(parts) if parts else '-'}" for word, parts in hit.items()))
        print(f"      words hand 1 writes once (four glyphs or more): {sum(bool(two(word, counts, least, floor)) for word in once)} of {len(once)} = {sum(bool(two(word, counts, least, floor)) for word in once) / len(once):.0%}")


def two(word: str, counts: dict[str, int], least: int, floor: int) -> list[str]:
    glyphs = base.glyphs(word)
    found = []
    for at in range(least, len(glyphs) - least + 1):
        one, other = "".join(glyphs[:at]), "".join(glyphs[at:])
        if counts[one] >= floor and counts[other] >= floor:
            found.append(f"{one}+{other}")
    return found


if __name__ == "__main__":
    main()
