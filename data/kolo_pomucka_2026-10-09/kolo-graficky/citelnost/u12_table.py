"""
One table of the runs of u4_breaker: for every unwrapping, form and hands the number of units, how many are
different, the bits a unit of the strict solver from the best language to the worst, the language under which
the solved stream comes nearest to the language itself and by how much it stays above it, and the bits of the
same units in a shuffled order. Reads the files u4_*_run.txt of this folder; counts nothing itself.

Run from anywhere: python3 <this folder>/u12_table.py
"""

from __future__ import annotations

import re
from pathlib import Path

HEAD = re.compile(r"^# form (\w+), hands (\w+)")
NAME = re.compile(r"^## (\w+): (\d+) units, (\d+) different")
SCORE = re.compile(r"^    (\S+)\s+(\d\.\d\d)(?: / (\d\.\d\d))?\s+\((\d\.\d\d)\)")
MIXED = re.compile(r"shuffled order, strict, \S+ (\d\.\d\d)")
BLOCK = re.compile(r"^  against (.+?): bits a unit")


def main() -> None:
    folder = Path(__file__).parent
    print(f"{'unwrapping':<36} {'form':<9} {'hands':<5} {'units':>6} {'diff':>4}  {'strict':<11} {'nearest language, above it by':<34} shuffled")
    for path in sorted(folder.glob("u4_*_run.txt")):
        if "test" in path.name:
            continue
        form = hands = name = block = None
        rows: dict[tuple, list] = {}
        for line in path.read_text().splitlines():
            if found := HEAD.match(line):
                form, hands = found.groups()
            elif found := NAME.match(line):
                name = found.groups()
            elif found := BLOCK.match(line):
                block = found.group(1)
                rows[form, hands, name, block] = [[], None]
            elif (found := SCORE.match(line)) and block:
                language, strict, _, plain = found.groups()
                rows[form, hands, name, block][0].append((float(strict), float(plain), language.split("_")[0]))
            elif (found := MIXED.search(line)) and block:
                rows[form, hands, name, block][1] = found.group(1)
        for (form, hands, (unwrapping, units, different), block), (scores, mixed) in rows.items():
            if not scores:
                continue
            above, language = min((strict - plain, language) for strict, plain, language in scores)
            low, high = min(score for score, _, _ in scores), max(score for score, _, _ in scores)
            kind = "" if block.startswith("letters of") else " [syllables]" if "syllables" in block else " [pairs]"
            print(f"{unwrapping + kind:<36} {form:<9} {hands:<5} {units:>6} {different:>4}  {low:.2f}-{high:.2f}   {language + f' +{above:.2f}':<34} {mixed or '-'}")


if __name__ == "__main__":
    main()
