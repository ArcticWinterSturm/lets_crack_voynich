"""Can an immediately visible spare y replace a table of future-safe states?"""

from __future__ import annotations

import argparse
from itertools import islice, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-17_return_switch"))
from copies import table, switches
from switch import ACTIVE, LETTERS, N, label
from dial import save, sources
from box.plaintext import latin17

PRIORITIES = ("1234", "clockwise", "nearest")
RETURNS = ("ordinary", "normal-first", "copy-first")


def y_open(state):
    h, s = state
    return any((s + p - h) % N in ACTIVE for p in (31, 48))


def priority(h, p, order):
    if order == "1234":
        return p
    if order == "clockwise":
        return (h - p) % N
    return min((h - p) % N, (p - h) % N), (h - p) % N


def readings(state, groups, order, mode, guard):
    h, s = state
    rows = []
    for group in groups:
        ranked = sorted(group, key=lambda t: priority(h, t[0], order))
        pairs = [(p, j, w, b) for p, j, w in ranked for b in range(1 if mode == "ordinary" else 2)]
        if mode == "normal-first":
            pairs.sort(key=lambda t: t[3])
        choices = []
        for p, j, w, b in pairs:
            nxt = (p, s) if b else (h, j)
            if not guard or y_open(nxt):
                choices.append((w, nxt, p, b))
        rows.append(choices)
    return rows


def select(rows, resolve):
    used = set()
    output = {}
    keys = range(17)
    if resolve:
        keys = sorted(keys, key=lambda k: len({v[0] for v in rows[k]}))
    for k in keys:
        for option in rows[k]:
            if not resolve or option[0] not in used:
                output[k] = option
                used.add(option[0])
                break
    return output


def valid(mapping, decode):
    live = {s for s, g in mapping.items() if len(g) == 17 and (not decode or len({t[0] for t in g.values()}) == 17)}
    initial = len(live)
    while True:
        keep = {s for s in live if all(t[1] in live for t in mapping[s].values())}
        if keep == live:
            return live, initial
        live = keep


def demo(root, mapping, live, starts):
    eligible = sorted(s for s in starts if s in live)
    if not eligible:
        print("No decodable post-switch start")
        return
    inv = {s: {w: (k, n) for k, (w, n, p, b) in mapping[s].items()} for s in live}
    assert all(len(g) == 17 and all(n in live for k, n in g.values()) for g in inv.values())
    stream = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    plain = list(islice((k for seq in stream for w in seq for k in latin17.fold(w)), 1200))
    assert len(plain) == 1200
    state = eligible[0]
    trace = []
    for k in plain:
        w, n, p, b = mapping[state][k]
        h, s = state
        assert p % 17 == k
        j = (s + p - h) % N
        assert n == ((p, s) if b else (h, j))
        trace.append(
            dict(
                inner=h + 1,
                outer=s + 1,
                input=LETTERS[k],
                copy=p + 1,
                contact=j + 1,
                output=w,
                undo="outer" if b else "inner",
            )
        )
        state = n
    state = eligible[0]
    recovered = []
    for r in trace:
        k, state = inv[state][r["output"]]
        recovered.append(k)
    assert recovered == plain
    print("recovered", len(plain), "switches", sum(r["undo"] == "outer" for r in trace))
    save(root / "trace.tsv", trace)


def main(root):
    opts = table()
    starts = switches(opts)
    assert len(starts) == 800 and len(set(starts)) == 800
    assert [p for p in range(14, N, 17) if label(p, 3) or label(p, 4)] == [31, 48]
    assert all(y_open(state) == all(groups) for state, groups in opts.items())
    print("blocked relative offsets", sorted({(s - h) % N for h, s in opts if not y_open((h, s))}))
    results = []
    best = None
    for order, mode, guard in product(PRIORITIES, RETURNS, (0, 1)):
        rows = {s: readings(s, g, order, mode, guard) for s, g in opts.items()}
        for tie in (0, 1):
            mapping = {s: select(v, tie) for s, v in rows.items()}
            write, first = valid(mapping, False)
            read, unique = valid(mapping, True)
            w = sum(s in write for s in starts)
            d = sum(s in read for s in starts)
            assert (
                read <= write
                and w <= (453 if mode == "ordinary" else 765)
                and d <= (396 if mode == "ordinary" else 751)
            )
            r = dict(
                order=order,
                mode=mode,
                guard=guard,
                tie=tie,
                immediate=first,
                unique=unique,
                writable=len(write),
                decodable=len(read),
                write_starts=w,
                read_starts=d,
            )
            results.append(r)
            rank = (-d, tie, PRIORITIES.index(order), RETURNS.index(mode), guard)
            if best is None or rank < best[0]:
                best = rank, r, mapping, read
    save(root / "rules.tsv", results)
    _, r, mapping, read = best
    print(r)
    demo(root, mapping, read, starts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
