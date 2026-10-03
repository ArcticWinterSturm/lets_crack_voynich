"""
Would a web or square whose rim of endings turns after every word leave a trace? (RemoteFox, 2 Oct 2026)

The device (figure images/mechanismus/m5_sit.svg): a letter is a place in a web of 3 rings and 8 directions, the
ring gives the core of the word and the direction gives the ending read from a rim that turns after every word
by the ending just written. Three measures, the same for the manuscript and for every text of data/period
written with the device:
- what the ending of a word says about the ending of the next word (bits above the same words shuffled in the page),
- what it says about the core of the next word,
- how evenly the endings are used (entropy of the endings over the entropy of a flat choice).
The device is tried with two layouts of the letters (by frequency ring after ring; dealt so that the directions
are used as evenly as the text allows), three rules of turning (the rim moves on by the place of the ending; the
rim is set to the place of the ending; the ending just written is turned to the mark, as in the figure) and
without turning. The run below does the last rule; the others are in docs/log.md.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/rotating_web.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from collections import Counter
from lm_gain import read_text
from label_pages import read
from word_parts import parts

RINGS = 3
DIRECTIONS = 8
WORDS = 12000
PAGE = 300
LINE = 10
SHUFFLES = 20

Pair = tuple[str, str]
Text = list[list[list[Pair]]]


def main() -> None:
    print("  the manuscript, paragraph text")
    manuscript = read()
    for hand in "123":
        text = [[[parts(w)[1:] for w in line.words] for line in page.lines if line.kind.startswith("P")] for page in manuscript.values() if page.hand == hand]
        show(f"hand {hand}", measure(text))
    names = sorted(p.stem for p in Path("period").glob("*.txt"))
    variants = [(layout, rule) for layout in ("by frequency", "even directions") for rule in ("to the mark",)]
    results: dict[tuple[str, str], list[tuple[float, float, float]]] = {v: [] for v in variants}
    for name in names:
        letters = [c for word in read_text(name) for c in word][:WORDS]
        if len(letters) < WORDS:
            continue
        for layout, rule in variants:
            results[layout, rule].append(measure(pages(encode(letters, layout, rule)), 2))
    print(f"\n  {len(results[variants[0]])} texts of data/period written with the web, {WORDS} letters each: median (lowest .. highest)")
    for variant, values in results.items():
        columns = list(zip(*values))
        print(f"   {variant[0]:<16}{variant[1]:<11}" + "   ".join(f"{statistics.median(c):6.3f} ({min(c):6.3f} .. {max(c):6.3f})" for c in columns))


def show(name: str, values: tuple[float, float, float]) -> None:
    print(f"   {name:<27}ending -> next ending {values[0]:6.3f} bits   ending -> next core {values[1]:6.3f} bits   evenness of endings {values[2]:5.2f}")


def measure(text: Text, shuffles: int = SHUFFLES) -> tuple[float, float, float]:
    rng = random.Random(1)
    real = information(text)
    mixed = [information(shuffled(text, rng)) for _ in range(shuffles)]
    endings = Counter(ending for page in text for line in page for _, ending in line)
    total = sum(endings.values())
    entropy = -sum(n / total * math.log2(n / total) for n in endings.values())
    return real[0] - statistics.mean(m[0] for m in mixed), real[1] - statistics.mean(m[1] for m in mixed), entropy / math.log2(len(endings))


def information(text: Text) -> tuple[float, float]:
    to_ending = Counter((a[1], b[1]) for page in text for line in page for a, b in zip(line, line[1:]))
    to_core = Counter((a[1], b[0]) for page in text for line in page for a, b in zip(line, line[1:]))
    return mutual(to_ending), mutual(to_core)


def mutual(joint: Counter) -> float:
    total = sum(joint.values())
    left = Counter()
    right = Counter()
    for (a, b), n in joint.items():
        left[a] += n
        right[b] += n
    return sum(n / total * math.log2(n * total / (left[a] * right[b])) for (a, b), n in joint.items())


def shuffled(text: Text, rng: random.Random) -> Text:
    out = []
    for page in text:
        words = [w for line in page for w in line]
        rng.shuffle(words)
        lines, at = [], 0
        for line in page:
            lines.append(words[at : at + len(line)])
            at += len(line)
        out.append(lines)
    return out


def encode(letters: list[str], layout: str, rule: str) -> list[Pair]:
    ranked = [c for c, _ in Counter(letters).most_common(RINGS * DIRECTIONS)]
    place = {}
    for rank, letter in enumerate(ranked):
        ring, at = divmod(rank, DIRECTIONS)
        if layout == "even directions" and ring % 2:
            at = DIRECTIONS - 1 - at
        if layout == "by frequency":
            ring, at = rank % RINGS, rank // RINGS
        place[letter] = (ring, at)
    words, shift = [], 0
    for letter in letters:
        if letter not in place:
            continue
        ring, direction = place[letter]
        ending = (direction - shift) % DIRECTIONS
        words.append((str(ring), str(ending)))
        if rule == "moves on":
            shift = (shift + ending + 1) % DIRECTIONS
        if rule == "set to":
            shift = ending
        if rule == "to the mark":
            shift = -ending % DIRECTIONS
    return words


def pages(words: list[Pair]) -> Text:
    return [[words[i + j : i + j + LINE] for j in range(0, PAGE, LINE) if words[i + j : i + j + LINE]] for i in range(0, len(words), PAGE)]


if __name__ == "__main__":
    main()
