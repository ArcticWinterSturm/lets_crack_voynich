"""
'The four words of the wheel begin, after the glue, with the four kinds of sign a rest begins with, each once:
a, t, f, sh; 0.48 % of the runs of four words of the book do that.'

1 KINDS    with what a rest begins (free forms merged: t as k, f as p, sh as ch), share of each kind: all words
           of text, words 1 to 4 of first lines of paragraphs, hand 1. Are there four kinds?
2 RATE     runs of four words whose rests begin with a, k, p, ch, each once: anywhere, at the head of a line,
           at the head of a paragraph (letter off), by hand. The right class for a header that opens two
           paragraphs is the head of a paragraph.
3 ANY FOUR the same statement with the freedom it has: 'four different kinds, each once', whichever four.
           And: the four kinds of the run are the four commonest kinds of its own class of lines.
4 ORDER    the same lines with their words in shuffled order (40 times): does word order make it?
5 OTHER    other properties of the same kind a reader could have named for four words (all four different):
           start, first sign of the word, ending (word_parts), last sign, number of e. Which hold for the
           header; how often each holds in runs of four at the head of a paragraph; how often at least one of
           the six does.
6 WRITINGS the first four words of the three writings, and of every stretch of four words on the rings.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > d_kinds_run.txt
"""

from __future__ import annotations

import base
import random
import word_parts
from collections import Counter

SEED = 20261010
FOUR = ["a", "ch", "k", "p"]


def main() -> None:
    rng = random.Random(SEED)
    lines, meta = base.read()
    text = {locus: base.letter_off(words) for locus, words in lines.items() if meta[locus]["kind"] == "P" and not locus.startswith("f57v.")}
    opens = {locus: words for locus, words in text.items() if meta[locus]["opens"]}

    print("1 KINDS: the first sign of the rest (merged), share")
    for label, words in (("all words of text", [word for row in text.values() for word in row]), ("words 1 to 4 of first lines of paragraphs", [word for row in opens.values() for word in row[:4]]), ("words 1 to 4 of other lines", [word for locus, row in text.items() if locus not in opens for word in row[:4]]), ("hand 1, all words", [word for locus, row in text.items() if meta[locus]["hand"] == "1" for word in row])):
        kinds = Counter(kind(word) for word in words)
        total = sum(kinds.values())
        four = sum(kinds[name] for name in FOUR)
        print(f"   {label} ({total}): " + ", ".join(f"{name} {times / total:.1%}" for name, times in kinds.most_common(12)) + f" | a, k, p, ch together {four / total:.1%}; kinds with 1 % or more: {sum(times / total >= 0.01 for times in kinds.values())}")

    print("\n2 RATE of 'a, k, p, ch each once' in runs of four words")
    sets = {
        "anywhere in a line": [row[at : at + 4] for row in text.values() for at in range(len(row) - 3)],
        "head of any line": [row[:4] for row in text.values() if len(row) >= 4],
        "head of a paragraph": [row[:4] for row in opens.values() if len(row) >= 4],
        "head of a line that opens no paragraph": [row[:4] for locus, row in text.items() if locus not in opens and len(row) >= 4],
    }
    for hand in "1235":
        sets[f"head of a paragraph, hand {hand}"] = [row[:4] for locus, row in opens.items() if len(row) >= 4 and meta[locus]["hand"] == hand]
    for label, runs in sets.items():
        hits = sum(each_once(run) for run in runs)
        print(f"   {label}: {hits} of {len(runs)} = {hits / len(runs):.2%}")
    hits = [locus for locus, row in opens.items() if len(row) >= 4 and each_once(row[:4])]
    print(f"   paragraphs that open so: {', '.join(f'{locus} ({chr(32).join(lines[locus][:4])})' for locus in hits[:30])}")

    print("\n3 ANY FOUR: four different kinds, each once, whichever they are")
    for label in ("anywhere in a line", "head of any line", "head of a paragraph"):
        runs = sets[label]
        different = sum(len({kind(word) for word in run}) == 4 for run in runs)
        commonest = [name for name, _ in Counter(kind(word) for run in runs for word in run).most_common(4)]
        top = sum(sorted(kind(word) for word in run) == sorted(commonest) for run in runs)
        print(f"   {label}: four different kinds {different} of {len(runs)} = {different / len(runs):.1%}; the four commonest kinds of this class ({' '.join(commonest)}) each once: {top} = {top / len(runs):.2%}")

    print("\n4 ORDER: the words of every line in shuffled order")
    real = sum(each_once(run) for run in sets["anywhere in a line"])
    real_head = sum(each_once(run) for run in sets["head of a paragraph"])
    dealt, dealt_head = [], []
    for _ in range(40):
        mixed = {locus: rng.sample(row, len(row)) for locus, row in text.items()}
        dealt.append(sum(each_once(row[at : at + 4]) for row in mixed.values() for at in range(len(row) - 3)))
        dealt_head.append(sum(each_once(row[:4]) for locus, row in mixed.items() if locus in opens and len(row) >= 4))
    print(f"   anywhere: book {real}; shuffled {sum(dealt) / 40:.1f} on average (lowest {min(dealt)}, highest {max(dealt)})")
    print(f"   head of a paragraph: book {real_head}; shuffled {sum(dealt_head) / 40:.1f} on average (lowest {min(dealt_head)}, highest {max(dealt_head)})")

    print("\n5 OTHER properties of the same kind: all four words differ in ...")
    features = {
        "first sign of the rest": kind,
        "start": lambda word: base.cut(word)[0],
        "first sign of the word": lambda word: base.merged_glyphs(word)[0],
        "ending": lambda word: "".join(word_parts.split(base.merged_glyphs(word))[2]),
        "last sign": lambda word: base.merged_glyphs(word)[-1],
        "number of e": lambda word: word.count("e"),
    }
    header = ["daiin", "otey", "ofchey", "shes"]
    runs = sets["head of a paragraph"]
    any_one = 0
    per_run = [[len({feature(word) for word in run}) == 4 for feature in features.values()] for run in runs]
    for place, (name, feature) in enumerate(features.items()):
        mine = [feature(word) for word in header]
        print(f"   {name}: header {mine} -> {'all different' if len(set(mine)) == 4 else 'not all different'}; runs at the head of a paragraph with all four different: {sum(row[place] for row in per_run) / len(runs):.1%}")
    any_one = sum(any(row) for row in per_run)
    print(f"   runs at the head of a paragraph in which at least one of the six is all different: {any_one / len(runs):.1%}")

    print("\n6 WRITINGS: the kinds of the first four words")
    for name, words in (("wheel ring 3", header), ("f66r.50", base.letter_off(lines["f66r.50"])[:4]), ("f86v5.7", base.letter_off(lines["f86v5.7"])[:4])):
        print(f"   {name}: {' '.join(words)} -> {' '.join(kind(word) for word in words)} -> {'each once' if each_once(words) else 'not each once'}")
    for ring, written in (("ring 3", base.RING3), ("ring 1", base.RING1), ("ring 4", base.RING4)):
        for run in base.stretches(written):
            for at in range(len(run) - 3):
                four = run[at : at + 4]
                print(f"   {ring}: {' '.join(four)} -> {' '.join(kind(word) for word in four)} -> {'each once' if each_once(four) else 'not each once'}")


def kind(word: str) -> str:
    return base.shape(base.merged_glyphs(word))[1]


def each_once(run: list[str]) -> bool:
    return sorted(kind(word) for word in run) == FOUR


if __name__ == "__main__":
    main()
