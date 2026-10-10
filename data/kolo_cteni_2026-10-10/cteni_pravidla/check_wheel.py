import sys

sys.path.insert(0, sys.argv[1])
import wheel

for word in ("pdaiin", "oteedy", "opchedy", "chap", "chefchy", "shddy", "ypches", "cholpchd", "okedals", "qokeedar", "sair", "tocpheey", "dsholdaiir"):
    print(word, wheel.cut(word), wheel.signs(word))
turn = 107.8
print("turn", turn)
for item in wheel.RING4:
    cell = wheel.row_over(item, turn)
    print(f"  ring4 {item['index']:2d} {item['text']:8s} at {(item['middle'] + turn) % 360:6.1f}  under row", cell and (cell["sign"], cell["quarter"] + 1, cell["middle"]))
for item in wheel.RING3:
    cells = wheel.over_span(wheel.ROW, item["start"] + turn, item["end"] + turn)
    print(f"  ring3 {item['index']:2d} {item['text']:9s} {(item['start'] + turn) % 360:6.1f}-{(item['end'] + turn) % 360:6.1f}  under row", [c["sign"] for c in cells])
