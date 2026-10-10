"""
Three small counts for the lens 'lepidlo'.

1. How much the start is free. Bits of the start as it stands, given the first glyph of the rest, and given
   the whole cell of the seam table (end before, first glyph of the rest); and how often the written start is
   the commonest one of its cell. Every hand, form 'bucket' (the form the table was counted on) and 'clean'.
2. Runs of two or three e on the rule rings. Words of rings 1 and 3 right after a mark and right after a
   word; next to it the share of such words in the text of hand 1, in the texts written in circles and
   along rays (loci C and R), and in ordinary text right after a lone sign.
3. A lone sign in ordinary text as a mark. Pairs (lone sign, word after it) of the text as written: is the
   start of the word the commonest one of the cell with the lone sign taken as the end? Next to it the same
   for pairs (word, word). The table was counted on pairs of longer words only, so the pairs with a lone
   sign are new to it.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > extras_run.txt
"""

from __future__ import annotations

import re
import math
import glue
import corpus
import metrics
import label_pages
from collections import Counter

HANDS = ("1", "2", "3")
DOUBLE_E = re.compile(r"ee")


def main() -> None:
    print("########## 1. how free the start is (bits), and how often the commonest start of the cell is the written one")
    print(f"{'corpus':8} {'hand':4} {'words':>6} | {'start':>6} {'given first glyph of rest':>26} {'given the cell':>15} | written = commonest of its cell")
    for stack in ("bucket", "clean", "written"):
        for hand in HANDS:
            lines = [line for paragraph in corpus.paragraphs(metrics.STACKS[stack] + ("merged",), hands=hand) for line in paragraph]
            rows = [(before[-1], *glue.shape(word)) for line in lines for before, word in zip(line, line[1:]) if len(before) > 1 and len(word) > 1]
            starts = Counter(start for _, start, _ in rows)
            by_first, by_cell = {}, {}
            for end, start, first in rows:
                by_first.setdefault(first, Counter())[start] += 1
                by_cell.setdefault((end, first), Counter())[start] += 1
            top = sum(seen.most_common(1)[0][1] for seen in by_cell.values()) / len(rows)
            print(f"{stack:8} {hand:4} {len(rows):6} | {entropy(starts):6.2f} {given(by_first):26.2f} {given(by_cell):15.2f} | {top:.0%}")

    print("\n########## 2. runs of two or three e")
    for name, ring in (("ring 1", glue.RING1), ("ring 3", glue.RING3)):
        listed = glue.items(ring)
        after_mark = [item for place, (item, is_mark) in enumerate(listed) if not is_mark and listed[place - 1][1]]
        after_word = [item for place, (item, is_mark) in enumerate(listed) if not is_mark and not listed[place - 1][1]]
        print(f"   {name}: right after a mark {sum(bool(DOUBLE_E.search(item)) for item in after_mark)} of {len(after_mark)} ({' '.join(item for item in after_mark if DOUBLE_E.search(item))}); right after a word {sum(bool(DOUBLE_E.search(item)) for item in after_word)} of {len(after_word)} ({' '.join(item for item in after_word if DOUBLE_E.search(item))})")
    pages = label_pages.read()
    kinds: dict[str, list[str]] = {}
    lone, others = Counter(), Counter()
    for page in pages.values():
        for line in page.lines:
            words = ["".join(word) for word in line.words]
            if line.kind.startswith(("C", "R")):
                kinds.setdefault(f"loci C and R, hand {page.hand}", []).extend(word for word in words if len(glue.raw(word)) > 1)
            if line.kind.startswith("P"):
                kinds.setdefault(f"text, hand {page.hand}", []).extend(word for word in words if len(glue.raw(word)) > 1)
                for before, word in zip(words, words[1:]):
                    if len(glue.raw(word)) < 2:
                        continue

                    seen = lone if len(glue.raw(before)) == 1 else others
                    seen[page.hand, bool(DOUBLE_E.search(word))] += 1
    for name, words in sorted(kinds.items()):
        if len(words) >= 100:
            print(f"   {name:24} {sum(bool(DOUBLE_E.search(word)) for word in words):5} of {len(words):6} ({sum(bool(DOUBLE_E.search(word)) for word in words) / len(words):.1%})")
    for hand in ("1", "2", "3", "4", "5"):
        after_lone, after_other = lone[hand, True] + lone[hand, False], others[hand, True] + others[hand, False]
        if after_lone:
            print(f"   text, hand {hand}: right after a lone sign {lone[hand, True]} of {after_lone} ({lone[hand, True] / after_lone:.1%}); right after a longer word {others[hand, True]} of {after_other} ({others[hand, True] / after_other:.1%})")

    print("\n########## 3. a lone sign in ordinary text as a mark: the start of the word after it against the table")
    table = glue.seam_table()
    for hands in ("1", "2", "3", "5", "12345"):
        told = {"lone sign": Counter(), "longer word": Counter()}
        hard = {"lone sign": Counter(), "longer word": Counter()}
        for page in pages.values():
            if page.hand not in hands:
                continue

            for line in page.lines:
                if not line.kind.startswith("P"):
                    continue

                words = ["".join(word) for word in line.words]
                for before, word in zip(words, words[1:]):
                    if len(glue.raw(word)) < 2 or any(char.isdigit() for char in before + word):
                        continue

                    kind = "lone sign" if len(glue.raw(before)) == 1 else "longer word"
                    undone = glue.undo(table, before, word)
                    if undone.verdict == "unknown":
                        continue

                    fits = undone.verdict in ("glue", "bare")
                    told[kind][fits] += 1
                    if undone.best != glue.BARE:
                        hard[kind][fits] += 1
        print(f"   hands {hands:6} " + "; ".join(f"after a {kind}: fits {seen[True]} of {seen[True] + seen[False]} ({seen[True] / max(1, seen[True] + seen[False]):.0%}), where the table names a start {hard[kind][True]} of {hard[kind][True] + hard[kind][False]} ({hard[kind][True] / max(1, hard[kind][True] + hard[kind][False]):.0%})" for kind, seen in told.items()))


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(times / total * math.log2(times / total) for times in seen.values())


def given(groups: dict) -> float:
    total = sum(sum(seen.values()) for seen in groups.values())
    return sum(sum(seen.values()) / total * entropy(seen) for seen in groups.values())


if __name__ == "__main__":
    main()
