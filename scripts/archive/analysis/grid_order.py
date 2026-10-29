"""
Is the text transposed? Dependence between words in every direction of the grid of lines.

If a plain text was written down the columns, or lines are to be read in another order, the word that
continues a word stands under it (or under it with a shift), not next to it. For the word at line n,
place k and the word at line n+1, place k+d (d from -3 to 3; places counted from the line start and, apart,
from the line end): held-out bits the upper word adds to the lower one, minus the same with the words
shuffled inside every line. Whole words and cores.

Controls on every period text: the text poured into lines of WIDTH words as usual (no transposition), and
the same text written down the columns of blocks of DEPTH lines (the successor stands under the word).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/grid_order.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from extra_letter import read
from word_parts import split
from lm_gain import read_text
from part_attention import gain
from multiprocessing import Pool

SHIFTS = (-3, -2, -1, 0, 1, 2, 3)
WIDTH = 9
DEPTH = 6
SIZE = 10_000
SHUFFLES = 5


def main() -> None:
    paragraphs = read()
    print("  bits the word above (line n, place k) adds to the word at line n+1, place k+shift; above the lines shuffled inside")
    print(f"  {'':<40}" + "".join(f"{s:>8}" for s in SHIFTS))
    for language in ("A", "B"):
        blocks = [p for lang, p in paragraphs if lang == language and len(p) >= 2]
        for label, view in (("whole word", lambda w: "".join(w)), ("core", lambda w: "".join(split(w)[1]))):
            lines = [[[view(w) for w in line] for line in p] for p in blocks]
            for side in ("start", "end"):
                print(f"  {f'Voynich {language}, {label}, from line {side}':<40}" + "".join(f"{v:>8.3f}" for v in profile(lines, side)))

    with Pool(4) as pool:
        texts = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    for index, label in ((0, "texts written along the lines"), (1, "texts written down the columns")):
        for name, pick in (("5 %", lambda c: c[len(c) // 20]), ("median", statistics.median), ("95 %", lambda c: c[-len(c) // 20])):
            print(f"  {f'{len(texts)} {label}, {name}':<40}" + "".join(f"{pick(sorted(t[index][k] for t in texts)):>8.3f}" for k in range(len(SHIFTS))))


def profile(blocks: list[list[list[str]]], side: str) -> list[float]:
    rng = random.Random(73)
    written = measure(blocks, side)
    null = [0.0] * len(SHIFTS)
    for _ in range(SHUFFLES):
        mixed = measure([[rng.sample(line, len(line)) for line in block] for block in blocks], side)
        null = [a + b / SHUFFLES for a, b in zip(null, mixed)]
    return [w - n for w, n in zip(written, null)]


def measure(blocks: list[list[list[str]]], side: str) -> list[float]:
    out = []
    for shift in SHIFTS:
        halves = ([], [])
        for number, block in enumerate(blocks):
            for upper, lower in zip(block, block[1:]):
                a = upper if side == "start" else upper[::-1]
                b = lower if side == "start" else lower[::-1]
                halves[number % 2].extend((a[k], b[k + shift]) for k in range(len(a)) if 0 <= k + shift < len(b))
        out.append(gain(halves[0], halves[1]))
    return out


def scan(path: Path) -> tuple[list[float], list[float]] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    words = words[:SIZE]
    per_block = WIDTH * DEPTH
    along, down = [], []
    for i in range(0, len(words) - per_block + 1, per_block):
        chunk = words[i : i + per_block]
        along.append([chunk[r * WIDTH : (r + 1) * WIDTH] for r in range(DEPTH)])
        down.append([[chunk[c * DEPTH + r] for c in range(WIDTH)] for r in range(DEPTH)])
    return profile(along, "start"), profile(down, "start")


if __name__ == "__main__":
    main()
