"""Can the selected two y homes carry an invertible, word-delimited code?"""

from __future__ import annotations

import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, islice
from pathlib import Path
from box.plaintext import latin17
from dial import N, save, read, sources, discs
from safe import match, actions
from writer import output_table
from stream import strict_tables, PathReader

WHEEL = discs("unit").standing(0)
TABLE = output_table()
STRICT = strict_tables()
FREE = PathReader(False, "free")


@lru_cache(None)
def offerings(mode: str, outer: int, inner: int) -> tuple:
    if mode == "longest":
        return (TABLE[outer, inner],)
    if mode == "whole":

        def items(i, rings):
            return {"".join(h.signs) for k, h in WHEEL.on_spoke(i).items() if h and k in rings}

        a, b = items(outer, {1}), items(inner, {3, 4})
    else:
        left, right = STRICT if mode == "strict" else (FREE.head, FREE.tail)
        a = {w for (w, omit), m in left.items() if not omit and (m >> outer) & 1}
        b = {w for (w, omit), m in right.items() if not omit and (m >> inner) & 1}
    return tuple(sorted({x + y for x in a for y in b if x.isalpha() and y.isalpha()}, key=lambda w: (-len(w), w)))


def assign(h: int, priority: tuple, mode: str, active: set, steps: list) -> tuple:
    mapping = {}
    collisions = []
    rank = {k: i for i, k in enumerate(priority)}
    for s in sorted(active):
        available = []
        repeated = defaultdict(list)
        for k, group in enumerate(steps[s]):
            p, j, w = min(group, key=lambda e: rank[e[0] // 17])
            assert j in active
            repeated[w].append((k, p, j))
            available.append([(p, j, text) for text in offerings(mode, j, p)])
        result = match(available, active)
        if result is not None:
            mapping[s] = result
        if mode == "longest":
            for w, ways in repeated.items():
                if len(ways) > 1:
                    collisions.append((s, w, ways))
    return mapping, collisions


def conflict(h: int, priority: tuple, active: set, steps: list) -> dict:
    # Search for a two-letter collision with exactly the same destination.
    rank = {k: i for i, k in enumerate(priority)}
    choices = {s: [min(g, key=lambda e: rank[e[0] // 17]) for g in steps[s]] for s in active}
    for s in sorted(active):
        pairs = {}
        for p, j, x in choices[s]:
            for q, last, y in choices[j]:
                path = (p + 1, q + 1)
                key = x, y, last
                if key in pairs:
                    return dict(
                        home=h + 1,
                        state=s + 1,
                        word1=x,
                        word2=y,
                        first="/".join(map(str, pairs[key])),
                        second="/".join(map(str, path)),
                        final=last + 1,
                    )
                pairs[key] = path
    return {}


def run(root: Path, h: int, active: set, mapping: dict, kind: str, priority: str) -> dict:
    model = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    letters = list(islice((k for seq in model for w in seq for k in latin17.fold(w)), 1200))
    assert len(letters) == 1200 and set(mapping) == active
    decode = {s: {w: (k, j) for k, (p, j, w) in row.items()} for s, row in mapping.items()}
    for s, row in mapping.items():
        assert len(row) == len(decode[s]) == 17
        for k, (p, j, w) in row.items():
            assert p % 17 == k and j == (s + p - h) % N and j in active
    s = min(active)
    trace = []
    for i, k in enumerate(letters):
        p, j, w = mapping[s][k]
        trace.append(dict(step=i + 1, letter=latin17.LETTERS17[k], state=s + 1, selected=p + 1, after=j + 1, word=w))
        s = j
    s = min(active)
    recovered = []
    for r in trace:
        k, s = decode[s][r["word"]]
        recovered.append(k)
    assert recovered == letters
    save(root / f"trace{h+1}.tsv", trace)
    save(
        root / f"key{h+1}.tsv",
        [
            dict(state=s + 1, input=latin17.LETTERS17[k], selected=p + 1, after=j + 1, word=w)
            for s in sorted(active)
            for k, (p, j, w) in sorted(mapping[s].items())
        ],
    )
    dictionary = set()
    for s, row in mapping.items():
        for _, j, w in row.values():
            for _, _, x in mapping[j].values():
                dictionary.add(w + " " + x)
    panel = [r["text"] for r in read(root, "windows.tsv") if r["returns"] == "inner" and r["size"] == "2"]
    return dict(
        home=h + 1,
        state=min(active) + 1,
        policy=kind,
        priority=priority,
        states=len(mapping),
        letters=len(letters),
        recovered=len(recovered),
        pair_hits=sum(v in dictionary for v in panel),
        pairs=len(panel),
    )


def main(root: Path) -> None:
    active = {j for j, p in TABLE}
    assert len(active) == 50
    policies, summary, collisions = [], [], []
    for h in (31, 48):
        steps = actions(TABLE, False, h)
        solution = None
        for mode in ("longest", "whole", "strict", "free"):
            for priority in permutations(range(4)):
                key = "".join(str(i + 1) for i in priority)
                mapping, bad = assign(h, priority, mode, active, steps)
                policies.append(
                    dict(
                        home=h + 1,
                        rule=mode,
                        priority=key,
                        decodable=len(mapping),
                        duplicate_inputs=sum(len(ways) - 1 for _, _, ways in bad) if mode == "longest" else "-",
                    )
                )
                if mode == "longest" and key == "1234":
                    item = conflict(h, priority, active, steps)
                    if item:
                        collisions.append(item)
                    print("longest collision", h + 1, bad[0], "same final", item)
                if len(mapping) == len(active) and solution is None:
                    solution = (mapping, mode, key)
        for mode in ("longest", "whole", "strict", "free"):
            vals = [r["decodable"] for r in policies if r["home"] == h + 1 and r["rule"] == mode]
            print(h + 1, mode, "min and max", min(vals), max(vals), "complete", vals.count(len(active)))
        if solution is None:
            # Fallback: permit a state-specific copy as well as a cut.
            mapping = {}
            for s in sorted(active):
                options = [[(p, j, w) for p, j, _ in g for w in offerings("free", j, p)] for g in steps[s]]
                found = match(options, active)
                if found is not None:
                    mapping[s] = found
            if len(mapping) == len(active):
                solution = (mapping, "free", "state")
        if solution is not None:
            mapping, mode, key = solution
            summary.append(run(root, h, active, mapping, mode, key))
    save(root / "policies.tsv", policies)
    if collisions:
        save(root / "collisions.tsv", collisions)
    if summary:
        save(root / "roundtrip.tsv", summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
