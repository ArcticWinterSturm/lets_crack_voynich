"""Smooth prediction of terminal i from different stems on other lines."""
from collections import defaultdict
from pathlib import Path
import re
import ctypes
import os
import sys
import numpy as np
from crossending import read
from localcount import panels, rearrange, tail


def accelerated():
    if "NEARBY_LIB" not in os.environ:
        return None
    f = ctypes.CDLL(os.environ["NEARBY_LIB"]).scores
    i = ctypes.c_int
    d = np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    l = np.ctypeslib.ndpointer(np.int64,flags="C_CONTIGUOUS")
    f.argtypes = [i,i,i,d,l,i,l,l,d,d,d]
    f.restype = None
    return f


fast = accelerated()


class Predictor:
    def __init__(self,q,rows):
        self.q = q
        self.folio = re.match("f[0-9]+",q.name)[0]
        self.line = q.mean.argmax(1)
        assert [r.locus for r in rows]==[q.lines[i] for i in self.line]
        self.stem = np.array([r.stem for r in rows])
        sources = (self.line[:,None]!=self.line)&(self.stem[:,None]!=self.stem)
        self.ids = np.where(sources.sum(1)>=3)[0]
        self.S = sources[self.ids].astype(float)
        self.n = self.S.sum(1)
        self.L = self.line[self.ids]

    def score(self,y,pos=None,width=4):
        # y: panels x sites. pos: independent maps from line to position.
        p = (y@self.S.T+.5)/(self.n+1)
        if pos is None:
            pos = np.arange(self.q.n)[None,:]
        distances = abs(pos[:,self.L,None]-pos[:,None,self.line])
        w = np.exp(-distances/width)*self.S
        counts = y@w[0].T if len(w)==1 else (w@y[:,:,None])[:,:,0]
        near = (counts+4*p)/(w.sum(2)+4)
        b = .75*p+.25*near
        return np.log2(np.where(y[:,self.ids]>0,b/p,(1-b)/(1-p))).sum(1)

    def permutations(self,y,draws,first,second):
        k = len(y)
        values = np.empty((k*draws,2))
        for a in range(0,len(values),256):
            b = min(a+256,len(values))
            which = np.arange(a,b)//draws
            pos = np.broadcast_to(np.arange(self.q.n),(b-a,self.q.n)).copy()
            rearrange(pos,self.q.divisions,first)
            if fast is None:
                values[a:b,0] = self.score(y[which],pos)
            else:
                out = np.empty(b-a)
                fast(b-a,self.q.count,len(self.ids),y[which],pos,self.q.n,self.line,self.ids,
                     self.S,np.exp(-np.arange(self.q.n)/4),out)
                if a==0:
                    np.testing.assert_allclose(out[:8],self.score(y[which[:8]],pos[:8]),atol=1e-10)
                values[a:b,0] = out
            labels = rearrange(y[which],self.q.stems,second)
            values[a:b,1] = self.score(labels)
        return values.reshape(k,draws,2)

    def plant(self,mode,rng):
        q = self.q
        if mode=="ar":
            z = rng.normal(size=(100,q.n))
            for j in range(1,q.n):
                z[:,j] = .8*z[:,j-1]+.6*z[:,j]
            delta = .2*z
        else:
            sign = rng.choice([-1,1],(100,1))
            delta = float(mode)*sign*((np.arange(q.n)>=q.n//2)-.5)
        p = np.clip(q.y.mean()+delta[:,self.line],0,1)
        return (rng.random(p.shape)<p).astype(float)


def sets():
    rows = defaultdict(list)
    for r in read():
        if r.ending=="n":
            rows[r.hand,r.page].append(r)
    return {h:[Predictor(q,rows[h,q.name]) for q in qq] for h,qq in panels().items()}


def observed(h,items,out):
    first,second = [np.random.default_rng(s+int(h)) for s in (151950,151960)]
    result = []
    draws = np.zeros((1999,2))
    for a in items:
        q = a.q
        y = q.y[None,:]
        curve = [a.score(y,width=d)[0] for d in (1,2,4,8)]
        back = a.score(y,np.arange(q.n)[None,::-1])[0]
        np.testing.assert_allclose(back,curve[2],atol=1e-10)
        result.append(curve)
        draws += a.permutations(y,1999,first,second)[0]
        print(h,q.name,q.count,len(a.ids),*(f"{v:+.9f}" for v in curve),sep="\t",file=out)
    n = np.array([len(a.ids) for a in items])
    leaves = np.array([a.folio for a in items])
    result = np.array(result)
    scores = result.sum(0)/n.sum()
    draws /= n.sum()
    print("hand",h,"pages",sum(n>0),"of",len(items),"targets",n.sum(),"of",sum(a.q.count for a in items))
    print("widths 1 2 4 8",*(f"{v:+.8f}" for v in scores))
    print("primary %.8f null means"%scores[2],*(f"{v:+.8f}" for v in draws.mean(0)),
          "upper",*(f"{v:.4f}" for v in tail(draws,scores[2])))
    omit = [result[leaves!=f,2].sum()/n[leaves!=f].sum() for f in set(leaves)]
    print("omit one folio min %+.8f max %+.8f"%(min(omit),max(omit)),flush=True)


def simulation(h,items,mode):
    seed = 152000+100*["0",".25",".50","ar"].index(mode)+int(h)
    rng,first,second = [np.random.default_rng(seed+i) for i in (0,10,20)]
    total = np.zeros(100)
    draws = np.zeros((100,199,2))
    for a in items:
        y = a.plant(mode,rng)
        total += a.score(y)
        draws += a.permutations(y,199,first,second)
    p = (1+(draws>=total[:,None,None]-1e-10).sum(1))/200
    print("hand",h,"plant",mode,"mean %+.7f"%(total.mean()/sum(len(a.ids) for a in items)),
          "positive",(total>0).sum(),"tails",*(p<=.01).sum(0),
          "full",((total>0)&(p<=.01).all(1)).sum(),"of 100",flush=True)


if __name__=="__main__":
    groups = sets()
    if sys.argv[1]=="observed":
        with (Path(sys.argv[2])/"nearby.tsv").open("w") as out:
            print("hand","page","eligible","scored","bits1","bits2","bits4","bits8",sep="\t",file=out)
            for hand,items in groups.items():
                observed(hand,items,out)
    else:
        for hand in ("2","3"):
            simulation(hand,groups[hand],sys.argv[1])
