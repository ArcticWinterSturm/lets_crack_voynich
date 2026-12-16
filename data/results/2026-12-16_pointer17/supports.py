"""Verify the frozen event bounds without the syndrome lookup or its elimination routine."""
import csv
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).parent


def read(stem):
    with (HERE/(stem+".tsv")).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def reduce_vector(v, basis):
    for i, row in basis:
        if v[i]:
            v = [(x-v[i]*y) % 17 for x, y in zip(v, row, strict=True)]
    return v


def extend(basis, column):
    v = reduce_vector(column, basis)
    if any(v):
        i = next(i for i, x in enumerate(v) if x)
        inv = pow(v[i], -1, 17)
        basis.append((i, [(x*inv) % 17 for x in v]))


def verify(meta):
    rows = read(meta["system"])
    basis = []
    for key in list(rows[0])[2:]:
        extend(basis, [int(row[key]) % 17 for row in rows])
    assert len(basis) == int(meta["rank"])
    target = reduce_vector([int(row["change"]) for row in rows], basis)
    events = []
    endpoints = {}
    for i, row in enumerate(rows):
        events.append([int(i == j) for j in range(len(rows))])
        page, gap = row["gap"].split("/")
        for endpoint, sign in zip(gap.split("-"), (-1, 1), strict=True):
            endpoints.setdefault((page, endpoint), [0]*len(rows))[i] = sign % 17
    events.extend(v for v in endpoints.values() if v.count(0) == len(rows)-2)
    projected = [reduce_vector(v, basis) for v in events]
    checked = []
    answer = ">3"
    for size in range(4):
        hits = 0
        for support in combinations(projected, size):
            extra = []
            for v in support:
                extend(extra, v)
            hits += not any(reduce_vector(target, extra))
        checked.append(hits)
        if hits:
            answer = str(size)
            break
    assert answer == meta["events"]
    print(meta["system"], len(events), "possible locations, successful supports from zero up", checked)


if __name__ == "__main__":
    for record in read("summary"):
        verify(record)
