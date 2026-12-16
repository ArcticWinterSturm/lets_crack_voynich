"""Post hoc. A lower bound for any fixed reordering with the same cuts."""
import csv
from collections import Counter, defaultdict
from itertools import pairwise

from box.wheel import bench_reader as b
from layout import HERE

cells = defaultdict(Counter)
pairs = defaultdict(Counter)
adjacent = []
marked = 0
with (HERE / "words.tsv").open() as stream:
    for row in csv.DictReader(stream, delimiter="\t"):
        w = row["word"]
        path = b.path_of(w)
        if path is None or not b.BENCH.search(w) and len(path) < 3:
            continue
        parts = [b.bands()[band][j] for band, j in zip(b.ROLES[len(path)], path)]
        if b.BENCH.search(w):
            marked += 1
            if any(x[-1] in "ktpf" and y[-1] in "ktpf" for x, y in pairwise(parts)):
                adjacent.append((row["page"], row["line"], w, row["RESET"], row["CARRY"]))
        if len(path) < 3 or parts[0][-1] in "ktpf" or parts[1][-1] not in "ktpf":
            continue
        # The head sets the state, and the next piece is the first middle.
        # Neither the incoming state nor any later action can affect this mark.
        bare = parts[0] + parts[1]
        sign = int(not w.startswith(bare))
        index = 2 * int(row["split"]) + sign
        cells[tuple(parts[:2])][index] += 1
        pairs["".join(parts)][index] += 1

print("marked", marked, "adjacent", adjacent)
for label, counts in [("head and middle", cells), ("entire unmarked group", pairs)]:
    total = sum(sum(c.values()) for c in counts.values())
    floor = sum(min(c[0]+c[2], c[1]+c[3]) for c in counts.values())
    print(label, "groups", total, "minimum errors", floor)
    for k, c in sorted(counts.items(), key=lambda x: -min(x[1].values()) if len(x[1]) == 4 else 0)[:8]:
        print(k, *(c[i] for i in range(4)))

with (HERE / "words.tsv").open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
for fields in [("page",), ("page", "line")]:
    locations = [{tuple(r[f] for f in fields) for r in rows if r["word"] == w} for w in ("cheky", "checkhy")]
    shared = locations[0] & locations[1]
    print("cheky and checkhy", fields, len(shared), sorted(shared))
