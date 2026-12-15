"""Independent forward pass. Follow each of the six orders by its predecessor relation."""

from collections import defaultdict
from pathlib import Path
import sys
from six import ORDERS, table


def main(root):
    edges = defaultdict(list)
    heads = []
    for row in (root / "edges").read_text().splitlines()[1:]:
        start, end, delta, emit = row.split()
        edges[int(start), emit[0]].append((int(end), int(delta), emit))
        if emit.startswith("q"):
            heads.append((int(end), emit))
    masks = []
    for order in ORDERS:
        prev = [int(order[order.index(str(i)) - 1]) - 1 for i in range(1, 5)]
        masks.append(
            [sum(1 << j for j in range(68) if (j - d) % 68 // 17 == prev[j // 17]) for d in range(68)]
        )
    rows = table(root / "manuscript.tsv")
    assert sum(int(r["all"]) for r in rows) == 3945
    assert sum(int(r["odd"]) for r in rows) == 2009
    for r in rows:
        w = r["window"]
        for order, mask in zip(ORDERS, masks):
            front = [defaultdict(int) for _ in range(8)]
            for end, emit in heads:
                if emit.startswith(w) or w.startswith(emit):
                    front[min(7, len(emit))][end] = (1 << 68) - 1
            for i in range(1, 7):
                for state, pos in front[i].items():
                    for end, d, emit in edges[state, w[i]]:
                        if emit.startswith(w[i:]) or w[i:].startswith(emit):
                            front[min(7, i + len(emit))][end] |= ((pos << d) | (pos >> (68 - d))) & mask[d]
            assert bool(front[7]) == bool(int(r["free"]))
            assert any(front[7].values()) == bool(int(r[order])), (w, order)
    print("Forward and backward agree on", len(rows), "manuscript types in all six orders")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
