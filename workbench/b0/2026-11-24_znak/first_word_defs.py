"""
Why two probes disagree on the first word of a line. line_start_runs.py (this branch): among the RUNS of e between
k / t and o / y / d, the share of runs of 2+ in the first word of a LINE minus all other words; B +0.146. meze_e_run.py
(workbench/b0/2026-11-24_meze, not touched here): among the WORDS with k / t, the share whose first k / t is followed
by 2+ units e (0 counts), first word of a PART of a line (word.part) minus the inner words (not first, not last);
B +0.029. Here one difference is changed at a time on the same text, each with the same null (the words of every
line or part in another order, NULL draws), and the share by place in the line.

Steps     D0 line_start_runs: runs after k/t before o/y/d, lines, first vs all others
          D1 every run right after k/t (any unit after it)
          D2 D1, first vs the inner words (the last one out)
          D3 D2, parts of lines instead of lines
          D4 meze_e_run: words with k/t, run after the FIRST k/t, 0 counts, parts, first vs inner
          D4' D4 among the words whose run is 1+ (a zero run left out)
Units     canon (box.sources, word.readings()[0]); `ch` a unit, not `e e`; a bench `ckh` / `cth` is not k / t.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_znak/first_word_defs.py
"""

from __future__ import annotations

import random
import collections

import numpy as np

from box import sources

NULL = 200
SEED = 24_11_17
GALLOWS = ("k", "t")
AFTER = ("o", "y", "d")
STEPS = ("D0", "D1", "D2", "D3", "D4", "D4'")
EXAMPLES = 12


def main() -> None:
    rng = random.Random(SEED)
    texts = {"ZL B": sources.pages("zl", language="B"), "ZL A": sources.pages("zl", language="A"), "his pages": sources.pages(only=frozenset(sources.read_pages()))}
    print(sources.banner(*texts.values()))
    for name, text in texts.items():
        by_line = [[tuple(w.readings()[0]) for w in line] for line in text.lines()]
        by_part = parts_of(text)
        print(f"\n===== {name}: {len(by_line)} lines, {len(by_part)} parts")
        for step in STEPS:
            groups = by_part if step in ("D3", "D4", "D4'") else by_line
            value, places, n = statistic(groups, step)
            null = [statistic(shuffled(groups, rng), step)[0] for _ in range(NULL)]
            mean, sd = float(np.mean(null)), float(np.std(null))
            print(f"  {step:3} first - others {value:+.3f}  shuffled {mean:+.3f} +- {sd:.3f}  z {(value - mean) / sd:+.1f}  ({n} items)   share 2+ by place 1..6: {places}")
        if name == "ZL B":
            print_examples(text)


def statistic(groups: list[list[tuple[str, ...]]], step: str) -> tuple[float, str, int]:
    items = []
    for words in groups:
        for index, units in enumerate(words):
            for y in values(units, step):
                items.append((index, len(words), y))
    first = [y for i, n, y in items if i == 0]
    if step in ("D0", "D1"):
        others = [y for i, n, y in items if i > 0]
    else:
        others = [y for i, n, y in items if 0 < i < n - 1]
    by_place = collections.defaultdict(list)
    for i, n, y in items:
        by_place[min(i, 5)].append(y)
    places = " ".join(f"{np.mean(by_place[p]):.2f}" for p in range(6) if by_place[p])
    return float(np.mean(first) - np.mean(others)), places, len(items)


def values(units: tuple[str, ...], step: str) -> list[float]:
    """y (1 for a run of 2+) of every item the step counts in a word."""
    if step in ("D4", "D4'"):
        for at, unit in enumerate(units):
            if unit in GALLOWS:
                run = run_from(units, at + 1)
                return [] if step == "D4'" and run == 0 else [float(run >= 2)]
        return []

    out = []
    for at, unit in enumerate(units):
        if unit in GALLOWS:
            run = run_from(units, at + 1)
            following = units[at + 1 + run] if at + 1 + run < len(units) else "$"
            if run and (step != "D0" or following in AFTER):
                out.append(float(run >= 2))
    return out


def run_from(units: tuple[str, ...], at: int) -> int:
    run = 0
    while at + run < len(units) and units[at + run] == "e":
        run += 1
    return run


def parts_of(text) -> list[list[tuple[str, ...]]]:
    out = []
    for line in text.lines():
        by_part: dict[int, list] = collections.defaultdict(list)
        for w in line:
            by_part[w.part].append(tuple(w.readings()[0]))
        out += [words for words in by_part.values() if words]
    return out


def shuffled(groups: list[list[tuple[str, ...]]], rng: random.Random) -> list[list[tuple[str, ...]]]:
    return [rng.sample(words, len(words)) for words in groups]


def print_examples(text) -> None:
    """First words of lines in B where the two definitions part: a first k/t with no run (D4 counts 0, D0 skips)."""
    print(f"\n  first words of lines in ZL B with k/t that D0 and D4 see differently (first {EXAMPLES})")
    shown = 0
    for line in text.lines():
        w = line[0]
        units = tuple(w.readings()[0])
        d0 = values(units, "D0")
        d4 = values(units, "D4")
        if d4 and d0 != d4:
            print(f"    {w.locus:10} {w.written:14} D0 {d0 or 'not counted'}  D4 {d4}")
            shown += 1
            if shown == EXAMPLES:
                break
    first = [tuple(line[0].readings()[0]) for line in text.lines()]
    inner = [tuple(w.readings()[0]) for line in text.lines() for w in line[1:-1]]
    for label, words in (("first words", first), ("inner words", inner)):
        with_gallows = [u for u in words if any(x in GALLOWS for x in u)]
        zero = sum(1 for u in with_gallows if values(u, "D4") == [0.0] and run_from(u, next(k for k, x in enumerate(u) if x in GALLOWS) + 1) == 0)
        print(f"    {label}: {len(with_gallows)} with k/t, of them {zero} ({zero / len(with_gallows):.2f}) with no e right after the first k/t")


if __name__ == "__main__":
    main()
