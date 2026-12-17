"""Exact opening-label bounds and practical partitions."""

import argparse
from itertools import product, combinations
from graph import ROOT, Path, Compare, build, configs, save, nx
from writer_test import LETTERS, read


def tables():
    for row in read(ROOT.parent / "2026-12-17_twospokes", "writers.tsv"):
        if row["exact"] != "-" and row["id"] == row["first_id"]:
            yield int(row["id"]), build(*list(configs())[int(row["id"])])


def check(g, colours):
    return all(colours[a] != colours[b] for a, b in g.edges)


def exact(g):
    clique = sorted(max(nx.find_cliques(g), key=len))
    greedy = nx.coloring.greedy_color(g, strategy="saturation_largest_first")
    assert check(g, greedy)
    trials = 0
    for limit in range(len(clique), len(set(greedy.values()))):
        assigned = {s: k for k, s in enumerate(clique)}

        def visit(used):
            nonlocal trials
            trials += 1
            if len(assigned) == len(g):
                return True
            options = {s: {assigned[t] for t in g[s] if t in assigned} for s in g if s not in assigned}
            s = max(options, key=lambda s: (len(options[s]), g.degree[s], -s))
            for c in range(min(limit, used + 1)):
                if c not in options[s]:
                    assigned[s] = c
                    if visit(max(used, c + 1)):
                        return True
                    del assigned[s]
            return False

        if visit(len(clique)):
            assert check(g, assigned)
            return clique, assigned, trials
    return clique, greedy, trials


def partitions(g, goal):
    rows = []

    def record(rule, labels, cut=0):
        failures = [(s, t) for s, t in g.edges if labels[s] == labels[t]]
        pair = "-"
        if failures:
            s, t = failures[0]
            d = g[s][t]
            pair = f"{s+1}/{d['x']} {t+1}/{d['y']} {d['w']}"
        rows.append(
            dict(
                goal=goal,
                rule=rule,
                cut=cut + 1,
                symbols=len(set(labels.values())),
                conflicts=len(failures),
                example=pair,
            )
        )

    for k in range(2, 69):
        record(f"mod{k}", {s: s % k for s in g})
        errors, cut = min(
            (sum((s - i) % 68 * k // 68 == (t - i) % 68 * k // 68 for s, t in g.edges), i) for i in range(68)
        )
        record(f"equal{k}", {s: (s - cut) % 68 * k // 68 for s in g}, cut)
        assert rows[-1]["conflicts"] == errors
    # Greedy longest independent initial interval. Any shorter first
    # block leaves a superset of the same suffix. Try every circular cut.
    best = None
    for cut in g:
        group = set()
        assignment = {}
        k = 0
        for s in sorted(g, key=lambda s: (s - cut) % 68):
            if group.intersection(g[s]):
                group.clear()
                k += 1
            group.add(s)
            assignment[s] = k
        if best is None or k < best[0]:
            best = k, cut, assignment
    record("contiguous", best[2], best[1])
    record("quarter", {s: s // 17 for s in g})
    return rows


def run(out):
    stats = []
    cert = []
    edges = []
    practical = []
    for i, table in tables():
        for split in (False, True):
            engine = Compare(table, split)
            for goal, g in zip(("start", "message"), engine.graphs()):
                clique, colors, trials = exact(g)
                n = len(set(colors.values()))
                stats.append(
                    dict(
                        writer=i,
                        split=int(split),
                        goal=goal,
                        n=len(table),
                        edges=len(g.edges),
                        clique=len(clique),
                        colours=n,
                        search_calls=trials,
                        states=engine.stats[0],
                        viable=engine.stats[1],
                    )
                )
                cert.append(
                    dict(
                        writer=i,
                        split=int(split),
                        goal=goal,
                        clique=" ".join(str(s + 1) for s in clique),
                        labels=" ".join(f"{s+1}/{colors[s]+1}" for s in sorted(table)),
                    )
                )
                if i == 57 and not split:
                    practical.extend(partitions(g, goal))
                    for s, t, d in g.edges(data=True):
                        edges.append(dict(goal=goal, s=s + 1, t=t + 1, clique=int(s in clique and t in clique), **d))
                    print(stats[-1])
    save(out / "sizes.tsv", stats)
    save(out / "labels.tsv", cert)
    save(out / "edges.tsv", edges)
    save(out / "practical.tsv", practical)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
