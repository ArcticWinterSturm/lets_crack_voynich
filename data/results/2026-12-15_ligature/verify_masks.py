"""Independent substring tables with the I508 probability reader for flanks."""
from collections import defaultdict, Counter
import csv
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np
from moves import Reader
from join import shifted
from ligature import selection,convert,sites,RULES,PAIRS


class Audit:
    def __init__(self,a,b):
        self.rd = Reader(a,b)
        table = defaultdict(list)
        for s,row in shifted(a,b).items():
            for _,t,d,w,_ in row:
                for i in range(len(w)):
                    for j in range(i+1,len(w)+1):
                        if any(c in "ktpf" for c in w[i:j]):
                            table[i>0,j<len(w),w[i:j]].append((s,t,1<<(d%17)))
        self.lookup = {k:np.array(v).T for k,v in table.items()}

    @lru_cache(maxsize=8192)
    def compute(self,x):
        masks = [0]*len(x)
        n = len(x)
        for i in range(n):
            for j in range(i+1,min(i+9,n)+1):
                w = x[i:j]
                flags = [(False,False)]
                if i==0:
                    flags.append((True,False))
                if j==n:
                    flags.append((False,True))
                if i==0 and j==n:
                    flags.append((True,True))
                for u,v in flags:
                    row = self.lookup.get((u,v,w))
                    if row is None:
                        continue
                    s,t,d = row
                    allowed = np.ones(len(d),dtype=bool)
                    if i:
                        allowed &= self.rd.forward(x[:i])[s]>0
                    if j<n:
                        allowed &= self.rd.backward(x[j:])[t]>0
                    value = int(np.bitwise_or.reduce(d[allowed],initial=0))
                    for pos in range(i,j):
                        masks[pos] |= value
        return [masks[i] for i in sites(x)]


def verify(work):
    rows = selection()
    results = defaultdict(list)
    bysite = defaultdict(list)
    with (work/"masks.tsv").open() as f:
        for r in csv.DictReader(f,delimiter="\t"):
            a,b = int(r["a"]),int(r["b"])
            name,rule = r["key"],r["rule"]
            j = int(r["gallows_index"])
            x,y = int(r["mask"]),int(r["group_mask"])
            results[a,b,name,rule].append((x,y))
            bysite[name,j,r["letter"],r["P"]].append((x,y))
    checked = 0
    for a,b in PAIRS:
        audit = Audit(a,b)
        for key,h,p,parts,mixed,tag in rows:
            if tag!="B":
                continue
            for rule in RULES:
                words = [convert(w,rule).lower() for w in parts]
                full = audit.compute("".join(words))
                local = [m for w in words for m in audit.compute(w)]
                assert len(full)==len(local)
                assert list(zip(full,local))==results[a,b,key,rule],(a,b,key,rule)
                checked += len(full)
        print("checked",a,b,checked,"cumulative site-model pairs",flush=True)
    assert checked==sum(map(len,results.values()))
    with (work/"union.tsv").open("w") as out:
        print("key","gallows_index","letter","P","surviving_models","mask","group_mask","differences",
              sep="\t",file=out)
        for only_p in (False,True):
            for kind in (True,False):
                hist = Counter()
                counts = Counter()
                for (key,j,c,p),pairs in bysite.items():
                    assert len(pairs)==8
                    if c.isupper()!=kind or (only_p and p!="1"):
                        continue
                    x,y = map(int,np.bitwise_or.reduce(pairs,axis=0))
                    hist[x.bit_count()] += 1
                    counts["tighter"] += 0<x.bit_count()<y.bit_count()
                    counts["extra_forced"] += x.bit_count()==1 and y.bit_count()>1
                    if not only_p:
                        vals = ",".join(str(i) for i in range(17) if x>>i&1)
                        print(key,j,c,p,sum(bool(m) for m,_ in pairs),x,y,vals or "-",sep="\t",file=out)
                print("P" if only_p else "all","bench" if kind else "bare",sum(hist.values()),
                      sorted(hist.items()),dict(counts))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
