"""
Wheel words that stand elsewhere as labels at drawings, and how often each wheel word stands in text written
round circles (C, R) against paragraphs (P). Slots: A = right after a mark group, B = right before one, M = neither.
Run from data/.
"""
import csv
import random
from collections import Counter, defaultdict

RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]".split()
RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin".split()

rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
count = defaultdict(Counter)
labels = defaultdict(list)
lines = defaultdict(list)
for r in rows:
    if r["page"] == "f57v":
        continue
    count[r["written"]][r["kind"]] += 1
    lines[(r["page"], r["locus"], r["kind"])].append(r["written"])
for (page, locus, kind), words in lines.items():
    if kind == "L":
        for w in words:
            labels[w].append(f"{page}.{locus}({' '.join(words)})")
total = Counter(r["kind"] for r in rows if r["page"] != "f57v")
print("tokens by kind of locus:", dict(total))


def slots(ring):
    out = []
    for at, item in enumerate(ring):
        if item.startswith("["):
            continue
        before = ring[at - 1].startswith("[") if at else True
        after = ring[(at + 1) % len(ring)].startswith("[")
        out.append((item, "A" if before else "-", "B" if after else "-"))
    return out


every = slots(RING3) + slots(RING1)
print()
print("word        slot  P     C+R   L   | as a label")
for word, a, b in every:
    c = count[word]
    print(f"{word:11s} {a}{b}   {c['P']:5d} {c['C'] + c['R']:5d} {c['L']:3d} | {'; '.join(labels[word][:5])}")
print()
unique = lambda w: sum(count[w].values()) == 0
rare = lambda w: sum(count[w].values()) <= 5
label = lambda w: count[w]["L"] > 0
ring_like = lambda w: (count[w]["C"] + count[w]["R"] + count[w]["L"]) > 0.25 * max(1, sum(count[w].values())) and sum(count[w].values()) > 0
for name, test in (("stands nowhere else", unique), ("at most five times elsewhere", rare), ("is a label somewhere", label), ("over a quarter of its places are circles, rays or labels (those that stand elsewhere)", ring_like)):
    after = [test(w) for w, a, b in every if a == "A"]
    other = [test(w) for w, a, b in every if a != "A"]
    seen = sum(after)
    rng = random.Random(3)
    values = [test(w) for w, a, b in every]
    hits = 0
    for _ in range(20000):
        rng.shuffle(values)
        hits += sum(values[:len(after)]) >= seen
    print(f"{name}: right after a mark group {seen} of {len(after)}, other places {sum(other)} of {len(other)}; words dealt anew among the word places give as many after the groups in {hits / 20000:.3f}")
