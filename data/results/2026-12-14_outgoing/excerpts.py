"""Recheck the few surviving book settings by reading the whole pattern forward."""

from collections import defaultdict
from functools import lru_cache
import sys
from pathlib import Path

import numpy as np
from join import FORMS, corpora, read_book, reference, shifted
from repair import differences


def adjust(state,h):
    gap,last = divmod(state,2)
    return 2*((gap+(-h if last else h))%68)+last


def transitions(g,form):
    # Allow a third copy when looking for the doubled ending dy.
    n=len(form)
    target=form*3
    table=defaultdict(list)
    for s,row in g.items():
        for _,t,d,w,_ in row:
            for i in range(n):
                if target[i:].startswith(w) or w.startswith(form[i:]):
                    table[s,d%17,i].append((t,w))
    return table


def search(g,form,h,seq,table=None):
    n=len(form)
    target=form*3
    if table is None:
        table=transitions(g,form)
    @lru_cache(None)
    def step(state,r):
        out=set()
        found=set()
        for s,i,q in state:
            rest=target[i:]
            for t,w in table[s,r,i%n]:
                j=i+len(w)
                tag=0 if i==n else q+1 if q>=0 else -1
                if i<2*n and j>=2*n and w.startswith(target[i:2*n]):
                    found.add((2,tag))
                if j>=3*n and w.startswith(rest):
                    found.add((3,tag))
                if j<3*n and rest.startswith(w):
                    if j in (n,2*n):
                        t=adjust(t,h)
                    out.add((t,j,tag))
        return frozenset(out),tuple(found)
    start=frozenset((s,0,-1) for s in g)
    options=[step(start,x)[0] for x in range(17)]
    free=frozenset().union(*options)
    delta=differences([0]+seq)
    def collect(relax):
        doubles=set()
        triples=set()
        for i in range(len(delta)):
            state=free if (relax or i==0) else options[delta[i]]
            j=i+1
            while state and j<len(delta):
                state,hits=step(state,delta[j])
                for count,tag in hits:
                    if count==2:
                        doubles.add(j-tag)
                    else:
                        triples.add(j-tag)
                j+=1
        return doubles,triples
    fixed,triples=collect(False)
    _,loose=collect(True)
    step.cache_clear()
    return fixed,triples,loose


def width(sites,need):
    # Count distinct second-q input positions. The two forms cannot share
    # one position in an actual path, so also check the size of the union.
    left=0
    z=[0,0]
    best=10**9
    for right,(j,mask) in enumerate(sites):
        for k in range(2):
            z[k]+=int(k in mask)
        while min(z[k]-need[k] for k in range(2))>=0 and right-left+1>=sum(need):
            best=min(best,j-sites[left][0]+1)
            for k in range(2):
                z[k]-=int(k in sites[left][1])
            left+=1
    return best if best<10**9 else None


def main(root):
    c,n,raw=reference()
    if len(sys.argv)>2:
        from parallel import shared
        need=shared()
    else:
        need=np.array([c[10],c[15]])
    books=corpora.texts("latin")
    a=np.stack([np.fromfile(root/(name+".bin"),dtype=np.uint32).reshape(4624,len(books),71)
                for name in FORMS[2:]],axis=-1).astype(np.int64)[:,:,:68,:]
    candidates=np.argwhere(np.maximum(need-a,0).sum(axis=-1)<=1)
    print("candidates after one-start allowance",len(candidates),"unit raw",n,raw)
    for setting,j,h in candidates:
        a3,a4=divmod(int(setting),68)
        seq=read_book(books[j].name)
        g=shifted(a3,a4)
        checks=[search(g,f,int(h),seq) for f in FORMS[2:]]
        got=[len(r[0]) for r in checks]
        assert list(a[setting,j,h])==got
        sites=defaultdict(set)
        for k,item in enumerate(checks):
            for i in item[0]:
                sites[i].add(k)
        both=width(sorted(sites.items()),need)
        widths=[width(sorted(sites.items()),need-v) for v in ([1,0],[0,1])]
        print(a3,a4,h,books[j].name,"counts",got,"span",both,"allow one",widths,
              "triple dy",len(checks[1][1]),"free first",len(checks[1][2]),flush=True)


if __name__=="__main__":
    main(Path(sys.argv[1]))
