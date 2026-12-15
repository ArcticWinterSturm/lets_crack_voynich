"""Direct string counts, independent of the minimal-suffix search."""
from collections import Counter
import csv
from pathlib import Path
import re
import sys

from bounds import accepts, source, trans
from panel import panel

work = Path(sys.argv[1])
rows = {k:x for k,_,_,x,_ in panel()}
inventory = {k:words for k,_,words in source()}
with (work/"blockers.tsv").open() as f:
    summary = {r["text"]:r for r in csv.DictReader(f, delimiter="\t")}
totals = Counter()
letters = Counter()
observations = Counter()
affected = Counter()
families = Counter()
shapes = Counter()
runs = Counter()
checks = ("ain","aiin","aiiin","ir","ckh","cth","cph","cfh")
for key,words in inventory.items():
    text = "".join(words)
    assert re.fullmatch("[a-z]+",text)
    hits = {w:[m.start() for m in re.finditer(f"(?={w})",text)]
            for w in summary if w in text}
    totals.update({w:len(pos) for w,pos in hits.items()})
    if key not in rows:
        continue
    assert text == rows[key]
    observations.update({w:len(pos) for w,pos in hits.items()})
    affected.update(hits.keys())
    for w in checks:
        count = sum(s.count(w) for s in words)
        shapes[w] += count
        runs[w] += count>0
    bench = set()
    offset = 0
    for word in words:
        for m in re.finditer("c[ktpf]h",word):
            bench.update((offset+m.start(),offset+m.start()+1))
        offset += len(word)
    kinds = set()
    for w,pos in hits.items():
        for i in pos:
            if len(w)==2 and i in bench:
                tag = "bench"
            elif w in ("ain","iii"):
                tag = "ain/iii"
            elif w == "ir":
                tag = "ir"
            else:
                tag = "other"
            kinds.add(tag)
            letters[tag] += 1
    families["+".join(sorted(kinds)) or "none"] += 1

for w,r in summary.items():
    assert (totals[w],observations[w],affected[w]) == tuple(
        int(r[k]) for k in ("book_occurrences","occurrences","runs"))
print("verified blocker counts for",len(summary),"forms")
iwords = [w for w in trans if "i" in w]
print("emissions with i",len(iwords),"with i outside aiin",sum("i" in w.replace("aiin","") for w in iwords))
for w in checks:
    print(w,"within groups", shapes[w],"runs",runs[w],"dictionary",int(accepts(w,False)))
print("bench forms",sum(shapes[w] for w in checks[4:]))
print("obstructions",sorted(letters.items()))
for tag in ("bench","ain/iii","ir","other"):
    print("affected",tag,sum(v for k,v in families.items() if tag in k))
print("all obstructions inside benches or ain/iii",
      sum(v for k,v in families.items() if k != "none" and "other" not in k and "ir" not in k))
print("all obstructions inside benches or ain/iii or ir",
      sum(v for k,v in families.items() if k != "none" and "other" not in k))
print("mutually exclusive run counts")
for k,v in sorted(families.items()):
    print(k,v)
