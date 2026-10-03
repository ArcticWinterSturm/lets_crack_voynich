"""
Word as a number: do neighbouring words count?

If a word is a number written by slots (beginning, core, ending as digits) and lines hold runs of values,
neighbours that differ in one slot only should step in one direction: a -> b often, b -> a hardly ever.
For adjacent words inside a line that share two of the three parts and differ in the third:
1. how many such pairs there are, against the same lines with the words shuffled,
2. the transitions of the differing part: the share of pairs that go "forward" under the best single order
   of the values (0.5 = no direction, 1 = pure counting), against the same after flipping every pair at
   random,
3. the most lopsided transitions, with counts both ways.
The same for the word under a word (first words of adjacent lines) is not done: the lines differ in length.

Calibration: a text of numbers counting up in Roman numerals with random restarts (pure counting), and
every period text cut crudely (first letter / middle / last two letters).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/increments.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from extra_letter import read
from word_parts import split
from lm_gain import read_text
from multiprocessing import Pool

NAMES = ("beginning", "core", "ending")
FLIPS = 200
MIN_PAIR = 8


def main() -> None:
    rng = random.Random(89)
    paragraphs = read()
    for language in ("A", "B"):
        lines = [[parts(w) for w in line] for lang, p in paragraphs if lang == language for line in p]
        shuffled = [rng.sample(line, len(line)) for line in lines]
        print(f"\n  Voynich {language}: adjacent words that differ in exactly one part")
        for slot in range(3):
            pairs = one_slot(lines, slot)
            null = one_slot(shuffled, slot)
            forward, flipped = direction(pairs, rng)
            print(f"     only the {NAMES[slot]:<10} differs: {len(pairs):>5} pairs (shuffled lines {len(null)}); forward under the best order {forward:.3f} (random direction {flipped[0]:.3f}, 95 % of flips below {flipped[1]:.3f})")
            counts = Counter(pairs)
            lopsided = sorted(((counts[a, b], counts[b, a], a, b) for a, b in counts if counts[a, b] > counts[b, a] and counts[a, b] + counts[b, a] >= MIN_PAIR), key=lambda r: -(r[0] - r[1]) / (r[0] + r[1]) ** 0.5)
            print("        " + "; ".join(f"{a or '∅'}→{b or '∅'} {x}:{y}" for x, y, a, b in lopsided[:9]))

    numbers = []
    value = 1
    for _ in range(4000):
        value = rng.randrange(1, 300) if rng.random() < 0.15 else value + 1
        numbers.append(crude(roman(value)))
    lines = [numbers[i : i + 8] for i in range(0, len(numbers), 8)]
    print("\n  control, Roman numerals counting up:")
    for slot in range(3):
        pairs = one_slot(lines, slot)
        forward, flipped = direction(pairs, rng)
        print(f"     only the {('first letter', 'middle', 'last two')[slot]:<12} differs: {len(pairs):>5} pairs; forward {forward:.3f} (random direction {flipped[0]:.3f})")

    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    print(f"\n  {len(rows)} texts, crude cut, excess of forward over random direction (5 % / median / 95 %); pairs per 1000 words")
    for slot, name in enumerate(("first letter", "middle", "last two")):
        excess = sorted(r[slot][0] for r in rows)
        rate = sorted(r[slot][1] for r in rows)
        print(f"     only the {name:<12} differs: {excess[len(excess) // 20]:.3f} / {statistics.median(excess):.3f} / {excess[-len(excess) // 20]:.3f}; pairs {statistics.median(rate):.1f}")
    for language in ("A", "B"):
        lines = [[crude("".join(w)) for w in line] for lang, p in paragraphs if lang == language for line in p]
        total = sum(map(len, lines))
        cells = []
        for slot in range(3):
            pairs = one_slot(lines, slot)
            forward, flipped = direction(pairs, rng)
            cells.append(f"{forward - flipped[0]:.3f} ({1000 * len(pairs) / total:.1f} pairs per 1000)")
        print(f"     Voynich {language}, crude cut: " + " / ".join(cells))


def parts(word: tuple[str, ...]) -> tuple[str, str, str]:
    prefix, core, ending = split(word)
    return "".join(prefix), "".join(core), "".join(ending)


def crude(word: str) -> tuple[str, str, str]:
    return word[:1], word[1:-2], word[1:][-2:]


def one_slot(lines: list[list[tuple]], slot: int) -> list[tuple[str, str]]:
    others = [i for i in range(3) if i != slot]
    return [(a[slot], b[slot]) for line in lines for a, b in zip(line, line[1:]) if a[slot] != b[slot] and all(a[i] == b[i] for i in others)]


def best_order(pairs: list[tuple[str, str]]) -> float:
    counts = Counter(pairs)
    values = sorted({v for pair in counts for v in pair})
    score = {v: sum(counts[v, o] - counts[o, v] for o in values) for v in values}
    order = sorted(values, key=lambda v: -score[v])
    for _ in range(3):
        for i in range(len(order) - 1):
            if counts[order[i + 1], order[i]] > counts[order[i], order[i + 1]]:
                order[i], order[i + 1] = order[i + 1], order[i]
    rank = {v: i for i, v in enumerate(order)}
    return sum(n for (a, b), n in counts.items() if rank[a] < rank[b]) / max(len(pairs), 1)


def direction(pairs: list[tuple[str, str]], rng: random.Random) -> tuple[float, tuple[float, float]]:
    flips = sorted(best_order([(a, b) if rng.random() < 0.5 else (b, a) for a, b in pairs]) for _ in range(FLIPS))
    return best_order(pairs), (statistics.fmean(flips), flips[int(0.95 * FLIPS)])


def roman(number: int) -> str:
    out = ""
    for value, symbol in ((100, "c"), (90, "xc"), (50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while number >= value:
            out += symbol
            number -= value
    return out


def scan(path: Path) -> list[tuple[float, float]] | None:
    words = read_text(path.stem)
    if len(words) < 10_000:
        return None
    words = words[:10_000]
    rng = random.Random(1)
    lines = [[crude(w) for w in words[i : i + 9]] for i in range(0, len(words), 9)]
    out = []
    for slot in range(3):
        pairs = one_slot(lines, slot)
        if len(pairs) < 30:
            out.append((0.0, 1000 * len(pairs) / len(words)))
            continue
        flips = statistics.fmean(best_order([(a, b) if rng.random() < 0.5 else (b, a) for a, b in pairs]) for _ in range(20))
        out.append((best_order(pairs) - flips, 1000 * len(pairs) / len(words)))
    return out


if __name__ == "__main__":
    main()
