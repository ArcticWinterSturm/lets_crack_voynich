"""Possible outer starts of the first three words with an A21 candidate removed."""

import argparse
from pathlib import Path
import sys
import re
from collections import Counter

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_twospokes"))
sys.path.insert(0, str(ROOT.parent / "2026-12-16_signs"))
from signs import sites
from transfer import contact_index, norm, parts
from seam import steps, HOMES, UNIT, ALL, save
from dial import read
from box import sources


def unitize(word):
    return tuple(x[1] if re.fullmatch("c[ktpf]h", x) else x for x in UNIT.findall(word))


def load():
    expected = {r["location"]: (r["sign"], r["base"]) for r in read(ROOT.parent / "2026-12-16_signs", "sites.tsv")}
    actual = sites()
    assert {r.location: (r.sign, r.base) for r in actual} == expected
    lines = {line[0].locus: line for line in sources.lines("zl", kind="P")}
    out = []
    for r in actual:
        if r.page in ("f57v", "f66r"):
            continue
        line = lines[r.location.rsplit(".", 1)[0]]
        if len(line) < 3 or not all(not w.uncertain and "?" not in w.written for w in line[:3]):
            continue
        if any(w.before != " " for w in line[1:3]):
            continue
        assert line[0].written == r.sign + r.base
        out.append(
            dict(
                site=r.location,
                scope=r.scope,
                page=r.page,
                hand=r.hand,
                language=r.language,
                fold=0 if r.page == "fRos" else int(re.match("f([0-9]+)", r.page).group(1)) % 5,
                sign=r.sign,
                base=r.base,
                second=line[1].written,
                third=line[2].written,
            )
        )
    return out


def links(units, cuts, index, lengths):
    return [
        [
            (
                i + d,
                [(j, p) for j, p, tags in index[units0[i : i + d]] if all(t or units[i + k] != "ain" for k, t in tags)],
            )
            for d in lengths
            if i + d <= len(units) and units0[i : i + d] in index and not any(i < c < i + d for c in cuts)
        ]
        for units0 in (norm(units),)
        for i in range(len(units))
    ]


def reverse(options, prev):
    able = [0] * len(options) + [ALL]
    for i in reversed(range(len(options))):
        for end, moves in options[i]:
            for j, p in moves:
                if able[end] >> j & 1:
                    able[i] |= 1 << prev[j][p]
    return able[0]


def direct(options, h):
    starts = set()
    for s in range(68):
        states = [set() for _ in range(len(options) + 1)]
        states[0].add(s)
        for i, edges in enumerate(options):
            for end, moves in edges:
                for j, p in moves:
                    if (j + h - p) % 68 in states[i]:
                        states[end].add(j)
        if states[-1]:
            starts.add(s)
    return sum(1 << s for s in starts)


def run(out):
    rows = load()
    texts = [tuple(unitize(r[w]) for w in ("base", "second", "third")) for r in rows]
    limit = max(len(w) for i in range(68) for w, _ in parts(1, i)) + max(
        len(w) for i in range(68) for r in (3, 4) for w, _ in parts(r, i)
    )
    wanted = {
        x[i : i + d]
        for t in texts
        for x in [norm(sum(t, ()))]
        for i in range(len(x))
        for d in range(2, min(limit, len(x) - i) + 1)
    }
    index = contact_index(wanted)
    lengths = sorted(set(map(len, index)))
    checks = 0
    for i, (r, t) in enumerate(zip(rows, texts)):
        for n in (1, 2, 3):
            text = sum(t[:n], ())
            for mode in ("joined", "bound"):
                cuts = [] if mode == "joined" else [len(sum(t[:k], ())) for k in range(1, n)]
                options = links(text, cuts, index, lengths)
                for h in HOMES:
                    val = reverse(options, steps(h, 0)[1])
                    if i % 43 == 0:
                        assert val == direct(options, h)
                        checks += 1
                    r[f"{mode}{h+1}_{n}"] = val
                    if mode == "bound":
                        assert not val & ~r[f"joined{h+1}_{n}"]
                        if n > 1:
                            assert not val & ~r[f"bound{h+1}_{n-1}"]
    print("checked", checks)
    for scope in ("line", "paragraph"):
        group = [r for r in rows if r["scope"] == scope]
        print(scope, len(group), Counter(r["sign"] for r in group))
        for mode in ("joined", "bound"):
            for h in HOMES:
                print(mode, h + 1, [sum(bool(r[f"{mode}{h+1}_{n}"]) for r in group) for n in (1, 2, 3)])
    save(out / "masks.tsv", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
