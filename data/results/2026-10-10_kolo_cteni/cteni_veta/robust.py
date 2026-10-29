"""
Two checks. (1) Three-word paragraph openings that stand at more than one paragraph, under three ways of
bringing forms together: none; the one of openings.py; a looser one (the tall sign that opens the paragraph
dropped, aiin / ain / air / aiir / ar as one sign, y and dy at the end as one). (2) The word that follows
shes: its length in signs against 20000 draws of as many words that follow other words. Run from data/.
"""
import csv
import re
import random
from collections import defaultdict

GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
rows = [r for r in csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE) if r["page"] != "f57v"]
lines = defaultdict(list)
meta = {}
for r in rows:
    k = f"{r['page']}.{r['locus']}"
    lines[k].append(r["written"])
    meta[k] = r
first = {k: w for k, w in lines.items() if meta[k]["kind"] == "P" and meta[k]["opens"] == "1" and len(w) >= 3}


def plain(word, place):
    return word


def merged(word, place):
    word = re.sub(r"^qo", "o", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph").replace("sh", "ch")
    word = word.replace("t", "k").replace("f", "p")
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"i+", "i", word)
    return re.sub(r"edy$", "ey", word)


def loose(word, place):
    if place == 0:
        word = re.sub(r"^[ptkf]", "", word)
    word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    word = merged(word, place)
    return re.sub(r"dy$", "y", word)


for name, norm in (("as written", plain), ("forms brought together", merged), ("looser", loose)):
    seen = defaultdict(list)
    for k, w in first.items():
        seen[tuple(norm(x, at) for at, x in enumerate(w[:3]))].append(k)
    again = {g: ks for g, ks in seen.items() if len(ks) > 1}
    print(f"{name}: {len(first)} openings, {len(seen)} different, repeated {len(again)}: " + "; ".join(f"{' '.join(g)} at {', '.join(ks)}" for g, ks in again.items()))
print()
after = []
every = []
for k, w in lines.items():
    for at in range(len(w) - 1):
        size = len(GLYPH.findall(w[at + 1]))
        every.append(size)
        if w[at] == "shes":
            after.append((k, w[at + 1], size))
after.append(("f57v ring 3", "o", 1))
mean = sum(s for *_, s in after) / len(after)
rng = random.Random(4)
draws = [sum(rng.sample(every, len(after))) / len(after) for _ in range(20000)]
print("after shes:", ", ".join(f"{w} ({k})" for k, w, s in after))
print(f"mean length {mean:.2f} signs over {len(after)} places; words after any word {sum(every) / len(every):.2f}; draws as short or shorter {sum(d <= mean for d in draws) / len(draws):.4f}")
