"""
What the opponent counts with: ring 4 of f57v in its order with the angles, the row, and the two leaves with
the sign before each line and the gallows of the line. Nothing is judged here.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import oplib


def main() -> None:
    wheel = oplib.build_wheel()
    for name in (oplib.INNER, oplib.ROW, oplib.THIRD, oplib.OUTER):
        items = wheel.standing(name)
        print(f"{name}: {len(items)} items")
        print("  " + "  ".join(f"{item.shown}@{item.start:.0f}-{item.end:.0f}" for item in items))

    for title, leaf in (("f66r", oplib.f66r()), ("f49v", oplib.f49v())):
        print(f"\n{title}")
        for line in leaf:
            tally = oplib.gallows_of(line.words)
            k, t = oplib.k_and_t(line.words)
            said = " ".join(f"{name}{count}" for name, count in tally.items() if count)
            print(f"  {line.number:>2} P{line.paragraph}.{line.place:<2} {line.sign:<4} t {t}/{k + t:<2} {said:<24} | {' '.join(line.words)}")


if __name__ == "__main__":
    main()
