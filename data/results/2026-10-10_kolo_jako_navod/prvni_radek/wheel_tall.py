"""
Where the tall signs stand on the wheel f57v: in words and alone, what stands behind them, in which quarter.
Reads the pack of the wheel (isolog/pack.json). Run: python wheel_tall.py
"""

from __future__ import annotations

import re
import json
from pathlib import Path
from collections import Counter

PACK = Path(__file__).resolve().parents[2] / "isolog" / "pack.json"
GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|169v|16\d|17\d|.")
TALL = ("p", "f", "t", "k")
STARTS = [304.3, 44.7, 134.1, 219.1]


def main() -> None:
    pack = json.loads(PACK.read_text())
    print("row quarter starts", pack["row_quarter_starts"][:8])
    row = pack["row"]
    print("\n== the tall places of the row")
    for sign in row:
        if sign["sign"] in ("k", "f", "p", "t", "m", "169v"):
            print(f"  quarter {sign['quarter'] + 1} place {sign['place'] + 1:>2} {sign['sign']:>5} at {sign['middle']:6.1f}")

    print("\n== items of rings 1, 3, 4 with a tall sign")
    print("ring item        kind  middle  q_angle q_count  tall  before  behind")
    before_bench, before_e, total = Counter(), Counter(), Counter()
    by_half = Counter()
    for name in ("ring1", "ring3", "ring4"):
        for item in pack[name]:
            g = GLYPHS.findall(item["text"])
            for i, glyph in enumerate(g):
                if glyph in TALL or re.fullmatch(r"c[ktpf]h", glyph):
                    behind = g[i + 1] if i + 1 < len(g) else "-"
                    before = g[i - 1] if i else "^"
                    half = "f half" if item["quarter_by_row_angle"] in (0, 1) else "p half"
                    print(f"{name[-1]:>4} {item['text']:<11} {item['kind']:<5} {item['middle']:6.1f}  {item['quarter_by_row_angle'] + 1:>6} {item['quarter_by_count'] + 1:>7}  {glyph:>4}  {before:>6}  {behind:>6}   {half}")
                    if item["kind"] == "word":
                        total[glyph] += 1
                        if behind in ("ch", "sh"):
                            before_bench[glyph] += 1
                        if behind == "e":
                            before_e[glyph] += 1
                    if glyph in ("p", "f"):
                        by_half[(glyph, half)] += 1
    print("\n  in words: tall signs", dict(total))
    print("  before a bench:", dict(before_bench), "  before e:", dict(before_e))
    print("  p and f by the half of the row:", dict(by_half))

    print("\n== words that begin with a tall sign")
    for name in ("ring1", "ring3", "ring4"):
        for item in pack[name]:
            if item["kind"] == "word" and item["text"][0] in TALL:
                print(f"  ring {name[-1]} {item['text']:<8} {item['start']:6.1f} to {item['end']:6.1f}  quarter by row angle {item['quarter_by_row_angle'] + 1}, by count {item['quarter_by_count'] + 1}")
    print("  all words by quarter (row angle):", dict(Counter(item["quarter_by_row_angle"] + 1 for name in ("ring1", "ring3", "ring4") for item in pack[name] if item["kind"] == "word")))
    print("  all words by quarter (count):", dict(Counter(item["quarter_by_count"] + 1 for name in ("ring1", "ring3", "ring4") for item in pack[name] if item["kind"] == "word")))

    print("\n== what stands on the ray of the tall places of the row (item whose ink covers the middle of the row sign)")
    for sign in row:
        if sign["sign"] in ("k", "f", "p", "t"):
            under = []
            for name in ("ring1", "ring3", "ring4"):
                hit = [item["text"] for item in pack[name] if covers(item, sign["middle"])]
                under.append(f"{name[-1]}: {hit[0] if hit else '.'}")
            print(f"  quarter {sign['quarter'] + 1} {sign['sign']} at {sign['middle']:6.1f}   " + "   ".join(under))

    print("\n== items of every ring in order with angles (for the pictures)")
    for name in ("ring1", "ring3", "ring4"):
        print(name)
        for item in pack[name]:
            print(f"   {item['index']:>2} {item['text']:<10} {item['kind']:<5} {item['start']:6.1f} {item['middle']:6.1f} {item['end']:6.1f}  qa {item['quarter_by_row_angle'] + 1} qc {item['quarter_by_count'] + 1} qcb {item['quarter_by_count_with_start_bar'] + 1}")


def covers(item: dict, angle: float) -> bool:
    start, end = item["start"], item["end"]
    if start <= end:
        return start <= angle <= end
    return angle >= start or angle <= end


if __name__ == "__main__":
    main()
