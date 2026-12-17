"""Reconstruct the maximum immediate code from marked positions and local duplicate repair."""

from __future__ import annotations

import argparse
from collections import Counter, deque
from itertools import islice
from pathlib import Path
from choose import LETTERS, N, readings, save, select, table, valid, switches, latin17, sources
from copies import closed

BAD = {11, 16, 51, 60}
EXTRA = {(16, 13), (22, 67), (31, 62), (33, 3), (50, 13), (57, 27), (63, 60)}


def allowed(state, extra=True):
    h, s = state
    return (s - h) % N not in BAD and (not extra or (h + 1, s + 1) not in EXTRA)


def resolve(rows):
    # Start with the first choice for every input. An alternate
    # return with the same spelling cannot resolve a duplicate.
    if not all(rows):
        return {}, []
    mapping = select(rows, False)
    lengths = []
    while True:
        used = {}
        duplicate = []
        for k, t in mapping.items():
            w = t[0]
            if w in used:
                duplicate.append((k, used[w]))
            else:
                used[w] = k
        if not duplicate:
            return mapping, lengths
        q = deque((k, []) for k in duplicate[0])
        seen = set()
        found = False
        while q and not found:
            k, path = q.popleft()
            if k in seen:
                continue
            seen.add(k)
            for x in rows[k]:
                w = x[0]
                if w == mapping[k][0]:
                    continue
                if w not in used:
                    for m, alt in path + [(k, x)]:
                        mapping[m] = alt
                    lengths.append(len(path) + 1)
                    found = True
                    break
                q.append((used[w], path + [(k, x)]))
        if not found:
            return {}, []


def rule(state, groups, extra):
    rows = readings(state, groups, "1234", "normal-first", False)
    choices = [[t for t in g if allowed(t[1], extra)] for g in rows]
    mapping, lengths = resolve(choices)
    return choices, mapping, lengths


def main(root):
    opts = table()
    starts = switches(opts)
    oracle = closed(opts, True, True, False)
    marks = {s for s in opts if allowed(s)}
    assert oracle == marks
    for extra in (False, True):
        states = sorted(s for s in opts if allowed(s, extra))
        codes = {}
        depths = Counter()
        changes = []
        for h, s in states:
            rows, code, lens = rule((h, s), opts[h, s], extra)
            codes[h, s] = code
            depths[max(lens, default=0) if code else -1] += 1
            if extra:
                before = select(rows, False)
                for k, chosen in sorted(code.items()):
                    if chosen != before[k]:
                        changes.append(
                            dict(
                                inner=h + 1,
                                outer=s + 1,
                                offset=(s - h) % N,
                                input=LETTERS[k],
                                first=before[k][0],
                                old=before[k][2] + 1,
                                after=chosen[0],
                                new=chosen[2] + 1,
                                undo=chosen[3],
                                depth=max(lens),
                            )
                        )
        live, first = valid(codes, True)
        print(
            "extra",
            extra,
            "initial",
            len(states),
            "immediate",
            first,
            "closed",
            len(live),
            "starts",
            sum(s in live for s in starts),
            "depth",
            sorted(depths.items()),
        )
    assert live == marks
    save(root / "repairs.tsv", changes)
    print(
        "changed cells",
        len(changes),
        "changes per row",
        Counter(Counter((r["inner"], r["outer"]) for r in changes).values()),
    )
    print("exceptional returns", sum(t[3] for g in codes.values() for t in g.values()))
    ordinary, _ = valid({s: {k: t for k, t in g.items() if not t[3]} for s, g in codes.items()}, True)
    impossible = closed(opts, True, False, False)
    print("ordinary only under this rule", len(ordinary), "ordinary optimum", len(impossible))
    model = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    plain = list(islice((k for seq in model for w in seq for k in latin17.fold(w)), 1200))
    assert len(plain) == 1200
    inverse = {s: {t[0]: (k, t[1]) for k, t in g.items()} for s, g in codes.items()}
    demo = None
    totals = []
    for start in sorted(starts):
        if start not in live:
            continue
        st = start
        encoded = []
        n = 0
        for k in plain:
            w, dest, p, b = codes[st][k]
            assert p % 17 == k
            n += b
            encoded.append((st, k, w, p, b))
            st = dest
        st = start
        recovered = []
        for _, _, w, _, _ in encoded:
            k, st = inverse[st][w]
            recovered.append(k)
        assert recovered == plain
        totals.append(n)
        if demo is None and start not in impossible and n:
            demo = encoded
    print(
        "round trips", len(totals), "with outer returns", sum(n > 0 for n in totals), "range", min(totals), max(totals)
    )
    if demo:
        save(
            root / "marked_trace.tsv",
            [
                dict(inner=h + 1, outer=s + 1, input=LETTERS[k], output=w, copy=p + 1, undo="outer" if b else "inner")
                for (h, s), k, w, p, b in demo
            ],
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
