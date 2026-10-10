"""
The seam rule of I90 used as a rewrite rule on words: for every word that follows a word, the start the text
gives most often after that end and before the first glyph of the rest of the word, next to the start that is
written, and the word without its start.

Lines f66r.50 and f66r.51, the opening of ring 3 of the wheel and line f86v5.7 word by word; then the whole
leaf f66r: how many words inside lines carry the commonest start of their place. The table of starts is the
one of scripts/f57v_mark_readings.py (bucket form, t as k, f as p, sh as ch), hands 1, 2 and 3 together. No
null here: the same count with the words of every line in shuffled order is printed beside it.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> > glue_off_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
import label_pages
from collections import Counter
from f57v_mark_readings import shape
from f57v_mark_readings import glyphs

SHOWN = {
    "f57v, ring 3 from the bar": "daiin otey ofchey shes",
    "f66r.50": "pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals",
    "f86v5.7": "pdaiin qoteedy opchey qopor otol kshdy qopcheey shdar fchcfhy",
    "f66r.51": "sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd",
}
FLOOR = 5
SHUFFLES = 2000
SEED = 20261010


def main() -> None:
    text = corpus.paragraphs(metrics.LAYERS["bucket"] + ("merged",), hands="123")
    starts: dict[tuple[str, str], Counter] = {}
    for paragraph in text:
        for line in paragraph:
            for before, word in zip(line, line[1:]):
                if len(before) > 1 and len(word) > 1:
                    start, first = shape(word)
                    starts.setdefault((before[-1], first), Counter())[start] += 1

    for place, written in SHOWN.items():
        words = [glyphs(word) for word in written.split()]
        print(f"\n{place}: {written}")
        bare = ["".join(words[0])]
        for before, word in zip(words, words[1:]):
            start, first = shape(word)
            found = starts.get((before[-1], first), Counter())
            total = sum(found.values())
            top = ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(3)) if total else "-"
            fits = "fits" if total >= FLOOR and found.most_common(1)[0][0] == start else "few pairs" if total < FLOOR else "no"
            rest = "".join(word)[len(start) :] if start != "nic" else "".join(word)
            bare.append(rest)
            print(f"   after -{before[-1]:3} before {first:3}: written {start:3} | text ({total:4}): {top:34} {fits:9} {''.join(word):10} > {rest}")
        print("   without the starts: " + " ".join(bare))

    leaf = [[glyphs("".join(word)) for word in line.words] for line in label_pages.read()["f66r"].lines if line.kind.startswith("P")]
    real, judged = carried(leaf, starts)
    rng = random.Random(SEED)
    dealt = []
    for _ in range(SHUFFLES):
        mixed = [rng.sample(line, len(line)) for line in leaf]
        dealt.append(carried(mixed, starts)[0])
    print(f"\nleaf f66r, words inside lines: {real} of {judged} carry the commonest start of their place; the words of every line in shuffled order: {sum(dealt) / len(dealt):.1f} on average, at least {real} in {sum(value >= real for value in dealt)} of {SHUFFLES}")


def carried(lines: list[list[tuple[str, ...]]], starts: dict[tuple[str, str], Counter]) -> tuple[int, int]:
    fits = judged = 0
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            start, first = shape(word)
            found = starts.get((before[-1], first), Counter())
            if sum(found.values()) >= FLOOR:
                judged += 1
                fits += found.most_common(1)[0][0] == start
    return fits, judged


if __name__ == "__main__":
    main()
