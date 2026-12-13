from box.sources import manuscript
from collections import Counter
import numpy as np
from math import comb
from itertools import permutations
rng=np.random.default_rng(855)
N=2000
def count(a,starts,sizes):
    totals=np.add.reduceat(a,starts,axis=1,dtype=np.int32)
    return np.stack([(totals*(totals-1)//2).sum(1),(totals>=5).sum(1),sum((a[:,start:start+size-3]&a[:,start+1:start+size-2]&a[:,start+2:start+size-1]&a[:,start+3:start+size]).sum(1) for start,size in zip(starts,sizes) if size>=4)],axis=1)
def study():
    groups=Counter()
    for page in manuscript.pages():
        lines=[l for l in page.lines() if l]
        sizes=list(map(len,lines))
        if max(sizes,default=0)<4:continue
        starts=np.cumsum([0]+sizes[:-1])
        words=[w.readings()[0] for l in lines for w in l]
        q=np.array([w[:1]==('q',) for w in words])
        a=np.array([w[:3]==('q','o','k') for w in words])
        if sum(a)<2:continue
        for mode,mask in [('page',np.ones_like(a)),('q',q)]:
            v=np.tile(a,(N+1,1))
            v[1:,mask]=rng.permuted(v[1:,mask],axis=1)
            assert (v.sum(1)==a.sum()).all()
            c=count(v,starts,sizes)
            for name in ['all',page.hand,page.name]:
                groups[mode,name]+=c
            if page.name=='f66r':
                print(mode,'f66r',sum(a),sum(mask),[(''.join(x)) for x in words if x[:1]==('q',)])
    for key in ['all','1','2','3','f66r','f75r','f103r','f77r']:
        for mode in ['page','q']:
            x=groups[mode,key]
            print(key,mode,x[0],x[1:].mean(0).round(3),np.quantile(x[1:],[.025,.975],axis=0).T.tolist())
study()
