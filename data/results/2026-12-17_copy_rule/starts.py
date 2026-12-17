"""Restrict contact pairs to states reachable from a common start."""

from collections import Counter
import argparse
from pathlib import Path
import networkx as nx
from compact import code, usable, LETTERS
from dial import read, save
from arrows import turn


def main(root):
    options = {(h, s): code(h, s) for h in range(1, 69) for s in range(1, 69) if usable(h, s)}
    graph = nx.DiGraph()
    for st, row in options.items():
        for k, (w, t, p, b) in enumerate(row):
            graph.add_edge(st, t, input=LETTERS[k], output=w, change=b)
    cells = read(Path(__file__).resolve().parents[1] / "2026-12-17_return_switch", "cells.tsv")
    starts = {(int(r["inner"]), int(r["outer"])) for r in cells if r["mode"] == "other" and r["zero"] == "0"} & set(
        graph
    )
    assert len(starts) == 751
    labeled = Counter(r["text"] for r in read(root, "pairs.tsv") if r["exact"] == "1")
    counts = Counter(r["text"] for r in read(root, "pairs.tsv"))
    print("most common", labeled.most_common(5))
    hits = {}
    for s, row in options.items():
        hits[s] = {w + " " + x for w, t, _, _ in row for x, _, _, _ in options[t] if w + " " + x in counts}
    assert set(labeled) == set.union(*hits.values())

    def score(states):
        words = set.union(*(hits[s] for s in states))
        return dict(states=len(states), types=len(words), hits=sum(counts[w] for w in words))

    parts = nx.condensation(graph)
    ids = parts.graph["mapping"]
    union = {i: set().union(*(parts.nodes[j]["members"] for j in nx.descendants(parts, i) | {i})) for i in parts}
    for key, states in (
        ("original", union[ids[32, 1]]),
        ("example", union[ids[1, 1]]),
        ("eligible", set.union(*(union[ids[s]] for s in starts))),
        ("all", set(graph)),
    ):
        print(key, score(states))
    sample = [dict(inner=h, outer=s, **score(union[ids[h, s]])) for h, s in sorted(starts)]
    save(root / "start_scores.tsv", sample)
    sizes = sorted(r["hits"] for r in sample)
    print("eligible single starts min median max", sizes[0], sizes[len(sizes) // 2], sizes[-1])
    print("best terminal", max((score(union[i]) for i in parts if parts.out_degree(i) == 0), key=lambda d: d["hits"]))
    diff = 0
    for h, s in union[ids[32, 1]]:
        assert h == 32
        for k, (w, t, p, b) in enumerate(options[h, s]):
            a, j, x, _, _ = turn(s - 1, k)
            diff += int((a + 1, j + 1, x) != (p, t[1], w))
    print("different original actions", diff)
    st, t = next((s, t) for s, t, r in graph.edges(data=True) if r["change"] and ids[s] == ids[t])
    path = [st] + nx.shortest_path(graph, t, st)
    text = ""
    trace = []
    for a, b in zip(path, path[1:]):
        r = graph[a][b]
        text += r["input"]
        trace.append(dict(inner=a[0], outer=a[1], **r, next_inner=b[0], next_outer=b[1]))
    print("cycle", st, text)
    save(root / "cycle.tsv", trace)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
