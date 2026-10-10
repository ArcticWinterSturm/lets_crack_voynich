"""
When the start is taken off as glue, does what is left still tell which glue stood before it?

Text: bucket form, t as k, f as p, sh as ch (the text the seam table was counted on), words that follow a word
in their line. For every such word: the end E of the word before, the start S, the first glyph F of the rest,
and of the rest: the ending (word_parts), the number of e, and the whole rest after its first glyph.
Counted: I(S ; X | E, F) for X = ending, number of e, rest after F: how much the rest tells about the start
once the end before and the first glyph of the rest (the two things the seam table uses) are known. Null: S
shuffled among the words of the same cell (E, F), 40 times; the mean and spread are printed, and the excess
in bits. For scale: I(S ; E | F), what the end before tells about the start given F (the seam itself).

Also the plainest form of the question: of the words with the rest keedy, kedy, kal, kar, kaiin, chedy,
aiin, ol, the share written with qo, with o and with nothing after -y and after -n, -r.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > rest_knows_glue_run.txt
"""

from __future__ import annotations

import math
import corpus
import common
import random
import metrics
import word_parts
from collections import Counter

SEED = 20261010
DEALS = 40


def main() -> None:
    rng = random.Random(SEED)
    for hands in ("23", "1"):
        text = corpus.paragraphs(metrics.LAYERS["bucket"] + ("merged",), hands=hands)
        rows = []
        for paragraph in text:
            for line in paragraph:
                for before, word in zip(line, line[1:]):
                    if len(before) < 2 or len(word) < 2:
                        continue
                    start, core, ending = word_parts.split(word)
                    rest = core + ending
                    if not rest:
                        continue
                    rows.append((before[-1], "".join(start) or "nic", rest[0], "".join(ending) or "-", str(sum(glyph == "e" for glyph in rest)), "".join(rest[1:])))
        print(f"\n######## hands {hands}: {len(rows)} words that follow a word")
        seam = conditional([(row[1], row[0], (row[2],)) for row in rows])
        print(f"   for scale, the seam: I(start ; end before | first glyph of rest) = {seam:.3f} bit")
        for label, column in (("ending of the word", 3), ("number of e", 4), ("whole rest after its first glyph", 5)):
            triples = [(row[1], row[column], (row[0], row[2])) for row in rows]
            real = conditional(triples)
            dealt = []
            cells: dict[tuple, list[int]] = {}
            for place, (_, _, cell) in enumerate(triples):
                cells.setdefault(cell, []).append(place)
            for _ in range(DEALS):
                mixed = list(triples)
                for places in cells.values():
                    values = [triples[place][0] for place in places]
                    rng.shuffle(values)
                    for place, value in zip(places, values):
                        mixed[place] = (value,) + triples[place][1:]
                dealt.append(conditional(mixed))
            mean = sum(dealt) / len(dealt)
            spread = (sum((value - mean) ** 2 for value in dealt) / len(dealt)) ** 0.5
            print(f"   I(start ; {label} | end before, first glyph of rest) = {real:.3f} bit; start shuffled inside the cell {mean:.3f} +- {spread:.3f}; excess {real - mean:.3f} bit ({(real - mean) / max(spread, 1e-9):.0f} spreads)")
        print("   the same rest after -y and after -n, -r: share of qo / o / nothing / other")
        by_rest: dict[tuple[str, str], Counter] = {}
        for end, start, first, _, _, tail in rows:
            group = "y" if end == "y" else "n,r" if end in "nr" else None
            if group:
                by_rest.setdefault((first + tail, group), Counter())[start] += 1
        for rest in ("keedy", "kedy", "keey", "kal", "kar", "kain", "chedy", "ain", "ol", "aly"):
            shown = []
            for group in ("y", "n,r"):
                found = by_rest.get((rest, group), Counter())
                total = sum(found.values())
                if total:
                    shown.append(f"after -{group} ({total}): qo {found['qo'] / total:.0%}, o {found['o'] / total:.0%}, nothing {found['nic'] / total:.0%}, d {found['d'] / total:.0%}")
            print(f"      {rest:6} " + "   ".join(shown))


def conditional(triples: list[tuple[str, str, tuple]]) -> float:
    """
    I(A ; B | C) in bits for triples (a, b, c).
    """
    total = len(triples)
    joint = Counter(triples)
    with_a = Counter((a, c) for a, _, c in triples)
    with_b = Counter((b, c) for _, b, c in triples)
    alone = Counter(c for _, _, c in triples)
    value = 0.0
    for (a, b, c), times in joint.items():
        value += times / total * math.log2(times * alone[c] / (with_a[a, c] * with_b[b, c]))
    return value


if __name__ == "__main__":
    main()
