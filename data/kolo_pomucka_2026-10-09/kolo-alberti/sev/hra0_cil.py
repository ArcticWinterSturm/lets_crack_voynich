"""
The target of the play: what the text does at the seam, for hand 1 (who wrote the wheel) and language B.
For every last glyph the first glyphs of the next word, share in per cent and how many times more often
than chance. Nothing is tested; this is the table the wheel is laid against.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sevlib

FIRSTS = ("q", "o", "ch", "sh", "a", "d", "y", "s", "l", "r", "k", "t", "p", "f", "e", "ckh", "cth", "cph", "cfh")


def main() -> None:
    for chosen in ("ruka 1", "podoba B"):
        table = sevlib.seam(chosen)
        print(f"## {chosen}, as written: {table.total} pairs")
        print("first of next:  " + " ".join(f"{first:>7}" for first in FIRSTS))
        total = sum(table.firsts.values())
        print("all words    :  " + " ".join(f"{table.firsts[first] / total * 100:>7.1f}" for first in FIRSTS))
        for last in sevlib.ENDS + ("e", "k", "t", "f", "p"):
            if table.lasts[last] < 20:
                continue
            cells = []
            for first in FIRSTS:
                times = table.times(last, first)
                cells.append(f"{sevlib.share(table, last, first):>4.0f}{sevlib.mark(table, last, first):<3}")
            print(f"after -{last:<3}{table.lasts[last]:>6}:  " + " ".join(cells))
        print()
        print("strong (>=1.3x, expected >= 5) and against (<=0.7x), by last glyph:")
        for last in sevlib.ENDS:
            strong = sorted(((table.times(last, first), first) for first in table.firsts if (table.times(last, first) or 0) >= 1.3), reverse=True)
            against = sorted(((table.times(last, first), first) for first in table.firsts if table.times(last, first) is not None and table.times(last, first) <= 0.7))
            print(f"  -{last}: strong " + ", ".join(f"{first} {times:.1f}x" for times, first in strong) + " | against " + ", ".join(f"{first} {times:.1f}x" for times, first in against))
        print()


if __name__ == "__main__":
    main()
