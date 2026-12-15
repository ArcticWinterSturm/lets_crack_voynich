"""Post hoc exclusion of labels and every other non-P transcription locus."""
from collections import Counter
import csv
from pathlib import Path
import numpy as np
from panel import LOCUS
from chains import chains, propagate, Reader
from single import KEYS, FIXED, TAGS

where = Path(__file__).resolve().parent
kind = {}
for line in Path("ZL3b-n.txt").read_text().splitlines():
    m = LOCUS.match(line)
    if m:
        name = m[1]+"."+m[2]
        assert name not in kind or kind[name]==m[4]
        kind[name] = m[4]


def report(rows,label):
    labels = [kind[r[0].rsplit(".",1)[0]] for r in rows]
    print(label,"locus types",sorted(Counter(labels).items()))
    useful = [r[0] for r in rows if any(r[1]) and not all(r[1])]
    print("discriminating",[(name,kind[name.rsplit(".",1)[0]]) for name in useful])
    for tag in sorted(set(labels)):
        items = [r for r,l in zip(rows,labels) if l==tag]
        z = np.sum([r[2] for r in items],axis=0)
        print(tag,"runs",len(items),"possible",sum(any(r[1]) for r in items),
              "min",min(z),"max",max(z),"fixed",z[FIXED].tolist())
        if tag=="P":
            kept = z
    return kept


rows = []
with (where/"single_sites.tsv").open() as f:
    for row in csv.DictReader(f,delimiter="\t"):
        mask = np.array([str(q) in row["admissible"] for q in range(4)])
        rows.append((row["stretch"],mask,mask[KEYS[:,"ktpf".index(row["letter"])]]))
single = report(rows,"one")
rows = []
reader = Reader(13,32)
for name,_,_,letters,parts in chains():
    mask = propagate(reader,parts)
    weights = 4**np.arange(len(letters)-1,-1,-1)
    rows.append((name,mask,mask[KEYS[:,letters]@weights]))
multi = report(rows,"multiple")
all_p = single+multi
print("P pooled best",max(all_p),"keys",[TAGS[i] for i in np.flatnonzero(all_p==max(all_p))],
      "within 0..2",[int((all_p>=all_p.max()-n).sum()) for n in range(3)])
