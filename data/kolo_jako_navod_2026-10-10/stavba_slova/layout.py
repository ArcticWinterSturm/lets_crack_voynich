"""
The wheel laid out for looking at how its words are built.

Prints every word of rings 1, 3, 4 cut two ways, the rings as four rows of equal count (the same cell in the
next quarter stands in one column) and, by angle, what stands on the ray of every sign of the row.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/layout.py
"""

from __future__ import annotations

from wheel import ROW, on_ray, pack, run_of_e, shown, start_core_ending, table_by_count, tall


def main() -> None:
    wheel = pack()
    for ring in ("ring1", "ring3", "ring4"):
        print(f"\n== {ring}: words cut as start/core/ending and as front|e|back")
        for item in wheel[ring]:
            if item["kind"] != "word":
                continue
            text = item["text"]
            print(f"  {item['index']:2d} {item['middle']:6.1f}  {text:10s} {'/'.join(start_core_ending(text)):16s} {shown(text):34s} tall={tall(text) or '-':3s} e={run_of_e(text)}")
    for ring in ("ring1", "ring3", "ring4"):
        for bar in (True, False):
            print(f"\n== {ring} as four rows of equal count, {'with' if bar else 'without'} the start bar as a cell")
            rows = table_by_count(wheel[ring], bar)
            width = max(len(row) for row in rows)
            print("     " + " ".join(f"{column:<9d}" for column in range(width)))
            for number, row in enumerate(rows):
                print(f"  Q{number + 1} " + " ".join(f"{cell:<9s}" for cell in row))
    print("\n== by angle: what stands on the ray through the middle of every sign of the row")
    print(f"  {'place':5s} {'sign':5s} | " + " | ".join(f"{'Q' + str(q + 1) + ': ring1 / ring3 / ring4':42s}" for q in range(4)))
    for place in range(17):
        cells = []
        for quarter in range(4):
            sign = wheel["row"][quarter * 17 + place]
            found = [on_ray(wheel[ring], sign["middle"]) for ring in ("ring1", "ring3", "ring4")]
            cells.append(" / ".join(item["text"] if item else "." for item in found))
        print(f"  {place + 1:5d} {ROW[place]:5s} | " + " | ".join(f"{cell:42s}" for cell in cells))


if __name__ == "__main__":
    main()
