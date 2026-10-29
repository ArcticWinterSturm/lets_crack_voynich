"""
Acrostic hypothesis: the message is in the first glyphs of the lines, the rest is filler.

Streams taken down the page (one symbol per line): first glyph of the line; the same without the first lines
of paragraphs; last glyph of the line; first glyph of the paragraph. For each: number of symbols that cover
95 % of the stream, entropy, and the order in it = held-out bits the previous symbol adds, minus the same
with the stream shuffled inside every page.

What a hidden text would look like, on every period text, at the same stream length:
- "letters": a run of its letters with the alphabet merged to as many classes as the Voynich stream has
  (classes filled to match the Voynich symbol frequencies as closely as possible),
- "line initials": the first letters of every 9th word (what the first letters of the lines of an ordinary
  manuscript look like).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/acrostic.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from collections import Counter
from q_marker import PAGE_HEADER
from lm_gain import read_text
from ending_channel import gain
from multiprocessing import Pool

SHUFFLES = 30
PAGE = 12


def main() -> None:
    streams = voynich_streams()
    jobs = []
    print(f"  {'stream':<46}{'symbols':>8}{'for 95 %':>9}{'bits':>6}{'order':>8}")
    for name, pages in streams.items():
        flat = [s for p in pages for s in p]
        counts = Counter(flat)
        running, cover = 0, 0
        for _, c in counts.most_common():
            running += c
            cover += 1
            if running >= 0.95 * len(flat):
                break
        entropy = -sum(c / len(flat) * math.log2(c / len(flat)) for c in counts.values())
        print(f"  {name:<46}{len(flat):>8}{cover:>9}{entropy:>6.2f}{order(pages):>8.3f}")
        jobs.append((name, len(flat), [c / len(flat) for _, c in counts.most_common()]))

    paths = sorted(Path("period").glob("*.txt"))
    with Pool(4) as pool:
        results = [r for r in pool.imap_unordered(scan, [(p, jobs) for p in paths]) if r]
    print(f"\n  order in the same measure, {len(results)} texts (5 % / median / 95 %)")
    for k, (name, size, _) in enumerate(jobs):
        for index, label in ((0, "letters, merged alphabet"), (1, "line initials of an ordinary text")):
            column = sorted(r[k][index] for r in results)
            print(f"  {name:<46}{label:<36}{column[len(column) // 20]:>7.3f} /{statistics.median(column):>7.3f} /{column[-len(column) // 20]:>7.3f}")


def order(pages: list[list[str]]) -> float:
    rng = random.Random(79)
    pages = [p for p in pages if len(p) >= 2]
    null = statistics.fmean(gain([rng.sample(p, len(p)) for p in pages], 1) for _ in range(SHUFFLES))
    return gain(pages, 1) - null


def scan(job: tuple[Path, list]) -> list[tuple[float, float]] | None:
    path, jobs = job
    words = read_text(path.stem)
    if len(words) < 30_000:
        return None
    letters = [c for w in words for c in w]
    counts = Counter(letters)
    out = []
    for _, size, profile in jobs:
        classes = [0.0] * len(profile)
        mapping = {}
        for letter, count in counts.most_common():
            target = max(range(len(profile)), key=lambda i: profile[i] - classes[i])
            mapping[letter] = target
            classes[target] += count / len(letters)
        stream = [mapping[c] for c in letters[:size]]
        initials = [w[0] for w in words[::9][:size]]
        out.append((order(chunks(stream)), order(chunks(initials))))
    return out


def chunks(stream: list) -> list[list]:
    return [stream[i : i + PAGE] for i in range(0, len(stream), PAGE)]


def voynich_streams() -> dict[str, list[list[str]]]:
    streams = {}
    language = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            language = dict(PAGE_VAR.findall(header.group(2))).get("L")
            for name in ("first glyph of the line", "first glyph, lines 2+ of a paragraph", "last glyph of the line", "first glyph of the paragraph", "second glyph of the line"):
                streams.setdefault(f"{language}: {name}", []).append([])
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or language not in ("A", "B"):
            continue
        words = [GLYPHS.findall(w) for w in tokenize(locus.group(6)) if "?" not in w]
        words = [w for w in words if w]
        if not words:
            continue
        first = "<%>" in locus.group(6)
        streams[f"{language}: first glyph of the line"][-1].append(words[0][0])
        streams[f"{language}: last glyph of the line"][-1].append(words[-1][-1])
        if len(words[0]) > 1:
            streams[f"{language}: second glyph of the line"][-1].append(words[0][1])
        if first:
            streams[f"{language}: first glyph of the paragraph"][-1].append(words[0][0])
        else:
            streams[f"{language}: first glyph, lines 2+ of a paragraph"][-1].append(words[0][0])
    return {name: pages for name, pages in sorted(streams.items()) if name[0] in "AB"}


if __name__ == "__main__":
    main()
