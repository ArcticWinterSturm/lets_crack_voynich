"""
The seam table of circular text (loci C and R of the transcription, every page but f57v) laid on the wheel.

Same reading as the model (A): the item before a word (a mark or a word) gives the end, the word has the start that
this table gives most often after that end and before the first glyph of its rest. Beside it the paragraph table of
the model (hands 1, 2, 3). Free variants merged as in the model. FLOOR pairs needed for a judgement.

Run: python3 circle_seam.py
"""

from __future__ import annotations

import json
from collections import Counter

import seamlib as s

RING1 = "[v] saly soeos [vs ar] okees [o d] soefchees [l m] sos okey defo [f o] rkedam [sh] ofol sar ddal yty [s y] daiir otey dshdy dkals oty pchchy [a r] opaiin dal karody [v r] okeey daram qokar okal okal [d o l] shkeal dydas [o k] sher saiin"
RING3 = "daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar [yf] aros [s y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] ar [o] [r] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"


def flat(written: str) -> list[tuple[str, bool]]:
    items, inside = [], False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token in "[]":
            inside = token == "["
            continue
        items.append((token, inside))
    return items


def circle_table() -> dict:
    loci = json.loads((s.HERE / "loci_cache.json").read_text())
    starts: dict[tuple[str, str], Counter] = {}
    pairs = 0
    for row in loci:
        if row["kind"][0] not in "CR" or row["page"] == "f57v":
            continue
        words = [s.glyphs(word) for word in row["words"] if "?" not in word]
        for before, word in zip(words, words[1:]):
            if len(before) > 1 and len(word) > 1:
                start, first = s.shape(word)
                starts.setdefault((before[-1], first), Counter())[start] += 1
                pairs += 1
    print(f"circular text: {pairs} pairs of neighbouring words")
    return starts


def main() -> None:
    circle = circle_table()
    paragraph = s.starts_table(s.text_lines(), "123")
    print("\nthe circle table, the biggest places (end, first glyph of the rest): circle | paragraphs")
    for key, found in sorted(circle.items(), key=lambda item: -sum(item[1].values()))[:26]:
        print(f"   after -{key[0]:3} before {key[1]:3} ({sum(found.values()):4}): {s.top(found, 4):40} | ({sum(paragraph.get(key, Counter()).values()):5}) {s.top(paragraph.get(key, Counter()), 4)}")

    totals = Counter()
    for ring, written in (("1", RING1), ("3", RING3), ("4", RING4)):
        items = flat(written)
        print(f"\nring {ring}")
        for place, (word, is_mark) in enumerate(items):
            glyphs = s.glyphs(word)
            if is_mark or len(glyphs) < 2:
                continue
            before, before_mark = items[place - 1]
            last = s.glyphs(before)[-1]
            circle_fit = s.fits(circle, last, glyphs)
            paragraph_fit = s.fits(paragraph, last, glyphs)
            kind = "mark" if before_mark else "word"
            for name, fit in (("circle", circle_fit), ("paragraph", paragraph_fit)):
                totals[ring, kind, name, fit[0]] += 1
            start, first = s.shape(glyphs)
            mark = lambda fit: "ANO" if fit[0] else "-- " if fit[0] is None else "ne "
            print(f"   after {kind} {before:9} {word:10} start {start:3} before {first:3} | circle {mark(circle_fit)} {circle_fit[1]:4.0%} top {circle_fit[2]:3} of {circle_fit[3]:4} | paragraphs {mark(paragraph_fit)} {paragraph_fit[1]:4.0%} top {paragraph_fit[2]:3} of {paragraph_fit[3]:5}")
    print()
    for name in ("circle", "paragraph"):
        for kind in ("mark", "word"):
            fits = sum(totals[ring, kind, name, True] for ring in "134")
            judged = fits + sum(totals[ring, kind, name, False] for ring in "134")
            per_ring = "  ".join(f"ring {ring}: {totals[ring, kind, name, True]} of {totals[ring, kind, name, True] + totals[ring, kind, name, False]}" for ring in "134")
            print(f"{name} table, word after a {kind}: fits {fits} of {judged}   ({per_ring})")


if __name__ == "__main__":
    main()
