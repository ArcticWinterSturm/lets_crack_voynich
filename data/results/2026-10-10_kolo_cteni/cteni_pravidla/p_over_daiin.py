"""
At how many turns of the inner disc do the four f/p cells of the row stand over both d and aiin of ring 4?
And which block positions do it. Usage (from data/): p_over_daiin.py <folder of this script>
"""

import sys

sys.path.insert(0, sys.argv[1])
import wheel

cells = [c for c in wheel.ROW if c["sign"] in ("f", "p")]
hits = []
for step in range(720):
    turn = step / 2
    under = [wheel.ring4_under(c, turn) for c in cells]
    names = {u["text"] for u in under if u}
    if {"d", "aiin"} <= names:
        hits.append(turn)
print(f"{len(hits)} of 720 turns: " + " ".join(str(t) for t in hits))
for name, turn in wheel.BLOCK_TURN.items():
    under = [wheel.ring4_under(c, turn) for c in cells]
    print(name, turn, [(c["sign"], c["quarter"] + 1, u["text"] if u else "_") for c, u in zip(cells, under)])
