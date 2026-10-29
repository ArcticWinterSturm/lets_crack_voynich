"""
Do paragraphs of the book open with the words of the start of ring 3, and do paragraph openings repeat at all?

First lines of paragraphs (opens = 1), text as written. Forms brought together: q before o dropped, t as k,
f as p, sh as ch, runs of e and of i as one, final edy as ey. Counted: openings whose second word is
o + k/t + e + y and third word o + p/f + ch + e + y (classes of 'otey ofchey'), openings whose first word is
tall sign + daiin, both at once; and every pair / triple of first words that stands at more than one
paragraph. Run from data/.
"""
import csv
import re
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
lines = defaultdict(list)
opens = {}
kind = {}
for r in rows:
    key = f"{r['page']}.{r['locus']}"
    lines[key].append(r["written"])
    opens[key] = r["opens"] == "1"
    kind[key] = r["kind"]
first = {key: words for key, words in lines.items() if opens[key] and kind[key] == "P"}
print("paragraph openings:", len(first))


def norm(word):
    word = re.sub(r"^qo", "o", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph").replace("sh", "ch")
    word = re.sub(r"t", "k", word)
    word = re.sub(r"f", "p", word)
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"i+", "i", word)
    word = re.sub(r"edy$", "ey", word)
    return word


B = re.compile(r"^oke+y$")
C = re.compile(r"^opche+y$")
D = re.compile(r"^[pkc]?daiin$|^[pk]dain$")
n1 = [k for k, w in first.items() if re.match(r"^[ptkf]daii?n$", w[0])]
n23 = [k for k, w in first.items() if len(w) > 2 and B.match(norm(w[1])) and C.match(norm(w[2]))]
n2 = [k for k, w in first.items() if len(w) > 1 and B.match(norm(w[1]))]
n3 = [k for k, w in first.items() if len(w) > 2 and C.match(norm(w[2]))]
print("first word tall sign + daiin:", len(n1), n1)
print("second word like otey:", len(n2), "; third word like ofchey:", len(n3), n3)
print("second like otey and third like ofchey:", len(n23), n23)
for k in n23:
    print("   ", k, " ".join(first[k]))
every = {key: words for key, words in lines.items() if kind[key] == "P"}
m23 = [k for k, w in every.items() for at in range(len(w) - 1) if B.match(norm(w[at])) and C.match(norm(w[at + 1]))]
print("anywhere in paragraph text, a word like otey followed by a word like ofchey:", len(m23))
for k in m23:
    w = every[k]
    print("   ", k, "¶" if opens[k] else " ", " ".join(w))
print()
for size in (2, 3):
    seen = defaultdict(list)
    for key, words in first.items():
        if len(words) >= size:
            seen[tuple(norm(w) for w in words[:size])].append(key)
    again = {gram: keys for gram, keys in seen.items() if len(keys) > 1}
    print(f"openings of {size} words that stand at more than one paragraph: {len(again)} of {len(seen)} different openings")
    for gram, keys in sorted(again.items(), key=lambda item: -len(item[1])):
        print("   ", " ".join(gram), ":", "; ".join(f"{k} ({' '.join(first[k][:size])})" for k in keys))
