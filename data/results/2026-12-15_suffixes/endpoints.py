"""Measure all admissible suffix lengths, with no character cap."""
from collections import Counter,defaultdict
from pathlib import Path
import random
import re
import sys
import numpy as np
from compare import SHORT
from layers import devices,suffix,wheel
from reference import panels
from plant import write
from join import shifted


def counts(lib,x):
    z = np.zeros(5,int)
    for v in x.split("m"):
        if v:
            a = suffix(lib,v)
            lost = a<a.max(0)
            z[:4] += lost.sum(1)
            z[4] += lost.any(0).sum()
    return z


def report(rows,lib,out,tag):
    info = defaultdict(Counter)
    ids = defaultdict(set)
    for key,h,p in rows:
        f = re.match("f[0-9]+",key)[0]
        x = "".join(p)
        group = [i for i,w in enumerate(p) for c in w]
        for hand in (h,"all"):
            if x.strip("m"):
                ids[hand,"folios"].add(f)
                info[hand]["stretches"] += 1
        for match in re.finditer("[^m]+",x):
            v = match[0]
            a = suffix(lib,v)
            for hand in (h,"all"):
                info[hand]["endpoints"] += len(v)
            for j in np.flatnonzero(a.min(0)!=a.max(0)):
                pos = match.start()+j
                for hand in (h,"all"):
                    info[hand]["disagree"] += 1
                    ids[hand,"exposed"].add(key)
                    ids[hand,"affected"].add(f)
                for i,b in enumerate(SHORT):
                    n = a[i,j]
                    if n==a[:,j].max():
                        continue
                    lost = x[pos-n:pos+1]
                    minimal = n==0 or a[i,j-1]>=n
                    internal = group[pos-n]==group[pos]
                    for hand in (h,"all"):
                        info[hand][b] += 1
                        ids[hand,b,"strings"].add(lost)
                        ids[hand,b,"folios"].add(f)
                        if internal:
                            ids[hand,b,"internal"].add(f)
                        if minimal:
                            ids[hand,b,"minimal"].add(lost)
                    print(tag,key,h,pos,*a[:,j],b,lost,int(internal),int(minimal),sep="\t",file=out)
    print(tag,"hand stretches folios endpoints different affected_stretches affected_folios losses")
    for h in sorted(info):
        z = info[h]
        print(h,z["stretches"],len(ids[h,"folios"]),z["endpoints"],z["disagree"],
              len(ids[h,"exposed"]),len(ids[h,"affected"]),*[z[b] for b in SHORT])
    print("b types minimal_types folios internal_folios")
    for b in SHORT:
        print(b,*(len(ids["all",b,k]) for k in ("strings","minimal","folios","internal")),
              sorted(ids["all",b,"minimal"])[:10])
    return np.array([info["all"][k] for k in [*SHORT,"disagree"]])


def shuffle(rows,lib):
    rng = random.Random(152610)
    for _ in range(49):
        z = np.zeros(5,int)
        for k,h,p in rows:
            q = p.copy()
            rng.shuffle(q)
            z += counts(lib,"".join(q))
        yield z


def plants(rows,lib):
    for i,b in enumerate(SHORT):
        rng = random.Random(152620+b)
        edges = defaultdict(list)
        for s,row in shifted(13,b).items():
            for e in row:
                edges[s,e[2]%17].append(e)
        ties = Counter()
        for _ in range(10):
            z = np.zeros(5,int)
            for k,h,p in rows:
                x = write(sum(map(len,p)),rng,False,edges)[0]
                z += counts(lib,x)
            assert z[i]==0
            ties[int((z[:4]==0).sum())] += 1
        print("planted",b,"ties",sorted(ties.items()),flush=True)


if __name__=="__main__":
    root = Path(sys.argv[1])
    rows = sum(panels().values(),[])
    with (root/"losses.tsv").open("w") as out:
        print("table","key","hand","index",*SHORT,"loser","suffix","internal","minimal",sep="\t",file=out)
        for name,r in zip(("drawn","deal"),devices()):
            lib = wheel(root,r)
            z = report(rows,lib,out,name)
            out.flush()
            s = np.stack(list(shuffle(rows,lib)))
            print("shuffled min",*s.min(0),"means",*(f"{v:.4f}" for v in s.mean(0)),"max",*s.max(0),flush=True)
            if name=="drawn":
                plants(rows,lib)
