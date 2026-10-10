"""
Where does the book write two single signs side by side as two words, which pairs, and after which word?

A single sign = a word of one glyph (ch, sh, a run of i count as one; aiin, ar are not counted here).
All loci but f57v. Printed: pairs of neighbouring single signs with counts, every place with the word before
and after, and how many of the pairs are mark pairs of the wheel (o d, l o, s y, l m, f o, a r, v r, o k, d o).
The same with the certain spaces only (pairs divided by an uncertain space in the transcription are marked).
Run from data/.
"""
import csv
import re
from collections import Counter, defaultdict

GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
WHEEL = {("o", "d"), ("l", "o"), ("s", "y"), ("l", "m"), ("f", "o"), ("a", "r"), ("v", "r"), ("o", "k"), ("d", "o"), ("o", "l"), ("v", "s")}
rows = [r for r in csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE) if r["page"] != "f57v"]
lines = defaultdict(list)
for r in rows:
    lines[(r["page"], r["locus"], r["kind"])].append(r)
single = lambda w: len(GLYPH.findall(w)) == 1 and w != "?"
singles = Counter(r["written"] for r in rows if single(r["written"]))
print("single-sign words:", sum(singles.values()), singles.most_common(14))
pairs = Counter()
places = []
for (page, locus, kind), line in lines.items():
    words = [r["written"] for r in line]
    for at in range(len(words) - 1):
        if single(words[at]) and single(words[at + 1]):
            pairs[(words[at], words[at + 1])] += 1
            gap = line[at]["after"]
            places.append((f"{page}.{locus}", kind, words[at - 1] if at else "|", words[at], words[at + 1], words[at + 2] if at + 2 < len(words) else "|", gap))
print("pairs of neighbouring single signs:", sum(pairs.values()))
print("  ", pairs.most_common(30))
on_wheel = sum(n for pair, n in pairs.items() if pair in WHEEL)
print(f"   of them a mark pair of the wheel (in that order): {on_wheel}")
total = sum(singles.values())
expected = sum((singles[a] / total) * (singles[b] / total) for a, b in WHEEL) * sum(pairs.values())
print(f"   expected if the two signs were drawn by their own frequencies: {expected:.1f}")
print()
for place in places:
    key, kind, before, a, b, after, gap = place
    mark = " *" if (a, b) in WHEEL else "  "
    print(f"{mark} {key:10s} {kind} {before:14s} [{a}] [{b}] {after:14s} space: {gap}")
