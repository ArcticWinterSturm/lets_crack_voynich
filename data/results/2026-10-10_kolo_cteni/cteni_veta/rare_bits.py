"""
How rare are the words of f66r.50 that the ring does not hold, and the pieces they share with ring words?
Text as written, all loci. Run from data/.
"""
import csv
import re
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
words = Counter(r["written"] for r in rows if r["page"] != "f57v")
where = defaultdict(list)
for r in rows:
    where[r["written"]].append(f"{r['page']}.{r['locus']}")
print("tokens outside f57v:", sum(words.values()), "types:", len(words))
for w in "pdaiin daiin oteedy otedy otey opchedy ofchey ofchedy opchey chap chefchy shddy chddy ypches shes ches pches cholpchd okedals okedal okeeod okeod okeody sholfordaiin qotar otalor fchedyr chedy odair ofaram pchof tchor".split():
    print(f"  {w:14s} {words[w]:5d}  {' '.join(where[w][:6]) if words[w] <= 6 else ''}")
for pattern in ("efch", "epch", "e[fp]ch", "ches$", "chees$", "[^e]es$", "eeod", "eod$", "edal", "ddy$", "^chap", "ap$", "lpch", "olp", "pchd$", "chd$", "aro$", "^dk", "^rk", "^ee", "^dd", "^dy", "fo$", "^so"):
    found = Counter({w: n for w, n in words.items() if re.search(pattern, w)})
    print(f"  /{pattern}/ types {len(found)}, tokens {sum(found.values())}: " + " ".join(f"{w}:{n}" for w, n in found.most_common(14)))
print()
print("first word of a paragraph (opens = 1, place = 1), paragraph text:")
first = Counter(r["written"] for r in rows if r["kind"] == "P" and r["opens"] == "1" and r["place"] == "1")
print("  paragraphs:", sum(first.values()))
print("  first glyph:", Counter(w[0] for w in first.elements()).most_common(12))
print("  commonest:", first.most_common(25))
with_daiin = Counter({w: n for w, n in first.items() if w.endswith("daiin") or w.endswith("dain")})
print("  ending in daiin/dain:", sum(with_daiin.values()), with_daiin.most_common(20))
second = Counter()
for r in rows:
    if r["kind"] == "P" and r["opens"] == "1" and r["place"] == "2":
        second[r["written"]] += 1
print("  second word of a paragraph, commonest:", second.most_common(20))
