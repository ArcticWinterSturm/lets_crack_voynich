"""Line starts in ZL paragraph text. Keep the three stroke counts separate."""

import csv
from collections import Counter, defaultdict
from itertools import pairwise
from math import log2

import numpy as np
from corpus import first_glyph

FORMS = ("ain", "aiin", "aiiin")


def read():
    with open("corpus/tokens.tsv") as f:
        return [r for r in csv.DictReader(f, delimiter="\t") if r["kind"] == "P"]


def location(r):
    return "inside" if r["place"] != "1" else "paragraph" if r["opens"] == "1" else "line"


def report(rows):
    for w in (*FORMS, *("d" + w for w in FORMS), "ddaiin", "pdaiin", "ydaiin", "sdaiin", "tdaiin", "rcheey", "rchedy"):
        sel = [r for r in rows if r["written"] == w]
        print(w, [sum(location(r) == p for r in sel) for p in ("paragraph", "line", "inside")])
        if w in ("pdaiin", "rcheey", "rchedy"):
            print([(r["page"] + "." + r["locus"], r["place"], r["careful"]) for r in sel])
    for place in ("paragraph", "line", "inside"):
        hits = []
        for r in rows:
            if location(r) != place or r["noise"] != "-":
                continue
            w = r["written"]
            x = first_glyph(w)
            if x in ("d", "s", "y", "t", "p", "k", "f") and w[len(x) :] and first_glyph(w[len(x) :]) == x:
                hits.append((r["page"] + "." + r["locus"], w))
        print("doubled", place, hits)


def sample(rows):
    for a, b in pairwise(rows):
        if (a["page"], a["locus"], a["part"]) != (b["page"], b["locus"], b["part"]):
            continue
        if a["noise"] != "-" or b["noise"] != "-" or a["after"] != ".":
            continue
        yield a["page"], a["hand"], location(a), a["written"], b["written"]


def test(obs, one, two, feature):
    # Train on interior pairs from other pages. Symmetric prior, shrunk toward
    # their pooled feature frequencies. Score left-out interior pairs first.
    labels = (one, two)
    group = defaultdict(Counter)
    held = defaultdict(Counter)
    for p, h, l, w, b in obs:
        if l == "inside" and w in labels:
            group[h, w][feature(b)] += 1
            held[p, w][feature(b)] += 1
    scores = defaultdict(lambda: defaultdict(list))
    for p, h, l, w, b in obs:
        if w not in labels:
            continue
        a, c = [group[h, v] - held[p, v] for v in labels]
        if min(a.total(), c.total()) < 10:
            continue
        x = feature(b)
        base = (a[x] + c[x] + 1) / (a.total() + c.total() + len(set(a) | set(c)) + 1)
        value = log2((a[x] + 20 * base) / (a.total() + 20)) - log2((c[x] + 20 * base) / (c.total() + 20))
        scores[l, w][p].append(value)
    return scores


def describe(scores, key):
    by = scores[key]
    if not by:
        return (0,)
    totals = np.array([(len(v), sum(v)) for v in by.values()])
    draws = np.random.default_rng(413).integers(len(totals), size=(1999, len(totals)))
    samples = totals[draws].sum(axis=1)
    return (
        int(totals[:, 0].sum()),
        round(float(totals[:, 1].sum() / totals[:, 0].sum()), 4),
        *[round(float(x), 4) for x in np.quantile(samples[:, 1] / samples[:, 0], [0.025, 0.975])],
    )


if __name__ == "__main__":
    rows = read()
    report(rows)
    obs = list(sample(rows))
    for one, two in [("daiin", "aiin"), ("dain", "ain"), ("daiin", "dain"), ("aiin", "ain")]:
        for tag, f in [("glyph", first_glyph), ("word", str)]:
            s = test(obs, one, two, f)
            print(one, two, tag, *[describe(s, (l, w)) for l in ["inside", "line"] for w in (one, two)])
