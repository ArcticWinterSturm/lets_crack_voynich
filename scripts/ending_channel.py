"""
Is the message in the endings? (RemoteFox, 2 Oct 2026)

The stream of endings, one per word, taken as a channel of its own:
1. order: how much the previous ending helps to guess the next one (held-out bits, bigram over unigram), for
   the stream as written and for the same stream shuffled inside lines; the same two words apart,
2. capacity: bits per word in the ending, and how many are left once the rest of the word, the first glyph of
   the next word and the sheet are known (what could still carry a free message),
3. calibration on every period text: the same order measure for its letter stream (what a hidden text looks
   like) and for the stream of last letters of its words (what grammar looks like).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_channel.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from collections import Counter
from pages import voynich_pages
from word_parts import split
from lm_gain import read_text
from collections import defaultdict
from multiprocessing import Pool

ALPHA = 0.5
GROUPS = {"hand 1": ("1",), "hand 2": ("2",), "hand 3": ("3",), "hands 4 and 5": ("4", "5")}


def main() -> None:
    rng = random.Random(41)
    pages = voynich_pages()
    print(f"  1. order in the stream of endings (held-out bits the previous ending adds; shuffled inside lines = no order)")
    print(f"  {'':<16}{'words':>7}{'neighbours':>12}{'shuffled':>10}{'two apart':>11}{'shuffled':>10}")
    for name, hands in GROUPS.items():
        lines = [[ending(w) for w in line] for p in pages if p.hand in hands for line in p.lines + (p.other if p.hand == "4" else []) if len(line) >= 3]
        shuffled = [rng.sample(line, len(line)) for line in lines]
        print(f"  {name:<16}{sum(map(len, lines)):>7}{gain(lines, 1):>12.3f}{gain(shuffled, 1):>10.3f}{gain(lines, 2):>11.3f}{gain(shuffled, 2):>10.3f}")

    print("\n  2. capacity of the ending (bits per word)")
    print(f"  {'':<16}{'ending alone':>14}{'given the rest of the word':>28}{'+ next first glyph':>20}{'+ sheet':>10}")
    for name, hands in GROUPS.items():
        rows = []
        for p in pages:
            if p.hand not in hands:
                continue
            for line in p.lines:
                for i, w in enumerate(line):
                    prefix, core, _ = split(w)
                    following = line[i + 1][0] if i + 1 < len(line) else "$"
                    rows.append((ending(w), prefix + core, following, (p.quire, p.sheet)))
        cells = [conditional(rows, lambda r: ()), conditional(rows, lambda r: r[1]), conditional(rows, lambda r: (r[1], r[2])), conditional(rows, lambda r: (r[1], r[2], r[3]))]
        print(f"  {name:<16}{cells[0]:>14.2f}{cells[1]:>28.2f}{cells[2]:>20.2f}{cells[3]:>10.2f}   (the last two are held-out estimates and include what the model has not seen)")

    with Pool(4) as pool:
        texts = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    print(f"\n  3. calibration on {len(texts)} texts: held-out bits the previous symbol adds")
    for index, label in ((0, "letters of the text (a hidden text would look like this)"), (1, "last letters of the words (grammar)"), (2, "last letters, words shuffled inside lines of 10")):
        column = sorted(t[index] for t in texts)
        print(f"     {label:<62} 5 % {column[len(column) // 20]:.3f}, median {statistics.median(column):.3f}, 95 % {column[-len(column) // 20]:.3f}, minimum {column[0]:.3f}")


def ending(word: tuple[str, ...]) -> str:
    return "".join(split(word)[2]) or "-"


def gain(lines: list[list[str]], gap: int) -> float:
    """
    Held-out bits per symbol gained by a bigram (at distance `gap`) over the unigram; even lines train, odd lines test.
    """
    train = [(line[i], line[i + gap]) for line in lines[::2] for i in range(len(line) - gap)]
    test = [(line[i], line[i + gap]) for line in lines[1::2] for i in range(len(line) - gap)]
    symbols = {s for pair in train + test for s in pair}
    unigram = Counter(b for _, b in train)
    bigram = defaultdict(Counter)
    for a, b in train:
        bigram[a][b] += 1
    total = sum(unigram.values())
    size = len(symbols)
    cost_unigram = cost_bigram = 0.0
    for a, b in test:
        p_unigram = (unigram[b] + ALPHA) / (total + ALPHA * size)
        row = bigram[a]
        p_bigram = (row[b] + ALPHA * size * p_unigram) / (sum(row.values()) + ALPHA * size)
        cost_unigram -= math.log2(p_unigram)
        cost_bigram -= math.log2(p_bigram)
    return (cost_unigram - cost_bigram) / len(test)


def conditional(rows: list[tuple], key) -> float:
    """
    Held-out bits per word of the ending given the key (even rows train, odd rows test, back-off to the unigram).
    """
    train, test = rows[::2], rows[1::2]
    unigram = Counter(r[0] for r in train)
    total = sum(unigram.values())
    size = len({r[0] for r in rows})
    table = defaultdict(Counter)
    for r in train:
        table[key(r)][r[0]] += 1
    cost = 0.0
    for r in test:
        p_unigram = (unigram[r[0]] + ALPHA) / (total + ALPHA * size)
        row = table.get(key(r), Counter())
        cost -= math.log2((row[r[0]] + ALPHA * size * p_unigram) / (sum(row.values()) + ALPHA * size))
    return cost / len(test)


def scan(path: Path) -> tuple[float, float, float] | None:
    words = read_text(path.stem)
    if len(words) < 12_000:
        return None
    words = words[:12_000]
    rng = random.Random(1)
    lines = [words[i : i + 10] for i in range(0, len(words), 10)]
    letters = [[c for w in line for c in w] for line in lines]
    last = [[w[-1] for w in line] for line in lines]
    return gain(letters, 1), gain(last, 1), gain([rng.sample(line, len(line)) for line in last], 1)


if __name__ == "__main__":
    main()
