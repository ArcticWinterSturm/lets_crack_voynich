"""
Prints the wheel as tables of buckets: every ring cut into four quarters three ways, the angles where the cuts fall,
and which row places lie over a cell.
"""

from __future__ import annotations

import tab_common as tc


def main() -> None:
    row = tc.PACK["row"]
    print("ROW: 4 x 17, the same 17 signs in every quarter")
    for quarter in range(4):
        cells = row[quarter * 17:(quarter + 1) * 17]
        width = (cells[-1]["end"] - cells[0]["start"]) % 360
        print(f"  Q{quarter + 1} ink {cells[0]['start']:6.1f} .. {cells[-1]['end']:6.1f} ({width:5.1f} deg): " + " ".join(cell["sign"] for cell in cells))
    starts = tc.PACK["row_quarter_starts"]
    print("  quarter edges of the row (middle of the gap):", starts, "widths", [round((starts[(at + 1) % 4] - starts[at]) % 360, 1) for at in range(4)])
    print()
    for name in tc.RING_NAMES:
        items = tc.ring(name)
        print(f"{name.upper()}: {len(items)} items = 4 x {tc.CELLS[name]} - 1; words {sum(item['kind'] == 'word' for item in items)}, marks {sum(item['kind'] == 'mark' for item in items)}")
        for how in tc.CUTS:
            quarters = tc.cut(name, how)
            print(f"  cut {how}: sizes {[len(quarter) for quarter in quarters]}")
            edges = []
            for at, quarter in enumerate(quarters):
                real = [item for item in quarter if item is not None]
                before = quarters[at - 1][-1]
                gap_from = before["end"] if before is not None else real[0]["start"]
                edge = (gap_from + ((real[0]["start"] - gap_from) % 360) / 2) % 360
                edges.append(edge)
            for at, quarter in enumerate(quarters):
                width = (edges[(at + 1) % 4] - edges[at]) % 360
                print(f"    Q{at + 1} from {edges[at]:6.1f} ({width:5.1f} deg wide): " + " ".join(f"{cell}" for cell in tc.texts([quarter])[0]))
            if how != "A":
                print("    cell by cell (columns of the table):")
                size = max(len(quarter) for quarter in quarters)
                for cell in range(size):
                    column = [tc.texts([quarter])[0][cell] if cell < len(quarter) else "-" for quarter in quarters]
                    print(f"      c{cell:<2} " + "  ".join(f"{text:<10}" for text in column))
        print()
    print("WHICH ROW PLACES LIE OVER A CELL when a quarter of n cells is laid under the 17 places of the row (cell c covers c/n .. (c+1)/n of the quarter; place p sits at (p+0.5)/17):")
    for name in tc.RING_NAMES:
        size = tc.CELLS[name]
        line = []
        for cell in range(size):
            over = [tc.ROW_SIGNS[place] for place in range(17) if cell <= (place + 0.5) / 17 * size < cell + 1]
            line.append(f"c{cell}:{'+'.join(over)}")
        print(f"  {name} ({size} cells): " + "  ".join(line))
    print()
    print("COUNTS MOD 4 if the joined marks are split into single signs:")
    for name in tc.RING_NAMES:
        items = tc.ring(name)
        joined = [item["text"] for item in items if item["kind"] == "mark" and len(tc.glyphs(item["text"])) > 1]
        split = len(items) + sum(len(tc.glyphs(text)) - 1 for text in joined)
        print(f"  {name}: {len(items)} items as read (mod 4 = {len(items) % 4}); joined marks {joined}; all split: {split} (mod 4 = {split % 4})")


if __name__ == "__main__":
    main()
