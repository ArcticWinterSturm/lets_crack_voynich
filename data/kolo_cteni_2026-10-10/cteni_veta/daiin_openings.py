"""
Paragraphs whose first word ends in daiin or dain, with their first six words; and where the words of the
class of 'ofchey' (o + p/f + ch + e.. + (d)y, q before o allowed) stand: section, kind of locus, first line
of a paragraph or not, place in the line. Run from data/.
"""
import csv
import re
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
lines = defaultdict(list)
meta = {}
for r in rows:
    key = f"{r['page']}.{r['locus']}"
    lines[key].append(r["written"])
    meta[key] = r
print("== paragraphs opening with a word that ends in daiin / dain")
for key, words in lines.items():
    if meta[key]["opens"] == "1" and meta[key]["kind"] == "P" and re.search(r"dai?in$", words[0]):
        print(f"   {key:10s} hand {meta[key]['hand']} {meta[key]['language']}  {' '.join(words[:7])}")
print()
C = re.compile(r"^q?o[pf]che{1,3}d?y$")
where = Counter()
first_line = Counter()
places = Counter()
total_first = sum(len(w) for k, w in lines.items() if meta[k]["opens"] == "1" and meta[k]["kind"] == "P")
total_p = sum(len(w) for k, w in lines.items() if meta[k]["kind"] == "P")
forms = Counter()
for key, words in lines.items():
    for at, w in enumerate(words):
        if C.match(w) and not key.startswith("f57v"):
            forms[w] += 1
            where[(meta[key]["kind"], meta[key]["picture"])] += 1
            if meta[key]["kind"] == "P":
                first_line[meta[key]["opens"] == "1"] += 1
                places[at + 1] += 1
print("== words like ofchey:", sum(forms.values()), forms.most_common(12))
print("   by kind of locus and section letter:", sorted(where.items(), key=lambda item: -item[1]))
print(f"   in paragraph text: first line of a paragraph {first_line[True]}, other lines {first_line[False]} (first lines hold {total_first} of {total_p} words = {100 * total_first / total_p:.1f} %)")
print("   place in the line:", sorted(places.items()))
B = re.compile(r"^q?o[kt]e{1,3}d?y$")
second = Counter()
for key, words in lines.items():
    if meta[key]["kind"] == "P":
        for at, w in enumerate(words):
            if B.match(w):
                second[(meta[key]["opens"] == "1", at + 1 if at < 4 else 5)] += 1
print("== words like otey in paragraph text, by (first line of paragraph, place 1..4 or later):", sorted(second.items()))
