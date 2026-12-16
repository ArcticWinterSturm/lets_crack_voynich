"""Vary the priority of input copies after an exceptional stroke."""

import argparse
from itertools import permutations
from pathlib import Path
from switch import ACTIVE, LETTERS, HOME, N, label, row, save
from safe import match

STATES = [(h, s) for h in range(N) for s in sorted(ACTIVE)]


def table():
    opts = {}
    holes = []
    for h, s in STATES:
        groups = [[] for _ in LETTERS]
        for p in range(N):
            j = (s + p - h) % N
            if j not in ACTIVE or not (label(p, 3) or label(p, 4)):
                continue
            use3 = (
                not label(p, 4)
                or (p == 7 and label(j, 1) == label(j - 1, 1))
                or (p == 9 and label(j, 1) == label(j + 1, 1))
            )
            w = label(j, 1) + label(p, 3 if use3 else 4)
            groups[p % 17].append((p, j, w))
        assert {k: g[0] for k, g in enumerate(groups) if g} == row(h, s)
        holes.extend((h, s, k) for k, g in enumerate(groups) if not g)
        opts[h, s] = groups
    print("Blocked active state-letter cells", len(holes), "input places", sorted({k + 1 for h, s, k in holes}))
    return opts


def closed(opts, decode, feedback, flag):
    live = set(STATES)

    def passes(h, s):
        groups = opts[h, s]
        if not decode:
            return all(any((h, j) in live or (feedback and (p, s) in live) for p, j, w in g) for g in groups)
        possible = []
        for g in groups:
            edges = []
            for p, j, w in g:
                if (h, j) in live:
                    edges.append((p, (h, j), w))
                if feedback and (p, s) in live:
                    edges.append((p, (p, s), (w, "change") if flag else w))
            if not edges:
                return False
            possible.append(edges)
        if all(len(g) == 1 for g in possible):
            return len({g[0][2] for g in possible}) == 17
        return match(possible, live) is not None

    while True:
        keep = {state for state in live if passes(*state)}
        if keep == live:
            return live
        live = keep


def switches(opts):
    return [(g[0][0], s) for s in sorted(ACTIVE) for g in opts[HOME, s] if g[0][0] != HOME]


def main(root):
    all_options = table()
    starts = switches(all_options)
    assert len(starts) == 800
    records = []

    def record(name, opts, feedback, flag):
        got = closed(opts, False, feedback, flag)
        decoded = closed(opts, True, feedback, flag)
        assert decoded <= got
        source = switches(opts)
        records.append(
            dict(
                order=name,
                feedback=int(feedback),
                visible=int(flag),
                states=len(got),
                unique_states=len(decoded),
                starting_cells=len(source),
                same_order=sum(x in got for x in source),
                same_unique=sum(x in decoded for x in source),
                original=sum(x in got for x in starts),
                original_unique=sum(x in decoded for x in starts),
            )
        )

    for order in permutations(range(4)):
        name = "".join(str(i + 1) for i in order)
        pick = {
            state: [[min(g, key=lambda t: order.index(t[0] // 17))] if g else [] for g in groups]
            for state, groups in all_options.items()
        }
        record(name, pick, False, False)
        if name == "1234":
            record(name, pick, True, True)
    for feedback, flag in ((False, False), (True, False), (True, True)):
        record("free", all_options, feedback, flag)
    save(root / "copies.tsv", records)
    fixed = [r for r in records if r["order"] != "free" and not r["feedback"]]
    for k in ("starting_cells", "same_order", "same_unique", "original", "original_unique"):
        print(k, "range", min(r[k] for r in fixed), max(r[k] for r in fixed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
