"""Finite-state writers with an i count and commands on existing wheel contacts."""

import argparse
import sys
from collections import defaultdict, deque
from functools import lru_cache
from itertools import combinations, product, islice
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_after_i"))
from seam import steps, save
from arrows import WHEEL, LETTERS, turn, label, latin17, sources
from dial import read
from continuous import sample


@lru_cache(None)
def side(p, r):
    hit = WHEEL.on_spoke(p)[r]
    if not hit or "aiin" not in hit.signs:
        return 0
    positions = [i for i in range(68) if (b := WHEEL.on_spoke(i)[r]) and hit.item == b.item]
    if len(positions) == 1:
        return 0
    a, b = positions
    assert b == a + 1
    return 1 if p == a else 2


@lru_cache(None)
def trigger(p, scope, v):
    return any(
        x.startswith("@") or (v and x == "v")
        for r in ((4,) if scope == 4 else (3, 4))
        if (hit := WHEEL.on_spoke(p)[r])
        for x in hit.signs
    )


def build(exclude, short, scope, include_v, action):
    def item(j, r):
        text = label(j, r)
        return "" if exclude and "v" in text else text

    table = {}
    vm = steps(31, 0)[0]
    for s in range(68):
        if not item(s, 1):
            continue
        row = {}
        table[s] = row
        for k, c in enumerate(LETTERS):
            for p in range(k, 68, 17):
                j = vm[s][p]
                outer = item(j, 1)
                if not outer:
                    continue
                if action == "arrows":
                    p, j, w, r, _ = turn(s, k)
                    assert j == vm[s][p]
                elif action != "fallback" and trigger(p, scope, include_v):
                    if action == "skip":
                        continue
                    w = (outer if action == "inner" else "") + c
                    r = 0
                else:
                    r = 4 if item(p, 4) else 3
                    inner = item(p, r)
                    if not inner:
                        continue
                    w = outer + inner
                if r and short and side(p, r) == short:
                    assert w.endswith("aiin")
                    w = w[:-4] + "ain"
                row[c] = (w, j, p, r)
                break
    return table


def encode(table, start, message):
    words = []
    s = start
    for c in message:
        w, s, _, _ = table[s][c]
        words.append(w)
    return words


def ambiguity(table):
    """Match competing outputs by extending only the shorter side.
    State key = both states plus the longer side's unmatched suffix.
    All initial pairs choose different letters in a common starting state.
    """
    seen = set()
    todo = deque()

    def queue(s, t, tail, a, b, start):
        key = s, t, tail
        if key not in seen:
            seen.add(key)
            todo.append((s, t, tail, a, b, start))

    for start, row in table.items():
        for (a, (w, s, _, _)), (b, (v, t, _, _)) in combinations(row.items(), 2):
            if w.startswith(v):
                queue(s, t, w[len(v) :], a, b, start)
            elif v.startswith(w):
                queue(t, s, v[len(w) :], b, a, start)
    roots = len(seen)
    while todo:
        s, t, tail, a, b, start = todo.popleft()
        if not tail:
            left = "".join(encode(table, start, a))
            right = "".join(encode(table, start, b))
            assert a != b and left == right
            return roots, len(seen), (start + 1, a, b, left)
        for c, (w, j, _, _) in table[t].items():
            if tail.startswith(w):
                queue(s, j, tail[len(w) :], a, b + c, start)
            elif w.startswith(tail):
                queue(j, s, w[len(tail) :], b + c, a, start)
    return roots, len(seen), None


def decode(table, start, text):
    """List at most two readings per endpoint, for finite input."""
    dp = [defaultdict(list) for _ in range(len(text) + 1)]
    dp[0][start] = [""]
    for i, states in enumerate(dp[:-1]):
        for s, paths in states.items():
            for c, (word, j, _, _) in table[s].items():
                if text.startswith(word, i):
                    dest = dp[i + len(word)][j]
                    dest.extend([p + c for p in paths][: 2 - len(dest)])
    return [p for paths in dp[-1].values() for p in paths]


def check(table, plain, unique):
    start = min(table)
    words = encode(table, start, plain)
    inverse = {s: {w: (c, j) for c, (w, j, _, _) in row.items()} for s, row in table.items()}
    s = start
    for c, w in zip(plain, words):
        x, s = inverse[s][w]
        assert c == x
    if unique:
        assert decode(table, start, "".join(words)) == [plain]
    for s, row in table.items():
        messages = {}
        for c, (x, j, _, _) in row.items():
            for w, m in [(x, c)] + [(x + y, c + d) for d, (y, *_) in table[j].items()]:
                if unique:
                    assert w not in messages
                messages[w] = m
    return start + 1, len("".join(words))


def score(table, pairs, strips):
    first = defaultdict(set)
    out = {}
    for s, row in table.items():
        out[s] = {w: j for w, j, _, _ in row.values()}
        for w, j in out[s].items():
            first[w].add(j)
    lengths = sorted(set(map(len, first)))

    @lru_cache(None)
    def accept(text):
        reach = [set() for _ in range(len(text) + 1)]
        for n in lengths:
            if n > len(text):
                break
            reach[n].update(first.get(text[:n], ()))
        for i in range(1, len(text)):
            for s in reach[i]:
                for w, j in out[s].items():
                    if text.startswith(w, i):
                        reach[i + len(w)].add(j)
        return bool(reach[-1])

    exact = sum(any(b in out[s] for s in first.get(a, ())) for a, b in pairs)
    joined = sum(accept(a + b) for a, b in pairs)
    return exact, joined, sum(map(accept, strips))


def configs():
    for short in (0, 1, 2):
        yield (False, short, 4, False, "arrows")
    for exclude, short in product((False, True), (0, 1, 2)):
        yield (exclude, short, 4, False, "fallback")
        for scope, v, action in product((4, 34), (False, True), ("skip", "inner", "alone")):
            yield (exclude, short, scope, v, action)


def run(out):
    pairs = [
        r["text"].split()
        for r in read(ROOT.parent / "2026-12-16_return", "windows.tsv")
        if r["returns"] == "inner" and r["size"] == "2"
    ]
    assert len(pairs) == 8095
    strips = sample()[0]
    source = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    plain = "".join(islice((LETTERS[k] for seq in source for w in seq for k in latin17.fold(w)), 1200))
    assert len(plain) == 1200
    rows = []
    dups = []
    observed = {}
    for i, config in enumerate(configs()):
        exclude, short, scope, v, action = config
        table = build(*config)
        missing = sum(17 - len(row) for row in table.values())
        duplicates = sum(len(row) - len({w for w, *_ in row.values()}) for row in table.values())
        if action == "fallback" and not exclude and not short:
            for s, row in table.items():
                for (a, (w, j, p, r)), (b, (v2, t, q, u)) in combinations(row.items(), 2):
                    if w == v2:
                        dups.append(dict(start=s + 1, a=a, b=b, p=p + 1, q=q + 1, r=r, u=u, word=w))
        key = tuple((s, tuple(row.items())) for s, row in table.items())
        if key not in observed:
            roots, n, witness = ambiguity(table)
            result = dict(
                first_id=i,
                prefix_roots=roots,
                suffix_states=n,
                unique=int(not witness),
                witness=" ".join(map(str, witness)) if witness else "-",
                start="-",
                chars="-",
                exact="-",
                joined="-",
                strips="-",
            )
            if not missing and not duplicates:
                result["start"], result["chars"] = check(table, plain, not witness)
                result["exact"], result["joined"], result["strips"] = score(table, pairs, strips)
            observed[key] = result
        rows.append(
            dict(
                id=i,
                exclude_v=int(exclude),
                short=short,
                rings=scope,
                mark_v=int(v),
                action=action,
                states=len(table),
                missing=missing,
                duplicates=duplicates,
                **observed[key],
            )
        )
    assert len(dups) == 18
    assert (rows[0]["exact"], rows[0]["joined"]) == (1, 22)
    save(out / "writers.tsv", rows)
    save(out / "duplicates.tsv", dups)
    print("configurations", len(rows), "different tables", len(observed))
    for r in rows:
        if r["id"] == r["first_id"] and r["exact"] != "-":
            print(*(r[k] for k in ("id", "states", "unique", "exact", "joined", "strips", "witness")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
