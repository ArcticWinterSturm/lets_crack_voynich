"""
The blind reading of the hook sheet set against its key.

hook_sheet.py cut every hook of the f57v wheel (and r and s inside words, as calibration) into numbered tiles in
shuffled order. hook_sheet_calls.json holds what I called the foot of every tile (tail, bowl, unclear) before the
key was opened. Here the calls are set against the reading of the transcription: a tail is the foot of r, a bowl
the foot of s. Beside it the four blind readers of the project (FAKTA I79, data/f57v_hook_shapes_raters.tsv), who
were asked the same of four of the six hook marks of rings 1 and 3.

Run from anywhere: python <this file>
"""

from __future__ import annotations

import json
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
FOOT_OF = {"r": "tail", "r?": "tail", "s": "bowl"}
PROJECT_SHEET = {("ring3", 90.8): "tail, 4 of 4 readers", ("ring1", 96.2): "bowl, 4 of 4", ("ring1", 162.7): "cannot say, 4 of 4", ("ring1", 198.4): "tail, 4 of 4"}


def main() -> None:
    key = json.loads((HERE / "hook_sheet_key.json").read_text())
    calls = json.loads((HERE / "hook_sheet_calls.json").read_text())["calls"]
    kinds = Counter()
    print("tile  where   item                        read  my call   sure  as transcribed  project sheet (I79)")
    for tile in key:
        call, sure = calls[str(tile["tile"])]
        inside = "glyph" in tile["item"]
        agrees = "-" if call == "unclear" else "yes" if call == FOOT_OF[tile["reading"]] else "NO"
        kind = "inside a word (calibration)" if inside else "mark of rings 1 and 3" if tile["where"] in ("ring1", "ring3") else "single sign of ring 4" if tile["where"] == "ring4" else "row"
        kinds[(kind, agrees)] += 1
        project = PROJECT_SHEET.get((tile["where"], round(tile["start"], 1)), "") if not inside and tile["item"] in ("r", "s") else ""
        print(f"{tile['tile']:4d}  {tile['where']:6s}  {tile['item']:26s}  {tile['reading']:4s}  {call:8s}  {sure:4d}  {agrees:14s}  {project}")

    print()
    for kind in ("inside a word (calibration)", "mark of rings 1 and 3", "single sign of ring 4", "row"):
        print(f"{kind:30s} called as transcribed {kinds[(kind, 'yes')]}, against {kinds[(kind, 'NO')]}, unclear {kinds[(kind, '-')]}")


if __name__ == "__main__":
    main()
