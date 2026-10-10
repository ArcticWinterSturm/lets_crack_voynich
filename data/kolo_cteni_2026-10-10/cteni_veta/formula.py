"""
Is 'd + the aiin sign' followed by 'o + k/t + e.. + y' a formula of the book?

Classes (RemoteFox: aiin, ain, air, aiir, ar are one sign; k and t, the number of e and ey / edy are free forms):
  A = d + (aiin | ain | air | aiir | ar)            daiin, dain, dair, daiir, dar
  B = o + (k | t) + e, ee or eee + (d)y              otey, okey, okeey, oteedy, okedy ...
  C = any word with a bench (ch, sh) that ends in y  ofchey, dshdy, opchedy, shdy ...
Counted inside lines, all loci but f57v: A then B; A then B then C; and what the same counts are when the
words of every line are shuffled (200 times). Where the pair stands in its line. Run from data/.
"""
import csv
import re
import random
from collections import Counter, defaultdict

A = re.compile(r"^d(aiin|ain|air|aiir|ar)$")
B = re.compile(r"^o[kt]e{1,3}d?y$")
C = re.compile(r"^.*(ch|sh).*y$")
rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
lines = defaultdict(list)
for r in rows:
    if r["page"] != "f57v":
        lines[f"{r['page']}.{r['locus']}"].append(r["written"])
words = [w for line in lines.values() for w in line]
print("tokens", len(words), "A", sum(bool(A.match(w)) for w in words), "B", sum(bool(B.match(w)) for w in words), "C", sum(bool(C.match(w)) for w in words))


def counts(text):
    pair = triple = first = 0
    for line in text:
        for at in range(len(line) - 1):
            if A.match(line[at]) and B.match(line[at + 1]):
                pair += 1
                first += at == 0
                if at + 2 < len(line) and C.match(line[at + 2]):
                    triple += 1
    return pair, triple, first


real = counts(lines.values())
print("A B pairs:", real[0], "of them first in the line:", real[1 + 1], "; A B C triples:", real[1])
rng = random.Random(5)
got = []
for _ in range(200):
    mixed = []
    for line in lines.values():
        line = line[:]
        rng.shuffle(line)
        mixed.append(line)
    got.append(counts(mixed))
for name, at in (("pairs", 0), ("triples", 1)):
    values = sorted(g[at] for g in got)
    print(f"shuffled lines, {name}: mean {sum(values) / len(values):.1f}, range {values[0]} to {values[-1]}; at least the real count in {sum(v >= real[at] for v in values)} of 200")
print()
print("the triples:")
for key, line in lines.items():
    for at in range(len(line) - 2):
        if A.match(line[at]) and B.match(line[at + 1]) and C.match(line[at + 2]):
            print(f"  {key:10s} place {at + 1} of {len(line)}: {' '.join(line[max(0, at - 2):at + 5])}")
print()
pairs = Counter()
for key, line in lines.items():
    for at in range(len(line) - 1):
        if A.match(line[at]) and B.match(line[at + 1]):
            pairs[(line[at], line[at + 1])] += 1
print("commonest A B pairs:", pairs.most_common(15))
