"""
Where do the cuts into equal-count quarters fall, ring by ring, and do two rings share them?

For every ring the cut after every quarter of its items (cut N: the start bar is no cell; cut B: the bar is the first cell)
is the middle of the gap between the last item of a quarter and the first of the next. Two rings 'keep step' when their
cuts fall on the same angles. Null: the items of each ring written in another order (every item keeps its width of ink
and the gap after it, the ring keeps its start), so that the cuts land elsewhere.
"""

from __future__ import annotations

import random
import itertools
import tab_common as tc

DRAWS = 5000
RNG = random.Random(1728)


def spans(name: str) -> tuple[float, list[tuple[float, float]]]:
    """
    Start of the ring and, for every item, (width of its ink, gap to the next item).
    """
    items = tc.PACK[name]
    out = []
    for at, item in enumerate(items):
        after = items[(at + 1) % len(items)]
        out.append(((item["end"] - item["start"]) % 360, (after["start"] - item["end"]) % 360))
    return items[0]["start"], out


def cut_angles(start: float, parts: list[tuple[float, float]], per: int, bar: bool) -> list[float]:
    """
    Angles, measured clockwise from the start of the ring, of the three inner cuts into quarters of 'per' cells.
    """
    out, at = [], 0.0
    edges = []
    for width, gap in parts:
        edges.append((at + width, at + width + gap))
        at += width + gap
    for quarter in (1, 2, 3):
        last = quarter * per - 1 - (1 if bar else 0)
        end, following = edges[last]
        out.append((start + (end + following) / 2) % 360)
    return out


def apart(a: float, b: float) -> float:
    return abs((a - b + 180) % 360 - 180)


def main() -> None:
    names = ("row", "ring1", "ring3", "ring4")
    data = {name: spans(name) for name in names}
    real = {}
    print("CUTS INTO EQUAL-COUNT QUARTERS (degrees clockwise from the top; the first cut is the start of the ring)")
    for name in names:
        start, parts = data[name]
        for bar in (False, True):
            if name == "row" and bar:
                continue
            real[(name, bar)] = cut_angles(start, parts, tc.CELLS[name], bar)
            items = tc.PACK[name]
            before = (items[0]["start"] - ((items[0]["start"] - items[-1]["end"]) % 360) / 2) % 360
            angles = [before] + real[(name, bar)]
            widths = [(angles[(at + 1) % 4] - angles[at]) % 360 for at in range(4)]
            print(f"  {name:5} cut {'B' if bar else 'N'}: cuts at " + ", ".join(f"{angle:6.1f}" for angle in angles) + "   quarters wide " + ", ".join(f"{width:5.1f}" for width in widths))
    print()
    print("DO TWO RINGS SHARE THEIR CUTS? Sum of the three distances between matching inner cuts, against rings written in another order.")
    keys = list(real)
    rows = []
    null_cuts = {key: [] for key in keys}
    for _ in range(DRAWS):
        moved = {}
        for name in names:
            start, parts = data[name]
            if name == "row":
                moved[name] = (start, parts)
                continue
            shuffled = parts[:]
            RNG.shuffle(shuffled)
            moved[name] = (start, shuffled)
        for name, bar in keys:
            null_cuts[(name, bar)].append(cut_angles(*moved[name], tc.CELLS[name], bar))
    for one, two in itertools.combinations(keys, 2):
        if one[0] == two[0]:
            continue
        value = sum(apart(a, b) for a, b in zip(real[one], real[two]))
        null = [sum(apart(a, b) for a, b in zip(first, second)) for first, second in zip(null_cuts[one], null_cuts[two])]
        share = sum(draw <= value + 1e-9 for draw in null) / DRAWS
        rows.append((share, value, one, two, sum(null) / DRAWS))
    rows.sort()
    for share, value, one, two, mean in rows:
        print(f"  {one[0]:5} {'B' if one[1] else 'N'} with {two[0]:5} {'B' if two[1] else 'N'}: cuts apart {value:5.1f} deg in sum ({', '.join(f'{apart(a, b):.1f}' for a, b in zip(real[one], real[two]))}); other orders: mean {mean:5.1f}, as close or closer in {share:.4f}")
    lowest = rows[0][0]
    print(f"  {len(rows)} pairs compared; lowest share {lowest:.4f}, times {len(rows)} = {min(1.0, lowest * len(rows)):.3f}")
    print()
    print("GAPS THROUGH WHICH ONE STRAIGHT LINE FROM THE CENTRE CUTS BOTH WORD RINGS (cut N)")
    for quarter in range(4):
        text = []
        low, high = None, None
        for name in ("ring1", "ring3"):
            items = tc.PACK[name]
            first = quarter * tc.CELLS[name]
            a, b = items[first - 1]["end"], items[first]["start"]
            text.append(f"{name} between '{items[first - 1]['text']}' and '{items[first]['text']}': {a:.1f} .. {b:.1f}")
            low = a if low is None else (a if apart(a, low) and ((a - low + 180) % 360 - 180) > 0 else low)
            high = b if high is None else (b if ((b - high + 180) % 360 - 180) < 0 else high)
        common = ((high - low + 180) % 360 - 180)
        print(f"  cut {quarter + 1}: " + "; ".join(text) + f"; common gap {low:.1f} .. {high:.1f} ({common:+.1f} deg{'' if common >= 0 else ', the two gaps miss each other by that much'})")
    print()
    print("WHAT ONE SET OF FOUR LINES GIVES ON EVERY RING (items by their middle)")
    lines = {"lines of the word rings (cut N of ring1 and ring3, mean)": [(apart_mean(real[("ring1", False)][at], real[("ring3", False)][at])) for at in range(3)], "lines of the row quarters": tc.PACK["row_quarter_starts"][1:]}
    starts = {"lines of the word rings (cut N of ring1 and ring3, mean)": apart_mean(307.1, 300.6), "lines of the row quarters": tc.PACK["row_quarter_starts"][0]}
    for label, inner in lines.items():
        edges = [starts[label]] + list(inner)
        print(f"  {label}: " + ", ".join(f"{edge:.1f}" for edge in edges))
        for name in names:
            counts = [0, 0, 0, 0]
            for item in tc.PACK[name]:
                turned = (item["middle"] - edges[0]) % 360
                quarter = sum(turned >= (edge - edges[0]) % 360 for edge in edges[1:])
                counts[quarter] += 1
            print(f"    {name:5}: {counts}")


def apart_mean(a: float, b: float) -> float:
    return (a + ((b - a + 180) % 360 - 180) / 2) % 360


if __name__ == "__main__":
    main()
