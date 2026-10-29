"""
Which words close paragraphs, and is the last word of the ring-3 formula (shes; on the leaf ypches) one of them?

Paragraph text. A word closes a paragraph when it is the last word of a line with closes = 1. For every word
that stands five times or more: how often it closes a paragraph, against the book's rate. The same for
families by ending (word ends in ches / shes / chees / shees; in es; in am; in aiin ...). Also: the last
words of all paragraphs by their last two signs. Run from data/.
"""
import csv
import re
import math
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
text = [r for r in rows if r["kind"] == "P"]
total = len(text)
closing = [r for r in text if r["closes"] == "1" and r["place"] == r["length"]]
rate = len(closing) / total
print(f"paragraph text {total} words; paragraph-closing words {len(closing)}; rate {rate:.4f}")
count = Counter(r["written"] for r in text)
close = Counter(r["written"] for r in closing)


def tail(k, n, p):
    below = sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log(1 - p)) for i in range(k))
    return max(0.0, 1.0 - below)


ranked = sorted(((tail(close[w], count[w], rate), w) for w in count if count[w] >= 5 and close[w] >= 2))
print("words that close paragraphs most above the rate (word, closes, stands, chance):")
for p, w in ranked[:25]:
    print(f"   {w:12s} {close[w]:3d} of {count[w]:4d}  {p:.2e}")
print()
for name, pattern in (("ends in ches or shes", r"(ch|sh)es$"), ("ends in chees or shees", r"(ch|sh)ees$"), ("ends in es", r"es$"), ("ends in s", r"s$"), ("ends in am", r"am$"), ("ends in m", r"m$"), ("ends in aiin", r"aiin$"), ("ends in dy", r"dy$"), ("ends in ly", r"ly$"), ("ends in ry", r"ry$"), ("is shes / ches / chees / shees", r"^(ch|sh)e{1,2}s$")):
    n = sum(c for w, c in count.items() if re.search(pattern, w))
    k = sum(c for w, c in close.items() if re.search(pattern, w))
    print(f"{name:32s} closes {k:3d} of {n:5d} = {100 * k / max(1, n):5.1f} %  (book {100 * rate:.1f} %), chance of that many {tail(k, n, rate):.2e}")
print()
print("paragraphs closed by a word that ends in (ch|sh)e+s:")
lines = defaultdict(list)
for r in text:
    lines[(r["page"], r["locus"])].append(r["written"])
for r in closing:
    if re.search(r"(ch|sh)e+s$", r["written"]):
        print(f"   {r['page']}.{r['locus']} hand {r['hand']}: … {' '.join(lines[(r['page'], r['locus'])][-6:])}")
print()
print("where shes, ches, chees, shees stand in their line (place of length), paragraph text:")
for r in text:
    if re.match(r"^(ch|sh)e{1,2}s$", r["written"]):
        print(f"   {r['written']:6s} {r['page']}.{r['locus']:4s} place {r['place']} of {r['length']} {'closes paragraph' if r['closes'] == '1' and r['place'] == r['length'] else ''}")
