"""
Does the count go with the page? And do the two counts (run of e, strokes of i) go together?

For every page of paragraph text: the share of ee among e and ee, counted against what the kinds of its words
(sign before the run, back) would give anywhere in the same hand; the share of aiin among ain and aiin; the share
of the forms with strokes among ar, air, aiir. Then the correlation of the page values, by hand, and the same by
sheet. Raw EVA, nothing merged.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter, defaultdict

import label_pages
from count_table import A_FAMILY, cut, glyph_end, join

FLOOR = 12


def main() -> None:
    pages = label_pages.read()
    for hands in (("1",), ("2",), ("3",), ("2", "3")):
        chosen = [page for page in pages.values() if page.hand in hands]
        text = {page.name: [[join(word) for word in line.words] for line in page.lines if line.kind.startswith("P")] for page in chosen}
        sheets = {page.name: page.sheet for page in chosen}
        rates = kind_rates([line for lines in text.values() for line in lines])
        print(f"\n================ hand {'+'.join(hands)}: {len(text)} pages")
        for unit_name, unit in (("page", {name: name for name in text}), ("sheet", sheets)):
            grouped = defaultdict(list)
            for name, lines in text.items():
                grouped[unit[name]].extend(lines)
            rows = {key: measures(lines, rates) for key, lines in grouped.items()}
            report(unit_name, rows)


def kind_rates(lines: list[list[str]]) -> dict[tuple[str, str], float]:
    counts = defaultdict(Counter)
    for line in lines:
        for word in line:
            parts = cut(word)
            if parts and parts[1] in (1, 2):
                counts[glyph_end(parts[0]), parts[2]][parts[1]] += 1
    return {kind: found[2] / (found[1] + found[2]) for kind, found in counts.items()}


def measures(lines: list[list[str]], rates: dict[tuple[str, str], float]) -> dict[str, tuple[float, int]]:
    doubled = expected = runs = 0
    gallows_two = gallows_all = bench_two = bench_all = 0
    strokes = Counter()
    for line in lines:
        for word in line:
            parts = cut(word)
            if parts and parts[1] in (1, 2):
                kind = (glyph_end(parts[0]), parts[2])
                doubled += parts[1] == 2
                expected += rates[kind]
                runs += 1
                if kind[0] in ("k", "t"):
                    gallows_two += parts[1] == 2
                    gallows_all += 1
                if kind[0] in ("ch", "sh"):
                    bench_two += parts[1] == 2
                    bench_all += 1
            found = A_FAMILY.match(word)
            if found:
                strokes[found.group(3), len(found.group(2))] += 1

    out = {}
    out["ee over expected"] = ((doubled - expected) / runs if runs else 0.0, runs)
    out["ee after k,t"] = (gallows_two / gallows_all if gallows_all else 0.0, gallows_all)
    out["ee after ch,sh"] = (bench_two / bench_all if bench_all else 0.0, bench_all)
    n_all = strokes["n", 1] + strokes["n", 2]
    out["aiin of ain+aiin"] = (strokes["n", 2] / n_all if n_all else 0.0, n_all)
    r_all = strokes["r", 0] + strokes["r", 1] + strokes["r", 2]
    out["air,aiir of ar.."] = ((strokes["r", 1] + strokes["r", 2]) / r_all if r_all else 0.0, r_all)
    return out


def report(unit_name: str, rows: dict[str, dict[str, tuple[float, int]]]) -> None:
    names = list(next(iter(rows.values())))
    print(f"\n-- by {unit_name}: correlation of the values (units with at least {FLOOR} words in both measures), number of units, share of 2000 shuffles as far from zero")
    rng = random.Random(1)
    for i, first in enumerate(names):
        for second in names[i + 1 :]:
            pairs = [(row[first][0], row[second][0]) for row in rows.values() if row[first][1] >= FLOOR and row[second][1] >= FLOOR]
            if len(pairs) < 6:
                continue
            found = correlation(pairs)
            ys = [y for _, y in pairs]
            far = 0
            for _ in range(2000):
                rng.shuffle(ys)
                far += abs(correlation(list(zip((x for x, _ in pairs), ys)))) >= abs(found)
            print(f"{first:>18} x {second:<18} r {found:+.2f}   units {len(pairs):3d}   shuffles {far / 20:5.1f} %")

    if unit_name == "sheet":
        print("\n-- the sheets: ee after k,t | ee after ch,sh | aiin of ain+aiin | air,aiir (value and number of words)")
        for key, row in sorted(rows.items()):
            if row["ee after k,t"][1] >= FLOOR:
                print(f"{key:>6}  " + "  ".join(f"{100 * row[name][0]:5.1f} % ({row[name][1]:3d})" for name in names[1:]))


def correlation(pairs: list[tuple[float, float]]) -> float:
    n = len(pairs)
    mean_x = sum(x for x, _ in pairs) / n
    mean_y = sum(y for _, y in pairs) / n
    cov = sum((x - mean_x) * (y - mean_y) for x, y in pairs)
    var_x = sum((x - mean_x) ** 2 for x, _ in pairs)
    var_y = sum((y - mean_y) ** 2 for _, y in pairs)
    return cov / math.sqrt(var_x * var_y) if var_x and var_y else 0.0


if __name__ == "__main__":
    sys.exit(main())
