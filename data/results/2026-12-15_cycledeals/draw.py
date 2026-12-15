"""Reproduce the I510 reference sampling with independent NumPy seeds."""
from collections import defaultdict
import sys
import numpy as np
from pathlib import Path
from deal import Discs,RINGS,cut,SPECIAL,layout,arcs,dealt
from windows import model

DEVICE=Discs.drawn()
BASE={k:list(cut.ring_atoms(k,cut.UNIT)) for k in RINGS}
POOLS={}
for k,arr in BASE.items():
    pools=defaultdict(list)
    for i,group in enumerate(arr):
        if (k,i)==(4,8) or any(t.text in SPECIAL for t in group):
            continue
        if k==1 and any('i' in t.text for t in group):
            continue
        pools[len(group)].append(i)
    POOLS[k]=list(pools.values())


def make(r,a,b):
    g=arcs(r,(a,b))
    for s,row in g.items():
        for i,(_,t,d,w,f) in enumerate(row):
            if s%2==0 and t%2 and (d-s//2)%68==11 and r[1][(d-a)%68][0]:
                row[i]=(s,t,d,w+"e",f)
    return g


def draw(seed):
    rng=np.random.default_rng(seed)
    for trial in range(1,10001):
        perm={}
        for k in RINGS:
            ix=np.arange(len(BASE[k]))
            for pool in POOLS[k]:
                ix[pool]=rng.permutation(pool)
            perm[k]=ix.tolist()
        items={k:[BASE[k][j] for j in perm[k]] for k in RINGS}
        r=layout(DEVICE,cut.UNIT,False,inscriptions=items)
        assert r[4][11][1]=="e"
        table=make(r,13,32)
        sources=set()
        ok=True
        for s,row in table.items():
            for _,t,d,w,_ in row:
                if "i" in w:
                    sources.add((t%2,(d+(s%2-t%2)*(s//2))%68))
                    ok &= w.endswith("aiin") and w.count("i")==2
                ok &= len(w)<10
        if ok and len(sources)==9:
            return trial,perm,r
    raise RuntimeError(seed)


def export(root,index):
    if index==-1:
        trial,seed,perm=0,0,{k:list(range(len(BASE[k]))) for k in RINGS}
        g=model(15)
    else:
        seed=151511 if index==0 else 527000+index
        trial,perm,r=draw(seed)
        g=make(r,15,52)
        if index==0:
            ref=dealt()
            assert trial==ref[0] and r==ref[1] and g==model(0)
    assert not any('q' in w[1:] for row in g.values() for _,t,d,w,f in row)
    with (root/f"{index}.perm").open('w') as f:
        print(index,seed,trial,*[','.join(map(str,perm[k])) for k in RINGS],sep='\t',file=f)
    with (root/f"{index}.edges").open('w') as f:
        print(sum(map(len,g.values())),file=f)
        for s in range(136):
            for _,t,d,w,_ in g[s]:
                print(s,t,d,w,file=f)


if __name__=="__main__":
    root=Path(sys.argv[1])
    for j in range(int(sys.argv[2]),int(sys.argv[3])+1):
        export(root,j)
