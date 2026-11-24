"""
The table of the limits of S10a: every text of meze_battery_limits.py on each path, read or not by the battery under
the families' null (`words`) and under its default (`dealt`), and what the reader `letters` says.

Run from data/:
  ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_limits_table.py results/2026-11-24_battery_limits/battery_limits_run.txt > results/2026-11-24_battery_limits/limits_table_run.txt
"""

from __future__ import annotations

import sys
import json
import math
from pathlib import Path

ORDER = (
    "prose",
    "abbrev",
    "contract",
    "recipe",
    "syll60",
    "syll200",
    "nomen50",
    "nomen200",
    "hungarian",
    "oldczech",
    "cuman",
    "noise",
)


def main() -> None:
    found: dict[tuple[str, str], dict] = {}
    path = ""
    for name in sys.argv[1:]:
        for line in Path(name).read_text().splitlines():
            if line.startswith("battery_limits: path "):
                path = line.split()[2].rstrip(",").split("_")[0]
            head, _, body = line.partition(": ")
            if head in ORDER and body.startswith("{"):
                found[(path, head)] = json.loads(body)
    print(
        "substitution path: his four pages' lines, ~4000 places a text; z of C (solver's Latin) and E (letters in Latin forms); read = both z >= 5"
    )
    print(
        f"{'text':10s} | {'null words (families)':32s} | {'null dealt (default)':32s} | {'A best language (dealt)':24s} | reader letters: beyond, back"
    )
    for text in ORDER:
        one = found.get(("substitution", text))
        if one is None:
            print(f"{text:10s} | (missing)")
            continue
        words, dealt, reader = one["words_null"], one["dealt_null"], one.get("reader", {})
        best = dealt["battery"].get("A_best", [None, float("nan")])
        print(
            f"{text:10s} | {cell(words):32s} | {cell(dealt):32s} | {dealt['language']:12s} z {best[1]:6.1f}  | "
            f"{reader.get('beyond', float('nan')):+.3f}, {reader.get('back', float('nan')):.3f}"
        )
    print("\nwhat the solver reads (null words run), first 150 letters:")
    for text in ORDER:
        one = found.get(("substitution", text))
        if one is not None:
            print(f"  {text:10s} {one['words_null']['latin'][:150]}")
    print("\nround_trip path (planted member, his four pages' shape, null words):")
    for text in ORDER:
        one = found.get(("round", text))
        if one is None:
            continue
        print(
            f"{text:10s} | trip back {one['trip_back']:.3f}, parsed {one['parsed']:.3f}, pages back {one['pages_back']:.3f} | {cell(one['words_null'])} | {one['words_null']['latin'][:120]}"
        )


def cell(judged: dict) -> str:
    tests = judged["battery"]
    c, e = tests["C_latin"], tests["E_covered"]
    return f"{'READ' if judged['read'] else 'no  '} C z {fz(c[1])} E {e[0]:.2f} z {fz(e[1])}"


def fz(value: float) -> str:
    return f"{value:7.1f}" if not math.isnan(value) else "    nan"


if __name__ == "__main__":
    main()
