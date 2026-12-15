"""Audit the main opening table and vary prefix sampling on fixed openings."""
from pathlib import Path
import math
import csv
import sys
import numpy as np
from scipy.special import expit
from leaf import data,meta,y,held_out,leaf,design,score


def check(hand,log,out):
    all_pages,m,early,late,rows = design(hand)
    raw = [r for r in log if r["hand"]==hand]
    assert len(raw)==len(rows)
    for r,pages in zip(raw,rows):
        t,b,c,d = pages
        assert [r[k] for k in ("target","reverse","facing","fourth")]==list(pages)
        assert t[:-1]==b[:-1] and c[:-1]==d[:-1] and t[-1]!=b[-1] and c[-1]!=d[-1]
        assert meta[t]["B"]!=meta[c]["B"] and len({meta[p]["Q"] for p in pages})==1
        assert abs(ord(meta[t]["P"])-ord(meta[c]["P"]))==1
        assert abs(ord(meta[t]["P"])-ord(meta[b]["P"]))==1
        assert abs(ord(meta[t]["P"])-ord(meta[d]["P"]))==2
        assert all(len(early[p])==m for p in pages)
        assert all(int(data[s].locus.split(".")[1])<int(data[i].locus.split(".")[1])
                   for s in early[t] for i in late[t])
        assert len(late[t])==int(r["late"])
        v = held_out(tuple(sorted({leaf(t),leaf(c)})))
        for k,p in zip(("own","reverse","facing","fourth"),pages):
            shift = sum(data[i].double-1/(1+math.exp(-v[i])) for i in early[p])*4/(m+4)
            gain = sum(math.log2((1+math.exp((1-2*y[i])*v[i]))/
                                 (1+math.exp((1-2*y[i])*(v[i]+shift)))) for i in late[t])
            assert abs(gain-float(r[k+"_bits"]))<1e-7
    print("verified",hand,len(raw),"target pages",len(raw)*4,"gains")
    if hand=="1":
        return
    pages = sorted({p for row in rows for p in row},key=lambda p:meta[p]["P"])
    first,second = {},{}
    for p in pages:
        lines = list(dict.fromkeys(data[i].locus for i in all_pages[p]))
        split = set(lines[:len(lines)//2])
        first[p] = [i for i in all_pages[p] if data[i].locus in split]
        second[p] = [i for i in all_pages[p] if data[i].locus not in split]
        print(hand,p,meta[p]["B"],len(all_pages[p]),int(y[all_pages[p]].sum()),
              int(y[early[p]].sum()),len(first[p]),len(second[p]),sep="\t",file=out)
    effects = {k:sum(float(r["reverse_bits"])-float(r["facing_bits"]) for r in raw if leaf(r["target"])==k)
               for k in sorted({leaf(t[0]) for t in rows})}
    worst = min(effects,key=effects.get)
    rng = np.random.default_rng(151580+int(hand))
    records = []
    for row in rows:
        t = row[0]
        leaves = tuple(sorted(set(map(leaf,row))))
        z = held_out(leaves)
        m = min(16,*(len(first[p]) for p in row))
        assert m>0
        target = second[t]
        base = score(z[target],y[target]).sum()
        terms = []
        for p in row:
            ids = first[p]
            picks = np.vstack((ids[:m],ids[-m:],rng.permuted(np.broadcast_to(ids,(500,len(ids))),axis=1)[:,:m]))
            dx = (y[picks]-expit(z[picks])).sum(1)*4/(m+4)
            gain = score(z[target]+dx[:,None],y[target]).sum(1)-base
            terms.append([gain[0],gain[1],gain[2:].mean()])
        records.append((leaves,len(target),m,np.array(terms).T))
    for exclude in (None,worst):
        sub = [r for r in records if exclude not in r[0]]
        n = sum(r[1] for r in sub)
        gains = np.sum([r[3] for r in sub],axis=0)/n
        print("omit leaf",exclude,"target pages",len(sub),"late n",n,"source range",
              min(r[2] for r in sub),max(r[2] for r in sub))
        for key,g in zip(("first","last","sample"),gains):
            print(key,"gains",*(f"{v:+.6f}" for v in g),"reverse minus facing %+.6f"%(g[1]-g[2]))


if __name__=="__main__":
    work = Path(sys.argv[1])
    with (work/"openings.tsv").open() as f:
        log = list(csv.DictReader(f,delimiter="\t"))
    with (work/"pages.tsv").open("w") as out:
        print("hand","page","sheet","n","double","double_first8","first_half_n","second_half_n",
              sep="\t",file=out)
        for hand in ("2","3","1"):
            check(hand,log,out)
