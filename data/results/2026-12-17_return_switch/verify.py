"""Rebuild viable post-switch codes with an independent assignment solver and replay Latin."""

import argparse
from itertools import islice
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from switch import LETTERS, save
from dial import read, sources, discs
from box.plaintext import latin17


def inventory():
    wheel = discs("unit").standing(0)
    labels = {}
    for i in range(68):
        for r, hit in wheel.on_spoke(i).items():
            if hit:
                w = "".join(hit.signs)
                if w.isalpha():
                    labels[i, r] = w
    options = {}
    for h in range(68):
        for s in range(68):
            if (s, 1) not in labels:
                continue
            edges = []
            for delta in range(68):
                p, j = (h + delta) % 68, (s + delta) % 68
                if (j, 1) not in labels:
                    continue
                a = labels[j, 1]
                arrow = (p == 7 and labels.get(((j - 1) % 68, 1)) == a) or (
                    p == 9 and labels.get(((j + 1) % 68, 1)) == a
                )
                r = 3 if arrow or (p, 4) not in labels else 4
                if (p, r) in labels:
                    edges.append((p % 17, a + labels[p, r], (h, j), (p, s)))
            options[h, s] = edges
    return options


def assign(edges, live, feedback, flag):
    idx = {}
    choices = {}
    for k, w, normal, other in edges:
        for i, t in enumerate((normal, other)):
            if (i and not feedback) or t not in live:
                continue
            obs = (w, i if flag else 0)
            col = idx.setdefault(obs, len(idx))
            choices.setdefault((k, col), (obs, t))
    if len(idx) < 17:
        return None
    costs = np.ones((17, len(idx)), dtype=np.int8)
    for k, col in choices:
        costs[k, col] = 0
    a, b = linear_sum_assignment(costs)
    if costs[a, b].any():
        return None
    return {int(i): choices[i, j] for i, j in zip(a, b)}


def main(root):
    options = inventory()
    model = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    plain = list(islice((k for seq in model for w in seq for k in latin17.fold(w)), 1200))
    assert len(plain) == 1200
    starts = [
        (int(r["inner"]) - 1, int(r["outer"]) - 1)
        for r in read(root, "cells.tsv")
        if r["mode"] == "other" and r["zero"] == "0"
    ]
    for r in read(root, "copies.tsv"):
        if r["order"] != "free":
            continue
        feedback, flag = int(r["feedback"]), int(r["visible"])
        live = set(options)
        while True:
            code = {
                state: row
                for state in sorted(live)
                if (row := assign(options[state], live, feedback, flag)) is not None
            }
            if code.keys() == live:
                break
            live = set(code)
        valid = [x for x in starts if x in code]
        assert len(code) == int(r["unique_states"]) and len(valid) == int(r["original_unique"])
        inv = {s: {obs: (k, t) for k, (obs, t) in row.items()} for s, row in code.items()}
        assert all(len(row) == 17 and all(t in inv for k, t in row.values()) for row in inv.values())
        trace = []
        state = valid[0]
        for k in plain:
            (w, mark), dest = code[state][k]
            trace.append(dict(inner=state[0] + 1, outer=state[1] + 1, letter=LETTERS[k], word=w, flag=mark))
            state = dest
        state = valid[0]
        recovered = []
        for t in trace:
            k, state = inv[state][t["word"], t["flag"]]
            recovered.append(k)
        assert recovered == plain
        print(
            "feedback",
            feedback,
            "flag",
            flag,
            "states",
            len(code),
            "eligible",
            len(valid),
            "start",
            tuple(i + 1 for i in valid[0]),
            "recovered",
            len(plain),
        )
        save(root / f"latin{feedback}{flag}.tsv", trace)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
