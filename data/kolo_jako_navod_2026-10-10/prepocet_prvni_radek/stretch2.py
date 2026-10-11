"""
Second count for hypothesis 2 of the report prvni_radek: which lines of the book carry a stretch of ring 1,
3 or 4 of the wheel, whole words in the order of the ring (marks passed over, other words of the line may
stand between).

Two rules of 'the same word', both my own:
  strict  the word of the line with the sign in front taken off (corpus layer 'letters'), free forms merged
          (t as k, f as p, sh as ch, benched likewise), a run of e as one e, final edy as ey, o or qo in
          front dropped; equal to the ring word treated the same way
  tail    the same, but the word of the line may carry anything in front: it ends with the ring word
          (ring words of three glyphs or more)
Lines: every locus of the book except f57v. Deal: the words of each ring in a new order (200 deals), the
words of the wheel and the book stay.
"""

from __future__ import annotations

import re
import random
import corpus
from base import pack
from collections import Counter

MERGE = (("cth", "ckh"), ("cfh", "cph"), ("sh", "ch"), ("t", "k"), ("f", "p"))


def normal(word: str) -> str:
    for one, other in MERGE:
        word = word.replace(one, other)
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"edy$", "ey", word)
    return re.sub(r"^(qo|o)(?=.)", "", word)


def longest(order: list[str], positions: dict[str, list[int]], tail: bool) -> tuple[int, int]:
    best, where = 0, -1
    for start in range(len(order)):
        at, run = -1, 0
        for word in order[start:]:
            later = [p for p in positions.get(word, ()) if p > at]
            if not later:
                break
            at, run = later[0], run + 1
        if run > best:
            best, where = run, start
    return best, where


def main() -> None:
    data = pack()
    rings = {name: [normal(i["text"]) for i in data[name] if i["kind"] == "word"] for name in ("ring1", "ring3", "ring4")}
    raw = {name: [i["text"] for i in data[name] if i["kind"] == "word"] for name in ("ring1", "ring3", "ring4")}
    print({name: len(words) for name, words in rings.items()})
    lines: dict[str, list] = {}
    for token in corpus.tokens():
        if token.page != "f57v":
            lines.setdefault(f"{token.page}.{token.locus}", []).append(token)
    print("lines of the book without f57v:", len(lines))
    first_lines = {f"{p[0][0].page}.{p[0][0].locus}" for p in corpus.paragraph_tokens()}
    vocabulary = {w for words in rings.values() for w in words}
    rng = random.Random(11)
    for rule in ("strict", "tail"):
        tail = rule == "tail"
        table: dict[str, dict[str, list[int]]] = {}
        for name, line in lines.items():
            positions: dict[str, list[int]] = {}
            for place, token in enumerate(line):
                word = normal(token.stem if place == 0 else token.written)
                for ring_word in vocabulary:
                    if word == ring_word or (tail and len(ring_word) >= 3 and word.endswith(ring_word)):
                        positions.setdefault(ring_word, []).append(place)
            if positions:
                table[name] = positions
        print(f"=== rule {rule}: lines holding at least one ring word: {len(table)}")
        found = Counter()
        shown = []
        for name, positions in table.items():
            best = (0, -1, "")
            for ring, order in rings.items():
                run, start = longest(order, positions, tail)
                if run > best[0]:
                    best = (run, start, ring)
            found[best[0]] += 1
            if best[0] >= 3:
                shown.append((best[0], name, best[2], best[1]))
        print("  lines by the longest stretch of a ring:", sorted(found.items()))
        for run, name, ring, start in sorted(shown, reverse=True):
            print(f"    {run} words: {name} ({'first line of a paragraph' if name in first_lines else lines[name][0].kind}), {ring} from word {start + 1} ({' '.join(raw[ring][start:start + run])}): {' '.join(t.written for t in lines[name])}")
        from_bar = [(name, longest(order[:], positions, tail)) for name, positions in table.items() for ring, order in rings.items()]
        print("  stretches that start at the first word of a ring (from the bar), two words or more:")
        for name, positions in table.items():
            for ring, order in rings.items():
                at, run = -1, 0
                for word in order:
                    later = [p for p in positions.get(word, ()) if p > at]
                    if not later:
                        break
                    at, run = later[0], run + 1
                if run >= 2:
                    print(f"    {run} words of {ring}: {name} ({'first line of a paragraph' if name in first_lines else lines[name][0].kind}): {' '.join(t.written for t in lines[name][:8])}")
        four, three = [], []
        for _ in range(200):
            dealt = {ring: rng.sample(order, len(order)) for ring, order in rings.items()}
            counts = Counter()
            for name, positions in table.items():
                if len(positions) < 3 and sum(len(v) for v in positions.values()) < 3:
                    continue
                best = max(longest(order, positions, tail)[0] for order in dealt.values())
                counts[min(best, 4)] += 1
            four.append(counts[4])
            three.append(counts[3] + counts[4])
        print(f"  rings dealt anew, 200 deals: lines with four or more in order: mean {sum(four) / 200:.2f}, deals with at least one such line {sum(1 for n in four if n)}; lines with three or more: mean {sum(three) / 200:.2f}, deals with as many as written or more {sum(1 for n in three if n >= sum(v for k, v in found.items() if k >= 3))}")


if __name__ == "__main__":
    main()
