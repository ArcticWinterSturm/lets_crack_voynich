"""Finite comparison of two starts of a variable length finite-state writer."""

from collections import defaultdict, deque
from itertools import combinations
from functools import lru_cache
import sys
from pathlib import Path
import networkx as nx

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_twospokes"))
from writer_test import build, configs, encode, save, decode


def residual(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]:
        i += 1
    return x[i:], y[i:]


def transitions(table, node, split):
    """Advance the lagging message. At a shared boundary advance both."""
    s, t, x, y = node
    left = [("", (x, s, 0, 0))] if x else table[s].items()
    right = [("", (y, t, 0, 0))] if y else table[t].items()
    for a, (u, j, *_) in left:
        for b, (v, k, *_) in right:
            if u == v:
                yield (j, k, "", ""), a, b
            elif not split:
                if u.startswith(v):
                    yield (j, k, u[len(v) :], ""), a, b
                elif v.startswith(u):
                    yield (j, k, "", v[len(u) :]), a, b


class Compare:
    def __init__(self, table, split, extra=()):
        self.table = table
        self.split = split
        self.roots = {(s, t): (s, t, "", "") for s, t in combinations(table, 2)}
        self.edges = {}
        reverse = defaultdict(list)
        todo = deque(self.roots.values())
        todo.extend(extra)
        completion = {}
        while todo:
            node = todo.popleft()
            if node in self.edges:
                continue
            if node[2:] == ("", ""):
                completion[node] = ("", "")
            self.edges[node] = list(transitions(table, node, split))
            for child, a, b in self.edges[node]:
                reverse[child].append((node, a, b))
                if child not in self.edges:
                    todo.append(child)
        # One path to a shared boundary from every coaccessible state.
        todo = deque(completion)
        while todo:
            child = todo.popleft()
            x, y = completion[child]
            for node, a, b in reverse[child]:
                if node not in completion:
                    completion[node] = a + x, b + y
                    todo.append(node)
        self.finish = completion
        self.stats = len(self.edges), len(self.finish)

    def visit(self, root):
        overlap = None
        seen = {root: ("", "")}
        todo = deque([(root, "", "")])
        while todo:
            node, x, y = todo.popleft()
            for child, a, b in self.edges[node]:
                if child not in self.finish:
                    continue
                u, v = x + a, y + b
                ca, cb = self.finish[child]
                first, second = u + ca, v + cb
                if overlap is None:
                    overlap = first, second
                if first != second:
                    return overlap, (first, second)
                # If both completions agree, the uncancelled input
                # suffix before this fixed completion is uniquely fixed.
                delay = residual(u, v)
                if child in seen:
                    assert seen[child] == delay
                else:
                    seen[child] = delay
                    todo.append((child, u, v))
        return overlap, None

    def graphs(self):
        graphs = [nx.Graph(), nx.Graph()]
        for graph in graphs:
            graph.add_nodes_from(self.table)
        for (s, t), root in self.roots.items():
            for n, pair in enumerate(self.visit(root)):
                if pair:
                    x, y = pair
                    left = encode(self.table, s, x)
                    right = encode(self.table, t, y)
                    assert left and "".join(left) == "".join(right)
                    assert not self.split or left == right
                    assert not n or x != y
                    graphs[n].add_edge(s, t, x=x, y=y, w="".join(left))
        return graphs


def quick(g):
    clique = max(nx.find_cliques(g), key=len)
    colors = nx.coloring.greedy_color(g, strategy="saturation_largest_first")
    return (
        len(g.edges),
        len(clique),
        len(set(colors.values())),
        max((len(d["x"]) for s, t, d in g.edges(data=True)), default=0),
    )


if __name__ == "__main__":
    table = build(*list(configs())[57])
    for split in (True, False):
        engine = Compare(table, split)
        for g in engine.graphs():
            print("separated", split, engine.stats, quick(g))
