"""
Do lines that begin with the same letter carry different words? (RemoteFox, 3 Oct 2026)

Lines of paragraph text are put in groups by the first glyph of the line (y, d, s, o, q, ch, sh, k/t, p/f). For
every group: how many lines, and in the words of the line AFTER the first word, the shares of the commonest
endings and cores and of the beginnings qo- and o-, and the mean number of words in the line. Every share is
compared with the same share in all other lines of the same hand; whether the groups differ more than chance is
tested by dealing the first glyphs again among the lines of each page (the words stay where they are) 1000 times.
The same table is printed for a made-up control: the same lines, where the endings of the words after the first
word were changed by a key taken from the first glyph (as a machine keyed by the mark would do), so that one sees
what a difference would look like.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_groups.py
"""

from __future__ import annotations

import numpy
import random
from collections import Counter
from lines import GLYPHS
from label_pages import read
from word_parts import parts

GROUPS = (("y", ("y",)), ("d", ("d",)), ("s", ("s",)), ("o", ("o",)), ("q", ("q",)), ("ch", ("ch",)), ("sh", ("sh",)), ("k, t", ("k", "t")), ("p, f", ("p", "f")))
ENDINGS = ("y", "dy", "edy", "aiin", "ain", "ol", "or", "al", "ar")
CORES = ("-", "k", "t", "ch", "sh")
DEALS = 1000


def main() -> None:
    pages = read()
    for hand in "123":
        lines = [(page.name, line.words) for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith("P") and len(line.words) >= 3]
        print(f"\n  hand {hand}: {len(lines)} lines of three words or more")
        show(lines, random.Random(1))
        print(f"\n  hand {hand}, CONTROL: endings after the first word turned by a key taken from the first glyph")
        show(keyed(lines), random.Random(1))


def group_of(line) -> str | None:
    first = line[0][0]
    return next((name for name, glyphs in GROUPS if first in glyphs), None)


KEYS = [f"-{e}" for e in ENDINGS] + list(CORES) + ["qo-", "o-"]


def vector(line) -> numpy.ndarray:
    out = numpy.zeros(len(KEYS) + 1)
    for w in line[1:]:
        begin, core, ending = parts(w)
        for k, key in enumerate(KEYS):
            out[k] += key == f"-{ending}" or key == core or key == f"{begin}-"
    out[-1] = len(line) - 1
    return out


def profile(vectors: numpy.ndarray) -> numpy.ndarray:
    total = vectors.sum(axis=0)
    return total[:-1] / total[-1]


def distance(vectors: numpy.ndarray, labels: list) -> float:
    total = 0.0
    labels = numpy.array(labels, dtype=object)
    for name, _ in GROUPS:
        mine = labels == name
        if mine.sum() < 15:
            continue
        a, b = profile(vectors[mine]), profile(vectors[~mine])
        total += mine.sum() * ((a - b) ** 2).sum()
    return total


def show(lines, rng: random.Random) -> None:
    labels = [group_of(line) for _, line in lines]
    vectors = numpy.array([vector(line) for _, line in lines])
    print("     group  lines  " + " ".join(f"{k:>6}" for k in KEYS) + "  words")
    print("     all  " + f"{len(lines):>7}  " + " ".join(f"{v:6.0%}" for v in profile(vectors)) + f"  {numpy.mean([len(l) for _, l in lines]):5.1f}")
    for name, _ in GROUPS:
        mine = numpy.array([label == name for label in labels])
        if mine.sum() < 15:
            continue
        print(f"     {name:<5}{mine.sum():>7}  " + " ".join(f"{v:6.0%}" for v in profile(vectors[mine])) + f"  {numpy.mean([len(l) for (_, l), m in zip(lines, mine) if m]):5.1f}")
    real = distance(vectors, labels)
    by_page = {}
    for i, (page, _) in enumerate(lines):
        by_page.setdefault(page, []).append(i)
    beaten = 0
    for _ in range(DEALS):
        dealt = labels[:]
        for idx in by_page.values():
            values = [labels[i] for i in idx]
            rng.shuffle(values)
            for i, v in zip(idx, values):
                dealt[i] = v
        beaten += distance(vectors, dealt) >= real
    print(f"     how much the groups differ from the rest: {real:.3f}; first glyphs dealt again among the lines of the page: as much or more in {beaten} of {DEALS}", flush=True)


def keyed(lines):
    out = []
    shift = {name: k for k, (name, _) in enumerate(GROUPS)}
    for page, line in lines:
        label = group_of(line)
        if label is None:
            out.append((page, line))
            continue
        new = [line[0]]
        for w in line[1:]:
            begin, core, ending = parts(w)
            if ending in ENDINGS:
                ending = ENDINGS[(ENDINGS.index(ending) + shift[label]) % len(ENDINGS)]
            new.append(tuple(GLYPHS.findall(begin.strip("-") + core.strip("-") + ending.strip("-"))))
        out.append((page, new))
    return out


if __name__ == "__main__":
    main()
