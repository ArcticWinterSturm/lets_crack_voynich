"""Within a hand and collapsed middle spelling, compare the two return choices."""

from __future__ import annotations

import argparse
from math import lcm
from collections import defaultdict, Counter
from pathlib import Path
import random
import re
from switch import Check, save
from dial import corpus, sources, places

BENCH = re.compile("c([ktpf])h")


def extract(lines, m, hands, other=None):
    raw = Counter()
    groups = defaultdict(list)
    for locus, line in lines.items():
        second = other.get(locus, []) if other is not None else []
        for i in range(1, len(line) - 1):
            t = line[i - 1 : i + 2]
            if not all(v["clean"] for v in t) or not all(v["space"] for v in t[1:]):
                continue
            if other is not None:
                z = second[i - 1 : i + 2]
                if (
                    len(z) != 3
                    or not all(v["clean"] for v in z)
                    or not all(v["space"] for v in z[1:])
                    or [v["word"] for v in z] != [v["word"] for v in t]
                ):
                    continue
            a, actual, c = [v["word"] for v in t]
            if len(re.findall("[ktpf]", actual)) != 1:
                continue
            b, n = BENCH.subn(r"\1", actual)
            if n:
                raw["clean"] += 1
            if not all(m.states(x) for x in (a, b, c)):
                continue
            if n:
                raw["eligible"] += 1
            key = hands[t[1]["page"]], b
            groups[key].append((a, b, c, n, actual, locus, i + 1))
    return raw, [v for v in groups.values() if {r[3] for r in v} == {0, 1}]


def test(tag, lines, m, hands, other=None):
    raw, groups = extract(lines, m, hands, other)
    scale = lcm(*(len(g) - sum(r[3] for r in g) for g in groups))
    detail = []
    for group in groups:
        for a, b, c, n, word, locus, pos in group:
            masks = m.masks(a, b, c)
            if len(detail) % 11 == 0:
                assert masks == m.direct(a, b, c)
            detail.append(
                dict(
                    sample=tag,
                    locus=locus,
                    position=pos,
                    mark=n,
                    text=" ".join((a, word, c)),
                    normal=places(masks[0]),
                    other=places(masks[1]),
                    both=places(masks[2]),
                )
            )
    out = []
    for idx, mode in enumerate(("other", "both"), 1):
        rng = random.Random(1556)
        trials = [0] * 1000
        change = Counter()
        marks = bare = 0
        for group in groups:
            deltas = []
            count = sum(r[3] for r in group)
            marks += count
            bare += len(group) - count
            for a, b, c, n, *_ in group:
                masks = m.masks(a, b, c)
                x, y = masks[0], masks[idx]
                deltas.append(y.bit_count() - x.bit_count())
                if n:
                    for h in (0, 19, 32):
                        u, v = (bool(x), bool(y)) if h == 0 else (bool(x >> (h - 1) & 1), bool(y >> (h - 1) & 1))
                        change[h, u, v] += 1
                    change["different"] += int(x != y)
            # Within a stratum the bare mean follows from the total.
            # Sum integer marked scores by stratum size before comparison
            # below via exact common weights.
            total = sum(deltas)
            for i in range(len(trials)):
                selected = sum(d for d, r in zip(deltas, group) if r[3]) if i == 0 else sum(rng.sample(deltas, count))
                trials[i] += (selected * len(group) - count * total) * (scale // (len(group) - count))
        assert marks and bare
        r = dict(
            sample=tag,
            mode=mode,
            clean=raw["clean"],
            eligible=raw["eligible"],
            groups=len(groups),
            marks=marks,
            bare=bare,
            changed=change["different"],
            difference=round(trials[0] / (marks * scale), 5),
            ge=sum(x >= trials[0] for x in trials[1:]),
            trials=999,
        )
        for h in (0, 19, 32):
            for u, v, name in ((0, 0, "neither"), (1, 1, "shared"), (0, 1, "gain"), (1, 0, "loss")):
                r[f"{name}_{h or 'any'}"] = change[h, bool(u), bool(v)]
        out.append(r)
    return out, detail


def main(root):
    zl = corpus("zl")
    it = corpus("it")
    hands = {line[0].page: line[0].hand for line in sources.pages("zl").lines()}
    summary = []
    detail = []
    for tag, lines, skip, second in (
        ("zl", zl, True, None),
        ("it", it, True, None),
        ("agree", zl, True, it),
        ("no_skip", zl, False, None),
    ):
        out, windows = test(tag, lines, Check(skip), hands, second)
        summary.extend(out)
        detail.extend(windows)
    save(root / "scores.tsv", summary)
    save(root / "windows.tsv", detail)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
