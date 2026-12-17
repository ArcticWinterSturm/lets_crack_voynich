"""Audit all compact choices, return cycles and manuscript coverage."""

from collections import defaultdict
from pathlib import Path
import argparse
import networkx as nx
from compact import code, usable, transform
from marked import rule
from choose import table, switches
from dial import read, save


def manuscript(root, codes):
    starts = defaultdict(set)
    for row in codes.values():
        for w, t in row.items():
            starts[w].add(t)

    def join(text):
        pool = [set() for _ in range(len(text) + 1)]
        for n in range(1, len(text) + 1):
            pool[n].update(starts.get(text[:n], ()))
        for i in range(1, len(text)):
            for s in pool[i]:
                for w, t in codes[s].items():
                    if text.startswith(w, i):
                        pool[i + len(w)].add(t)
        return bool(pool[-1])

    rows = []
    for r in read(Path(__file__).resolve().parents[1] / "2026-12-16_return", "arrows_pairs.tsv"):
        a, b = r["text"].split()
        hit = any(b in codes[s] for s in starts.get(a, ()))
        gapless = join(a + b)
        assert not hit or gapless
        rows.append(
            dict(locus=r["locus"], position=r["position"], text=r["text"], exact=int(hit), gapless=int(gapless))
        )
    save(root / "pairs.tsv", rows)
    print("pairs", len(rows), "exact", sum(r["exact"] for r in rows), "joined", sum(r["gapless"] for r in rows))


def main(root):
    opts = table()
    graph = nx.DiGraph()
    codes = {}
    affected = defaultdict(int)
    changes = []
    for u, v in opts:
        state = (u + 1, v + 1)
        if not usable(*state):
            continue
        row = code(*state)
        codes[state] = {w: t for w, t, _, _ in row}
        assert len(codes[state]) == 17
        initial, full, _ = rule((u, v), opts[u, v], True)
        collisions = tuple(i + 1 for i, g in enumerate(initial) if sum(g[0][0] == x[0][0] for x in initial) > 1)
        if collisions:
            assert len(collisions) == 2
            affected[collisions] += 1
        for k, (w, t, p, b) in enumerate(row):
            assert (w, (t[0] - 1, t[1] - 1), p - 1, b) == full[k]
            assert usable(*t)
            graph.add_edge(state, t)
            if b:
                changes.append((state, t))
    print("checked", len(codes) * 17, "collisions", dict(sorted(affected.items())))
    starts = {(u + 1, v + 1) for u, v in switches(opts)} & set(graph)
    print("eligible", len(starts))
    parts = nx.condensation(graph)
    membership = parts.graph["mapping"]
    terminal = [i for i in parts if parts.out_degree(i) == 0]
    recurrent = {membership[s] for s, t in changes if membership[s] == membership[t]}
    reaches = defaultdict(set)
    for i in reversed(list(nx.topological_sort(parts))):
        if i in terminal:
            reaches[i].add(i)
        for j in parts[i]:
            reaches[i].update(reaches[j])
    triggered = {s for s, t in changes}
    reach_switch = set(nx.multi_source_dijkstra_path_length(graph.reverse(copy=False), triggered, weight=None))
    print(
        "SCC",
        len(parts),
        "terminal",
        len(terminal),
        "switch on cycle",
        len(recurrent),
        "terminal switch",
        len(recurrent & set(terminal)),
    )
    print(
        "reaches switch",
        len(reach_switch),
        "from eligible",
        len(starts & reach_switch),
        "from I555",
        (32, 1) in reach_switch,
    )
    summary = []
    for i in sorted(terminal):
        states = parts.nodes[i]["members"]
        summary.append(
            dict(
                component=i,
                size=len(states),
                inner=" ".join(map(str, sorted({s[0] for s in states}))),
                switch=int(i in recurrent),
                from_starts=sum(i in reaches[membership[s]] for s in starts),
                from_original=int(i in reaches[membership[32, 1]]),
            )
        )
    save(root / "terminal.tsv", summary)
    print("terminal union", sum(r["size"] for r in summary))
    print("switches", len(changes), "on cycles", sum(membership[s] == membership[t] for s, t in changes))
    trace = read(root, "marked_trace.tsv")
    plain = "".join(r["input"] for r in trace)
    cipher = " ".join(r["output"] for r in trace)
    start = (int(trace[0]["inner"]), int(trace[0]["outer"]))
    assert transform(start, plain) == cipher and transform(start, cipher, True) == plain
    manuscript(root, codes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
