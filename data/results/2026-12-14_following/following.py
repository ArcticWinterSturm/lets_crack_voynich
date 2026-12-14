"""Cross-folio predictions of k/t after qo. Hide all other qo targets from the context."""

import re
from collections import Counter, defaultdict

import numpy as np
from box.sources import manuscript
from joined import compact, corpus
from qoty_core import arcs
from qoty_swap import reader

N = 999


def nearby(s):
    return next((c for c in s if c in "kt"), "-")


def extract():
    hands = {line[0].locus: page.hand for page in manuscript.pages() for line in page.lines() if line}
    left, right = reader(arcs())
    for loc, _, z in corpus():
        line = "".join(z)
        x = compact(line)
        raw = list(re.finditer("qo[kt]", line))
        matches = list(re.finditer("qo[kt]", x))
        assert len(matches) == len(raw)
        masked = re.sub("qo[kt]", "qo_", x)
        plain = re.sub("qo[kt]", "qo_", line)
        spans = {}
        start = 0
        for w in z:
            spans[start] = start + len(w)
            start += len(w)
        for m, r0 in zip(matches, raw):
            start, end = m.span()
            sw = bool(left(x[:start][::-1]) >> 81 & 1 and right(x[end:]) >> 44 & 1)
            l, r = masked[:start][::-1], masked[end:]
            p = re.search("f([0-9]+)", loc)
            page = loc.split(".")[0]
            end_group = spans.get(r0.start(), 0)
            outside = nearby(plain[end_group:]) if end_group >= r0.end() else None
            features = [l[:1], r[:1], l[:3], r[:3], nearby(l), nearby(r), outside]
            yield loc, page, (int(p.group(1)) % 2 if p else 2), hands[loc], sw, features, int(m[0][-1] == "t")


def codes(items):
    ids = {}
    return np.array([ids.setdefault(x, len(ids)) for x in items])


def controls(rows, mode, rng):
    cells = defaultdict(list)
    for i, (_, page, fold, hand, _, f, y) in enumerate(rows):
        group = (page,) if mode == "page" else (fold, hand, f[3])
        cells[group].append(i)
    truth = np.array([r[-1] for r in rows], dtype=float)
    choices = np.tile(truth, (N + 1, 1))
    active = 0
    for ix in cells.values():
        if len(set(truth[ix])) < 2:
            continue
        active += len(ix)
        choices[1:, ix] = truth[ix][rng.random((N, len(ix))).argsort(axis=1)]
    return choices, active


def forecast(y, hand, feature, train):
    test = ~train

    def count(key):
        n = key.max() + 1
        denom = np.bincount(key[train], minlength=n)
        t = key[test]
        values = np.empty((len(y), len(t)))
        for i, labels in enumerate(y):
            values[i] = np.bincount(key[train], weights=labels[train], minlength=n)[t]
        return values, denom[t]

    b, total = count(hand)
    p = (b + 1) / (total + 2)
    a, ct = count(feature)
    q = (a + 8 * p) / (ct + 8)
    scores = np.where(y[:, test], np.log2(q / p), np.log2((1 - q) / (1 - p)))
    return scores.sum(axis=1)


def measure(rows, label, rng, cols):
    fold = np.array([r[2] for r in rows])
    hands = codes(r[3] for r in rows)
    print(
        label,
        "rows",
        len(rows),
        "test even",
        sum(fold == 0),
        "odd",
        sum(fold == 1),
        "t",
        sum(r[-1] for r in rows),
        flush=True,
    )
    for j in cols:
        if j >= 4:
            print("raw", label, j, sorted(Counter((r[5][j], r[6]) for r in rows).items()))
    for mode in ("page", "right3"):
        y, active = controls(rows, mode, rng)
        print("shuffle", mode, "mixed sites", active, "of", len(rows), "trials", N, flush=True)
        for j in cols:
            if mode == "right3" and j in [1, 3]:
                continue
            features = codes((r[3], r[5][j]) for r in rows)
            even = forecast(y, hands, features, fold == 1)
            odd = forecast(y, hands, features, fold == 0)
            both = even + odd
            p = [round(float(s[0]), 3) for s in (even, odd, both)]
            print(
                label,
                mode,
                j,
                *p,
                "median",
                round(float(np.median(both[1:])), 3),
                "at least",
                int(sum(both[1:] >= both[0] - 1e-8)),
                flush=True,
            )


def contrast(data, rng):
    # Restrict to targets at group starts followed by a visible k or t
    # outside that group, after masking every additional qo target.
    for which in ["all", "switch"]:
        rows = [r for r in data if r[5][6] in ("k", "t") and (which == "all" or r[4])]
        measure(rows, "known-" + which, rng, [6])
        first = {}
        for r in rows:
            first.setdefault(r[0], r)
        measure(list(first.values()), "first-" + which, rng, [6])
        # Descriptive, stratified odds ratios in informative pages only.
        by = defaultdict(Counter)
        for loc, page, fold, h, sw, f, y in rows:
            by[page][f[6], y] += 1
        n = g = 0
        p = q = 0.0
        for c in by.values():
            a, b, d, e = [c[x, y] for x in ("k", "t") for y in (0, 1)]
            if min(a + b, d + e, a + d, b + e) == 0:
                continue
            total = a + b + d + e
            g += 1
            n += total
            p += a * e / total
            q += b * d / total
        print(which, "within page odds ratio", round(p / q, 3), "informative sites", n, "pages", g)
    # Keep the predictor and split intact but inject a known noisy copying rule.
    rows = [r for r in data if r[5][6] in ("k", "t") and r[4]]
    plant = [(*r[:-1], int((r[5][6] == "t") != (rng.random() < 0.20))) for r in rows]
    measure(plant, "planted", rng, [6])


def main():
    data = list(extract())
    print("total", len(data), "excluded", Counter(r[0] for r in data if r[2] == 2))
    observed = [r for r in data if r[2] < 2]
    print("features 0 left1 1 right1 2 left3 3 right3 4 prior unmasked k/t 5 next unmasked k/t 6 next beyond group")
    rng = np.random.default_rng(140612)
    measure(observed, "all", rng, range(6))
    measure([r for r in observed if r[4]], "switch", rng, range(6))
    measure([r for r in observed if not r[4]], "other", rng, [4, 5])
    measure([r for r in observed if r[5][6] is not None], "across", rng, [6])
    measure([r for r in observed if r[4] and r[5][6] is not None], "across-switch", rng, [6])
    contrast(observed, np.random.default_rng(140612))


if __name__ == "__main__":
    main()
