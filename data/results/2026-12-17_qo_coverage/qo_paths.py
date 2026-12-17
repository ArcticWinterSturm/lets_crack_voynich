"""One fresh segmented table per qo interval under the physical I564 cuts."""

from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
import argparse

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_q_repeat"
sys.path.insert(0, str(OLD))
from reset_wheel import LETTERS, ALL, START, options, match, complete, cuts, save
from reset_pairs import read
from joined_reset import raw, readings

CAP = 5000
UNITS = tuple(sorted({raw(w) for r in (1, 3, 4) for j in ALL for w in cuts(j, r)}))


def intervals(name):
    return [r for r in read(OLD, "intervals.tsv") if r["sample"] == name and r["home"] == "32"]


def suffixes(text):
    possible = {len(text)}
    for i in reversed(range(len(text))):
        if any(text.startswith(w, i) and i + len(w) in possible for w in UNITS):
            possible.add(i)
    return possible


@lru_cache(None)
def steps(h, s):
    return tuple((k, el, raw(el[2])) for k, row in enumerate(options(h, s)) for el in row)


def walk(h, text):
    ends = suffixes(text)
    if 0 not in ends:
        return "inventory", [], 0

    @lru_cache(None)
    def reachable(s, i):
        if i == len(text):
            return s == START
        return any(
            text.startswith(w, i) and i + len(w) in ends and reachable(el[1], i + len(w)) for k, el, w in steps(h, s)
        )

    if not reachable(START, 0):
        return "motion", [], 0
    fixed = {}
    inverse = {}
    trail = []
    tried = 0

    def dfs(s, i):
        nonlocal tried
        if i == len(text):
            return s == START
        for k, el, w in steps(h, s):
            if not text.startswith(w, i) or not reachable(el[1], i + len(w)):
                continue
            if fixed.get((s, k), el) != el or inverse.get((s, w), k) != k:
                continue
            added = (s, k) not in fixed
            if added:
                if tried >= CAP:
                    raise TimeoutError
                tried += 1
                fixed[s, k] = el
                inverse[s, w] = k
                if not complete(h, s, fixed):
                    del fixed[s, k], inverse[s, w]
                    continue
            trail.append((s, k, el))
            if dfs(el[1], i + len(w)):
                return True
            trail.pop()
            if added:
                del fixed[s, k], inverse[s, w]
        return False

    try:
        ok = dfs(START, 0)
    except TimeoutError:
        return "unresolved", [], tried
    return ("witness" if ok else "table"), trail, tried


def verify(h, text, trail):
    fixed = {(s, k): el for s, k, el in trail}
    rows = {s: complete(h, s, fixed) for s, k in fixed}
    pos = START
    emitted = []
    for s, k, (p, j, w) in trail:
        assert pos == s and p % 17 == k and (s + p - h) % 68 == j
        assert w in cuts(j, 1) + cuts(p, 3) + cuts(p, 4)
        assert rows[s][k] == (p, j, w) and len({el[2] for el in rows[s].values()}) == 17
        emitted.append(raw(w))
        pos = j
    assert pos == START and "".join(emitted) == text


def run(out):
    data = intervals("zl")
    agreement = {r["interval"]: int(r["sites"]) for r in intervals("agreement")}
    records = []
    for h in (18, 31):
        assert all(complete(h, s, {}) for s in ALL)
        for r in data:
            text = r["interval"]
            status, trail, tries = walk(h, text)
            if trail:
                verify(h, text, trail)
            records.append(
                dict(
                    home=h + 1,
                    interval=text,
                    zl=int(r["sites"]),
                    agreement=agreement.get(text, 0),
                    target=int(r["target"]),
                    status=status,
                    attempts=tries,
                    input="".join(LETTERS[k] for s, k, e in trail) or "-",
                    spokes=" ".join(str(p + 1) for s, k, (p, j, w) in trail) or "-",
                    units=" ".join(raw(w) for s, k, (p, j, w) in trail) or "-",
                    states=" ".join(str(j + 1) for s, k, (p, j, w) in trail) or "-",
                )
            )
        for name in ("zl", "agreement"):
            for target in (0, 1):
                group = [r for r in records if r["home"] == h + 1 and r[name] and r["target"] == target]
                counts = Counter(r["status"] for r in group)
                sites = {c: sum(r[name] for r in group if r["status"] == c) for c in counts}
                print(h + 1, name, target, dict(counts), sites, "max tries", max(r["attempts"] for r in group))
    save(out / "paths.tsv", records)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
