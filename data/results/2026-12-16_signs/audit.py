"""Enumerate a toy transition matrix and independently tabulate the original sign statistics."""

import csv
import itertools
from fractions import Fraction
from collections import Counter
from collections import defaultdict

from signs import HERE
from signs import TARGETS
from cycles import Graph
from follow import overlap
from box.language import attached


class Replay:
    """Supply one possible path to the sampler."""

    def __init__(self, path: tuple[int, ...]) -> None:
        self.choices = iter(path)

    def randrange(self, n: int) -> int:
        result = next(self.choices)
        assert 0 <= result < n
        return result


def transitions(g: Graph) -> Counter:
    probs = Counter()
    stack = [((v,), (), Fraction(1, len(g.out))) for v in range(len(g.out))]
    while stack:
        path, slots, p = stack.pop()
        v = path[-1]
        if v in path[:-1] or not g.out[v]:
            trial = Graph(g.ends, g.assignment())
            trial.walk(Replay((path[0], *slots)), 1)
            probs[tuple(trial.assignment())] += p
            continue

        for i, edge in enumerate(g.out[v]):
            a, b = g.ends[edge]
            stack.append(((*path, b if v == a else a), (*slots, i), p / len(g.out[v])))

    assert sum(probs.values()) == 1
    return probs


def audit() -> None:
    edges = [(0, 3), (0, 3), (0, 4), (1, 3), (1, 4), (2, 4), (2, 3)]
    kernel = {s: transitions(Graph(edges, list(s))) for s in itertools.product((False, True), repeat=len(edges))}
    assert all(kernel[t][s] == p for s, row in kernel.items() for t, p in row.items())
    print("Exact symmetric transition matrix on", len(kernel), "orientations including parallel edges and sinks")

    for n in range(1, 9):
        for y in range(n + 1):
            for o in range(n + 1):
                overlaps = Counter(sum(i < y for i in c) for c in itertools.combinations(range(n), o))
                assert all(abs(p - overlaps[j] / overlaps.total()) < 1e-12 for j, p in enumerate(overlap(n, y, o)))

    print("Overlap probabilities checked by direct enumeration up to eight sites")
    with (HERE / "sites.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "outside.tsv").open() as f:
        outside = list(csv.DictReader(f, delimiter="\t"))
    index = attached.evidence()
    assert {r["location"] for r in rows} == {k for k, r in index.items() if r["a21"] == "1"}
    assert all(index[r["location"]]["a21"] == "0" and index[r["location"]]["scope"] == "line" for r in outside)
    assert len({r["location"] for r in outside}) == len(outside) == 980
    print("A21 membership and disjoint comparisons checked against the published index")

    with (HERE / "scores.tsv").open() as f:
        scores = list(csv.DictReader(f, delimiter="\t"))
    keys = dict(
        base=["hand", "language", "base"],
        page_end=["page", "right"],
        page_edges=["page", "left", "right"],
        page_base=["page", "base"],
    )
    assert len(scores) == len(keys) * 2 * len(TARGETS)
    for result in scores:
        t = result["target"]
        cells = defaultdict(list)
        for r in rows:
            if r["scope"] == result["scope"]:
                cells[tuple(r[k] for k in keys[result["match"]])].append(r)

        delta = Counter()
        for cell in cells.values():
            delta.update((r["sign"], r[t]) for r in cell)
            a = Counter(r["sign"] for r in cell)
            b = Counter(r[t] for r in cell)
            for x, y in itertools.product(a, b):
                delta[x, y] -= a[x] * b[y] / len(cell)
        assert abs(sum(v * v for v in delta.values()) - float(result["energy"])) < 1e-6
        if result["scope"] == "line" and t == "third" and result["match"] == "base":
            assert max(delta, key=lambda k: abs(delta[k])) == ("y", "o")
            print("Largest third-position residual, y and o", round(delta["y", "o"], 6))
    print("All", len(scores), "energies agree with direct counts including constant cells")


if __name__ == "__main__":
    audit()
