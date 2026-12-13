"""Audit the selected eol contrast at unit boundaries, by page and local position."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from math import comb

import numpy as np
from box.sources import manuscript
from flanks import borders
from shared import KEYS, machine


@dataclass(frozen=True)
class Hit:
    locus: str
    hand: str
    before: tuple
    sh: bool
    after: str
    whole: bool
    space: bool
    third: int
    inner: bool


def extract(locus, hand, groups):
    u = sum(groups, ())
    edges = {sum(map(len, groups[:i])) for i in range(len(groups) + 1)}
    for i, unit in enumerate(u):
        j = i + 4
        if unit in ("sh", "ch") and u[i + 1 : j] == ("e", "o", "l") and j < len(u):
            yield Hit(
                locus,
                hand,
                u[:i],
                unit == "sh",
                "".join(u[j:]),
                i in edges and j in edges and not any(i < b < j for b in edges),
                j in edges,
                3 * j // len(u),
                min(i, len(u) - j) >= 5,
            )


def hits():
    for page in manuscript.pages():
        for line in page.lines():
            prev = None
            groups = []
            for w in line:
                units = w.readings()[0]
                good = units and "?" not in units and not w.uncertain
                if groups and (prev != w.part or not good):
                    yield from extract(line[0].locus, page.hand, groups)
                    groups = []
                if good:
                    groups.append(tuple(units))
                prev = w.part
            if groups:
                yield from extract(line[0].locus, page.hand, groups)


def matches(data, depth=2, units=False, third=False):
    cells = defaultdict(list)
    for h in data:
        a = h.before if units else "".join(h.before)
        if len(a) < depth:
            continue
        key = h.locus.split(".")[0], a[-depth:] if depth else "", h.third if third else None
        cells[key].append(h)
    return {k: v for k, v in cells.items() if len({h.sh for h in v}) == 2}


def distribution(n, q, sh):
    return [comb(q, i) * comb(n - q, sh - i) / comb(n, sh) for i in range(min(q, sh) + 1)]


def report(label, cells):
    counts = Counter()
    pages = Counter()
    prob = np.ones(1)
    for (page, _, _), v in cells.items():
        obs = Counter((h.sh, h.after.startswith("q")) for h in v)
        counts.update(obs)
        a, b, c, _d = [obs[s, q] for s in (True, False) for q in (True, False)]
        pages[page] += a - (a + b) * (a + c) / len(v)
        prob = np.convolve(prob, distribution(len(v), a + c, a + b))
    assert np.isclose(prob.sum(), 1)
    print(
        label,
        len(cells),
        len(pages),
        [counts[s, q] for s in (True, False) for q in (True, False)],
        sum(v > 1e-8 for v in pages.values()),
        sum(v < -1e-8 for v in pages.values()),
        f"{sum(prob[counts[True,True]:]):.6g}",
    )


def wheels(cells):
    prefixes = sorted({a for _, a, _ in cells})
    for k in KEYS:
        r = machine(k)
        left, right = borders(r)
        assert not any("q" in w[1:] for opts in r.edges.values() for _, w, t in opts)
        for a in prefixes:
            states = [left(a + s + "heol") for s in "sc"]
            print(k, a, [(m.bit_count(), (m & right("q")).bit_count()) for m in states])
        for length in (1, 3, 6):
            score = Counter()
            for (_, a, _), v in cells.items():
                for h in v:
                    if not h.after.startswith("q") or len(h.after) < length:
                        continue
                    nxt = right(h.after[:length][::-1])
                    score[tuple(bool(left(a + s + "heol") & nxt) for s in "sc")] += 1
            print(k, length, dict(score))


def main():
    data = list(hits())
    for units in (False, True):
        for depth in range(5):
            report(("units" if units else "chars") + str(depth), matches(data, depth, units))
    for label, check in [("whole", lambda h: h.whole), ("space", lambda h: h.space), ("interior", lambda h: h.inner)]:
        for depth in (0, 2):
            report(label + str(depth), matches(filter(check, data), depth))
    for depth in (0, 2):
        report("third" + str(depth), matches(data, depth, third=True))
    for hand in sorted({h.hand for h in data}):
        report(f"hand {hand}", matches(h for h in data if h.hand == hand))
    matched = matches(data)
    for (page, a, _), v in matched.items():
        if any(h.after.startswith("q") for h in v):
            print(
                page,
                a,
                *[h.locus + ":" + ("sh" if h.sh else "ch") + "eol" + ("." if h.space else "") + h.after[:5] for h in v],
            )
    wheels(matched)


if __name__ == "__main__":
    main()
