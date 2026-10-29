"""
Are the words of rings 1 and 3 words of the first lines of paragraphs?

For every ring word: how many times it stands in paragraph text and how many of those in the first line of a
paragraph (the first lines hold about a fifth of the words). The same for its class: forms brought together
(q before o dropped, t as k, f as p, sh as ch, cth as ckh, cfh as cph, runs of e and i as one, final edy as
ey) and the tall signs p and f written k (first lines write p, f where other lines write k, t), so that a
class is not a first-line class only because of its tall sign. Then: of all words of the book's first lines
and of its other lines, what share is a ring word (exact / by class), with rings read as a text of the same
length drawn from first lines or from other lines as the yardstick. Run from data/.
"""
import csv
import re
import random
from collections import Counter, defaultdict

RING3 = "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal daiin aiin otal daro".split()
RING1 = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin".split()
rows = [r for r in csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE) if r["kind"] == "P" and "?" not in r["written"]]


def norm(word):
    word = re.sub(r"^qo", "o", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph").replace("sh", "ch")
    word = word.replace("t", "k").replace("f", "p").replace("p", "k")
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"i+", "i", word)
    word = re.sub(r"edy$", "ey", word)
    return word


first = [r["written"] for r in rows if r["opens"] == "1"]
other = [r["written"] for r in rows if r["opens"] != "1"]
print(f"first lines of paragraphs: {len(first)} words; other lines: {len(other)}; share of first lines {len(first) / (len(first) + len(other)):.3f}")
exact_first, exact_other = Counter(first), Counter(other)
class_first, class_other = Counter(map(norm, first)), Counter(map(norm, other))
print("word        exact: first/all      class: first/all   share")
for word in dict.fromkeys(RING3 + RING1):
    a, b = exact_first[word], exact_other[word]
    c, d = class_first[norm(word)], class_other[norm(word)]
    print(f"{word:11s} {a:4d}/{a + b:<5d} {100 * a / (a + b) if a + b else 0:5.0f}%     {c:4d}/{c + d:<5d} {100 * c / (c + d) if c + d else 0:5.0f}%   {norm(word)}")
ring = RING3 + RING1
classes = {norm(w) for w in ring}
share = lambda words: sum(norm(w) in classes for w in words) / len(words)
print()
print(f"share of words whose class is a ring class: first lines {share(first):.3f}, other lines {share(other):.3f}")
weight_first = sum(class_first[norm(w)] for w in set(map(norm, ring)))
for name, words in (("ring 3", RING3), ("ring 1", RING1)):
    got = [class_first[norm(w)] / (class_first[norm(w)] + class_other[norm(w)]) for w in words if class_first[norm(w)] + class_other[norm(w)] >= 5]
    print(f"{name}: words with a class of five or more places: {len(got)}; mean share of first lines {sum(got) / len(got):.3f} (book {len(first) / (len(first) + len(other)):.3f})")
rng = random.Random(2)
book = [norm(r["written"]) for r in rows]
flag = [r["opens"] == "1" for r in rows]
total = Counter(book)
in_first = Counter(w for w, f in zip(book, flag) if f)
kept = [w for w in book if total[w] >= 5]
means = []
for _ in range(2000):
    sample = rng.sample(kept, 30)
    means.append(sum(in_first[w] / total[w] for w in sample) / 30)
means.sort()
print(f"30 words drawn from the text (classes of five or more places): mean share of first lines {sum(means) / len(means):.3f}, 95 % of draws below {means[int(0.95 * len(means))]:.3f}, 99 % below {means[int(0.99 * len(means))]:.3f}")
