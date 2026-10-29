"""
What the strip table gives on the rings of the wheel and on the lines of the example, as exact strings, and in how
many other lines of the book each run of three rests of rings 1, 3 and 4 stands (levels strict and loose).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_wheel_out_run.txt
"""

from __future__ import annotations

import dvoji_base as base
from dvoji_example import rows_of


def main() -> None:
    lines = base.read("clean")
    for where in ("f57v.R1", "f57v.R3", "f57v.R4", "f66r.50", "f66r.51", "f86v5.7", "f86v6.36", "f86v6.40"):
        line = next(line for line in lines if line[0] is not None and line[0].where == where)
        print(f"\n{where}")
        print("   written: " + " ".join(("[" + unit.text + "]") if unit.mark else unit.written for unit in line if unit is not None))
        for level in ("S", "strict", "loose"):
            print(f"   {level:7}: " + " ".join(("[" + unit.text + "]") if unit.mark else base.key(unit.text, level) for unit in line if unit is not None))
    for level in ("strict", "loose"):
        places = rows_of(lines, level)
        print(f"\nruns of three neighbouring words of the rings (no mark between them) that stand in another line, level {level}")
        for ring in ("R1", "R3", "R4"):
            line = next(line for line in lines if line[0] is not None and line[0].where == f"f57v.{ring}")
            judged = found_some = 0
            for at in range(len(line) - 2):
                three = line[at : at + 3]
                if any(unit.mark for unit in three):
                    continue

                judged += 1
                row = tuple(base.key(unit.text, level) for unit in three)
                others = [found for found in places[row] if found[0].page != "f57v"]
                if others:
                    found_some += 1
                    print(f"   ring {ring[1]}: {' '.join(unit.written for unit in three):24} = {' '.join(row):18} in {len(others)} other places: " + "; ".join(f"{found[0].where} (hand {found[0].hand}) {' '.join(unit.written for unit in found)}" for found in others[:5]))
            print(f"   ring {ring[1]}: {found_some} of {judged} runs of three stand elsewhere")


if __name__ == "__main__":
    main()
