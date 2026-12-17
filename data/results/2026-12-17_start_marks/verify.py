"""Reconstruct the writer 57 conflict graph without using its suffix graph."""

import argparse
import csv
from collections import defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(root, file):
    with (root / file).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def run(out):
    table = defaultdict(dict)
    for r in load(ROOT.parent / "2026-12-17_twospokes", "demo.tsv"):
        table[int(r["start"])][r["output"]] = (r["letter"], int(r["outer"]))

    def play(s, message, steps=False):
        result = []
        for letter in message:
            ((w, s),) = [(w, j) for w, (x, j) in table[s].items() if x == letter]
            result.append(w)
        return (tuple(result) if steps else "".join(result)), s

    # In this specific machine every strict prefix comparison dies
    # before the next shared stroke boundary. Enumerate the unmatched
    # characters against all choices, independent of start on either side.
    common = {}
    tails = set()
    for s, t in combinations(table, 2):
        common[s, t] = table[s].keys() & table[t].keys()
        for x, (_, j) in table[s].items():
            for y, (_, k) in table[t].items():
                if x != y and x[0] == y[0]:
                    tails.add((x[1:], j, y[1:], k))
    # Advance both texts by exactly one EVA character. At a boundary
    # expand all choices on that side. No simultaneous boundary can
    # be reached from two different first words in this writer.
    strict = len(tails)
    done = set()

    def choices(tail, k):
        if tail:
            return [(tail[0], tail[1:], k)]
        return [(w[0], w[1:], j) for w, (_, j) in table[k].items()]

    while tails:
        item = tails.pop()
        if item in done:
            continue
        done.add(item)
        x, j, y, k = item
        assert x or y
        for a, u, h in choices(x, j):
            for b, v, l in choices(y, k):
                if a == b:
                    tails.add((u, h, v, l))
    print("different starts, character pairs", strict, "visited", len(done))
    # For equal-length matches, propagate the possibility of a
    # disagreement backwards from the first differing input letter.
    start = {pair for pair, words in common.items() if words}
    distinct = set()
    depth = 0
    while True:
        more = set()
        for s, t in start - distinct:
            for w in common[s, t]:
                a, j = table[s][w]
                b, k = table[t][w]
                if a != b or tuple(sorted((j, k))) in distinct:
                    more.add((s, t))
                    break
        if not more:
            break
        depth += 1
        distinct.update(more)
    print("overlap", len(start), "different readings", len(distinct), "rounds", depth)
    graphs = {"start": start, "message": distinct}
    for goal, expected in graphs.items():
        found = set()
        for edge in load(out, "edges.tsv"):
            if edge["goal"] != goal:
                continue
            s, t = int(edge["s"]), int(edge["t"])
            found.add((s, t))
            assert play(s, edge["x"])[0] == play(t, edge["y"])[0] == edge["w"]
            assert goal == "start" or edge["x"] != edge["y"]
        assert found == expected
    for row in load(out, "labels.tsv"):
        if row["writer"] != "57":
            continue
        graph = graphs[row["goal"]]
        clique = list(map(int, row["clique"].split()))
        colours = dict(tuple(map(int, x.split("/"))) for x in row["labels"].split())
        assert set(colours) == set(table)
        assert all(colours[a] != colours[b] for a, b in graph)
        assert all((a, b) in graph for a, b in combinations(clique, 2))
        assert len(set(colours.values())) == len(clique) == 5
    ok = 0
    for row in load(out, "cue57.tsv"):
        words = {s: play(s, row["cue"], True) for s in table}
        same = bad = 0
        for s, t in combinations(table, 2):
            x, j = words[s]
            y, k = words[t]
            if x == y:
                same += 1
                bad += int(tuple(sorted((j, k))) in distinct)
        assert (same, bad) == (int(row["shared"]), int(row["ambiguous"]))
        ok += 1
    print("cues checked", ok)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
