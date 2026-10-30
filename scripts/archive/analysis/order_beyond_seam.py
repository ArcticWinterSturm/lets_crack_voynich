"""
How much word order is there beyond the seam, and does undoing the scribe's free variation bring more?

Null that keeps the seam exactly: inside every page the words are permuted only among places whose word has
the same first and the same last glyph. What the text as written has above this null is carried by the
identity of the words, not by their boundary glyphs.
Measures on the first SIZE words: positions per 1000 inside a run of 3 words that occurs twice, and held-out
bits the previous word adds (lines of the text; even lines train, odd lines test).

Voynich by hand, with normalizations added one after another:
  raw EVA -> spaces made regular (majority of gaps with the same two glyphs on each side) -> free variants
  merged (t>k, f>p, sh>ch, cth>ckh, cfh>cph, ii>i, ee>e) -> first and last word of every line dropped.
Every period text: lines of 9 words, pages of 150, the same null with first and last letter.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/order_beyond_seam.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from q_marker import PAGE_HEADER
from lm_gain import read_text
from space_info import gaps
from repeats import covered
from part_attention import gain
from collections import defaultdict
from multiprocessing import Pool

SIZE = 10_000
SHUFFLES = 6
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph", "ii": "i", "iii": "i"}

Page = list[list[tuple[str, ...]]]


def main() -> None:
    hands = voynich()
    print(f"  {'':<46}{'runs of 3: written':>20}{'seam kept':>11}{'line shuffled':>15}{'gain: written':>15}{'seam kept':>11}")
    for hand in ("1", "2", "3"):
        pages = hands[hand]
        steps = [("raw EVA", pages)]
        respaced = respace(pages)
        steps.append(("+ spaces made regular", respaced))
        merged = [[[merge(w) for w in line] for line in page] for page in respaced]
        steps.append(("+ free variants merged", merged))
        steps.append(("+ first and last word of the line dropped", [[line[1:-1] for line in page if len(line) >= 4] for page in merged]))
        for label, text in steps:
            show(f"hand {hand} {label}", measure(text, random.Random(113)))

    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    for name, pick in (("minimum", min), ("5 %", lambda c: sorted(c)[len(c) // 20]), ("median", statistics.median)):
        show(f"{len(rows)} texts, {name}", [pick([r[k] for r in rows]) for k in range(5)])
    excess = sorted(r[0] / max(r[1], 0.1) for r in rows)
    beyond = sorted(r[3] - r[4] for r in rows)
    print(f"  texts: runs written / seam kept: minimum {excess[0]:.2f}, 5 % {excess[len(excess) // 20]:.2f}, median {statistics.median(excess):.2f}; gain written minus seam kept: minimum {beyond[0]:.3f}, 5 % {beyond[len(beyond) // 20]:.3f}, median {statistics.median(beyond):.3f}")


def show(label: str, values: list[float]) -> None:
    print(f"  {label:<46}{values[0]:>20.1f}{values[1]:>11.1f}{values[2]:>15.1f}{values[3]:>15.3f}{values[4]:>11.3f}")


def measure(pages: Page, rng: random.Random) -> list[float]:
    pages = truncate(pages)
    seam = [statistic(seam_shuffle(pages, rng)) for _ in range(SHUFFLES)]
    line = [statistic([[rng.sample(l, len(l)) for l in page] for page in pages]) for _ in range(SHUFFLES)]
    written = statistic(pages)
    return [written[0], statistics.fmean(s[0] for s in seam), statistics.fmean(s[0] for s in line), written[1], statistics.fmean(s[1] for s in seam)]


def truncate(pages: Page) -> Page:
    out, count = [], 0
    for page in pages:
        if count >= SIZE:
            break
        out.append(page)
        count += sum(map(len, page))
    return out


def statistic(pages: Page) -> tuple[float, float]:
    lines = [["".join(w) for w in line] for page in pages for line in page if line]
    flat = [w for line in lines for w in line]
    train = [(a, b) for line in lines[::2] for a, b in zip(line, line[1:])]
    test = [(a, b) for line in lines[1::2] for a, b in zip(line, line[1:])]
    return covered(flat, 3), gain(train, test)


def seam_shuffle(pages: Page, rng: random.Random) -> Page:
    out = []
    for page in pages:
        pools = defaultdict(list)
        for line in page:
            for word in line:
                pools[word[0], word[-1]].append(word)
        for pool in pools.values():
            rng.shuffle(pool)
        out.append([[pools[word[0], word[-1]].pop() for word in line] for line in page])
    return out


def merge(word: tuple[str, ...]) -> tuple[str, ...]:
    out = []
    for glyph in word:
        glyph = MERGE.get(glyph, glyph)
        if glyph == "e" and out and out[-1] == "e":
            continue
        out.append(glyph)
    return tuple(out)


def respace(pages: Page) -> Page:
    votes = defaultdict(lambda: [0, 0])
    for page in pages:
        for line in page:
            for context, space in gaps(line):
                votes[context][int(space)] += 1
    out = []
    for page in pages:
        new_page = []
        for line in page:
            glyphs = [g for w in line for g in w]
            words, current = [], [glyphs[0]]
            for (context, _), glyph in zip(gaps(line), glyphs[1:]):
                if votes[context][1] > votes[context][0]:
                    words.append(tuple(current))
                    current = []
                current.append(glyph)
            words.append(tuple(current))
            new_page.append(words)
        out.append(new_page)
    return out


def voynich() -> dict[str, Page]:
    hands = defaultdict(list)
    hand = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H")
            hands[hand].append([])
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue
        words = [tuple(GLYPHS.findall(w)) for w in tokenize(locus.group(6)) if "?" not in w]
        words = [w for w in words if w]
        if len(words) >= 2:
            hands[hand][-1].append(words)
    return {h: [p for p in pages if p] for h, pages in hands.items()}


def scan(path: Path) -> list[float] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    words = [tuple(w) for w in words[:SIZE]]
    pages = [[words[i : i + 9] for i in range(start, min(start + 150, len(words)), 9)] for start in range(0, len(words), 150)]
    return measure(pages, random.Random(path.stem))


if __name__ == "__main__":
    main()
