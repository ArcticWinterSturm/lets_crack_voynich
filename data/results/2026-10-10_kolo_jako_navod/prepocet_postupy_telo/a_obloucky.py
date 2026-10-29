"""
Point (a) of the second count of procedure 3 (the counter): the arcs of every word of every line of f66r and
of the other pages of hand 5, and which lines "tick".

Question: do the lines the report names (f66r.51, 54, 67, 68, the end of 70) tick, and how many lines tick the
same way on the leaf and on other pages of the same hand?
Measure: the arcs of a word (telo.arcs): every e is one; a bench (ch, sh) and a gallows written into a bench
count for two (column "lavice 2") or for nothing (column "lavice 0"). A line ticks in one of three ways, each
written out below: three words in a row by exactly one in one direction ("tri"), four such words ("ctyri"),
stairs to zero or from zero ("schody": four words or more, every step nothing or one in one direction, the
low end is 0 and the high end at least 2). The literal rule of procedure 3 is counted too: a step is allowed
when the count stays or falls by one, and after a word without an arc the next has three.
Null: the words of every line in a new order inside the line (SHUFFLES times); it keeps the words of the line
and so its counts, and loses only their order. A second deal keeps more: the first word of the line stays.
Nothing is merged. Words: the uncertain spaces of the transliteration closed (as the pack of the leaf has
them); the totals are printed for the other cut too.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import telo
import random

LEAF = "f66r"
OTHERS = ("f66v", "f48v", "f57r", "f48r", "f41r", "f41v")
NAMED = ("f66r.51", "f66r.54", "f66r.67", "f66r.68", "f66r.70")
SHUFFLES = 2000
SEED = 20261011
WAYS = ("tri", "ctyri", "schody")


def main() -> None:
    for joined in (True, False):
        lines = telo.raw_lines(joined)
        print(f"# nejisté mezery {'zavřené' if joined else 'jako mezery'}\n")
        for page in (LEAF,) + OTHERS:
            text = [(locus, words) for locus, (name, kind, _, words, _) in lines.items() if name == page and kind.startswith("P") and words]
            if joined:
                listed(page, text)
            for bench in (2, 0):
                summed(page, text, bench)
            print()


def listed(page: str, text: list[tuple[str, list[telo.Word]]]) -> None:
    print(f"## {page}: obloučky slovo po slovu (lavice 2 | lavice 0), a jak řádek tiká")
    for locus, words in text:
        two = [telo.arcs(word, 2) for word in words]
        none = [telo.arcs(word, 0) for word in words]
        named = " <- jmenovaný v hlášení" if locus in NAMED else ""
        print(f"{locus:<9} {' '.join(telo.text_of(word) for word in words)}")
        print(f"{'':<9} lavice 2: {' '.join(map(str, two)):<28} {said(two)}{named}")
        print(f"{'':<9} lavice 0: {' '.join(map(str, none)):<28} {said(none)}")
    print()


def said(counts: list[int]) -> str:
    found = ticks(counts)
    parts = [f"{way}: {' / '.join(' '.join(map(str, counts[start:end])) for start, end in found[way])}" for way in WAYS if found[way]]
    allowed, steps = by_the_rule(counts)
    return "; ".join(parts + [f"pravidlo postupu 3: {allowed} kroků z {steps}"])


def ticks(counts: list[int]) -> dict[str, list[tuple[int, int]]]:
    """
    The stretches of a line that tick, as (start, end) of words: runs by exactly one of three words and more,
    of four and more, and stairs.
    """
    runs = strict_runs(counts)
    return {"tri": [run for run in runs if run[1] - run[0] >= 3], "ctyri": [run for run in runs if run[1] - run[0] >= 4], "schody": stairs(counts)}


def strict_runs(counts: list[int]) -> list[tuple[int, int]]:
    steps = [after - before for before, after in zip(counts, counts[1:])]
    runs = []
    first = 0
    while first < len(steps):
        if abs(steps[first]) != 1:
            first += 1
            continue

        last = first
        while last + 1 < len(steps) and steps[last + 1] == steps[first]:
            last += 1
        if last - first + 1 >= 2:
            runs.append((first, last + 2))
        first = last + 1
    return runs


def stairs(counts: list[int]) -> list[tuple[int, int]]:
    """
    The longest stretches of four words and more in which every step is nothing or one in one direction, the
    low end is 0 and the high end 2 or more; a stretch inside a longer one is left out.
    """
    found = []
    for direction in (-1, 1):
        for start in range(len(counts)):
            end = start + 1
            while end < len(counts) and counts[end] - counts[end - 1] in (0, direction):
                end += 1
            low, high = (counts[end - 1], counts[start]) if direction == -1 else (counts[start], counts[end - 1])
            if end - start >= 4 and low == 0 and high >= 2:
                found.append((start, end))
    return [one for one in found if not any(other != one and other[0] <= one[0] and one[1] <= other[1] for other in found)]


def by_the_rule(counts: list[int]) -> tuple[int, int]:
    allowed = sum(1 for before, after in zip(counts, counts[1:]) if (before > 0 and after in (before, before - 1)) or (before == 0 and after == 3))
    return allowed, len(counts) - 1


def measured(text: list[list[int]]) -> dict[str, int]:
    out = {way: sum(1 for counts in text if ticks(counts)[way]) for way in WAYS}
    out["o jeden dolů"] = sum(1 for counts in text for before, after in zip(counts, counts[1:]) if after == before - 1)
    out["o jeden nahoru"] = sum(1 for counts in text for before, after in zip(counts, counts[1:]) if after == before + 1)
    out["beze změny"] = sum(1 for counts in text for before, after in zip(counts, counts[1:]) if after == before)
    out["kroky podle pravidla"] = sum(by_the_rule(counts)[0] for counts in text)
    out["slov v řadách tří"] = sum(end - start for counts in text for start, end in ticks(counts)["tri"])
    return out


def summed(page: str, text: list[tuple[str, list[telo.Word]]], bench: int) -> None:
    counted = [[telo.arcs(word, bench) for word in words] for _, words in text]
    real = measured(counted)
    steps = sum(len(counts) - 1 for counts in counted)
    rng = random.Random(SEED)
    dealt = {name: [] for name in real}
    kept_first = {name: [] for name in real}
    for _ in range(SHUFFLES):
        for store, keep in ((dealt, 0), (kept_first, 1)):
            shuffled = []
            for counts in counted:
                rest = counts[keep:]
                rng.shuffle(rest)
                shuffled.append(counts[:keep] + rest)
            for name, value in measured(shuffled).items():
                store[name].append(value)

    print(f"### {page}, lavice {bench}: {len(text)} řádků, {sum(map(len, counted))} slov, {steps} kroků")
    for way in WAYS:
        which = [locus.split(".")[1] for (locus, _), counts in zip(text, counted) if ticks(counts)[way]]
        print(f"  {way:<22} {real[way]:>3} řádků z {len(text)} ({' '.join(which) or '-'}); {against(real[way], dealt[way])}; {against(real[way], kept_first[way], 'první slovo drží')}")
    for name in ("o jeden dolů", "o jeden nahoru", "beze změny", "kroky podle pravidla", "slov v řadách tří"):
        print(f"  {name:<22} {real[name]:>3} z {steps if 'slov' not in name else sum(map(len, counted))}; {against(real[name], dealt[name])}; {against(real[name], kept_first[name], 'první slovo drží')}")


def against(real: int, dealt: list[int], name: str = "přeházené pořadí") -> str:
    return f"{name} {sum(dealt) / len(dealt):.1f}, tolik nebo víc v {100 * sum(1 for value in dealt if value >= real) / len(dealt):.1f} %"


if __name__ == "__main__":
    main()
