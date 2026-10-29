"""
The outer disc as a table: for every place of the row, what ring 1 holds over it in each of the four copies.
The same for the inner disc: ring 3 over every item of ring 4. Neither changes when the disc is turned.
"""

import sys

sys.path.insert(0, sys.argv[1])
import wheel

places = [cell["sign"] for cell in wheel.ROW[:17]]
print("OUTER DISC: ring 1 over the row (fixed)")
print(f"{'place':>5} {'row':>5} | " + " | ".join(f"{'copy ' + str(q + 1):<22}" for q in range(4)))
for place in range(17):
    cells = []
    for quarter in range(4):
        cell = wheel.ROW[quarter * 17 + place]
        over = wheel.over_span(wheel.RING1, cell["start"] - 1.0, cell["end"] + 1.0)
        cells.append(" ".join(("[" + i["text"] + "]") if i["kind"] == "mark" else i["text"] for i in over) or ".")
    print(f"{place + 1:>5} {places[place]:>5} | " + " | ".join(f"{c:<22}" for c in cells))

print()
print("OUTER DISC the other way: every item of ring 1 and the row signs under it")
for item in wheel.RING1:
    under = wheel.over_span(wheel.ROW, item["start"], item["end"])
    if not under:
        cell = wheel.at(wheel.ROW, item["middle"], reach=3.5)
        under = [cell] if cell else []
    name = f"[{item['text']}]" if item["kind"] == "mark" else item["text"]
    print(f"  {item['index']:2d} {name:11s} {item['middle']:6.1f}  copy {under[0]['quarter'] + 1 if under else '-'}  " + " ".join(f"{c['sign']}({c['place'] + 1})" for c in under))

print()
print("INNER DISC: ring 3 over ring 4 (fixed)")
for item in wheel.RING4:
    over = wheel.over_span(wheel.RING3, item["start"] - 0.5, item["end"] + 0.5)
    print(f"  {item['index']:2d} {item['text']:8s} {item['middle']:6.1f}  " + " ".join(("[" + i["text"] + "]") if i["kind"] == "mark" else i["text"] for i in over))
