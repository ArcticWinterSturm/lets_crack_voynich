"""
The opening of ring 3 as three classes, anywhere in a line of the book:
  A = (tall sign) + d + aiin sign      [ptkf]?d(aiin|ain|air|aiir|ar)
  B = (q) + o + k/t + e.. + (d)y       otey, oteedy, qoteedy, okeey ...
  C = (q) + o + tall sign + ch + e.. + (d)y   ofchey, opchedy, opchey, okchedy, otchey ...
Counted: A B C as three neighbouring words; the same with the words of every line shuffled (300 times) and
with the words of every page shuffled inside the page keeping first lines of paragraphs apart from other lines.
Run from data/.
"""
import csv
import re
import random
from collections import defaultdict

A = re.compile(r"^[ptkf]?d(aiin|ain|air|aiir|ar)$")
B = re.compile(r"^q?o[kt]e{1,3}d?y$")
C = re.compile(r"^q?o[ptkf]che{1,3}d?y$")
rows = [r for r in csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE) if r["page"] != "f57v"]
lines = defaultdict(list)
opens = {}
for r in rows:
    key = (r["page"], r["locus"])
    lines[key].append(r["written"])
    opens[key] = r["opens"] == "1"
words = [w for line in lines.values() for w in line]
print("tokens", len(words), "A", sum(bool(A.match(w)) for w in words), "B", sum(bool(B.match(w)) for w in words), "C", sum(bool(C.match(w)) for w in words))


def hits(text):
    found = []
    for key, line in text.items():
        for at in range(len(line) - 2):
            if A.match(line[at]) and B.match(line[at + 1]) and C.match(line[at + 2]):
                found.append((key, at, " ".join(line[at:at + 3])))
    return found


real = hits(lines)
print("A B C in the book:", len(real))
for key, at, text in real:
    print(f"   {key[0]}.{key[1]} {'¶' if opens[key] else ' '} word {at + 1} of {len(lines[key])}: {text}")
rng = random.Random(11)
inside = []
for _ in range(300):
    mixed = {}
    for key, line in lines.items():
        line = line[:]
        rng.shuffle(line)
        mixed[key] = line
    inside.append(len(hits(mixed)))
print(f"words shuffled inside every line: mean {sum(inside) / len(inside):.2f}, at least {len(real)} in {sum(v >= len(real) for v in inside)} of 300")
pools = defaultdict(list)
for key, line in lines.items():
    pools[(key[0], opens[key])] += line
across = []
for _ in range(300):
    mixed = {}
    shuffled = {pool: rng.sample(ws, len(ws)) for pool, ws in pools.items()}
    used = defaultdict(int)
    for key, line in lines.items():
        pool = (key[0], opens[key])
        mixed[key] = shuffled[pool][used[pool]:used[pool] + len(line)]
        used[pool] += len(line)
    across.append(len(hits(mixed)))
print(f"words shuffled inside every page, first lines of paragraphs kept apart: mean {sum(across) / len(across):.2f}, at least {len(real)} in {sum(v >= len(real) for v in across)} of 300")
