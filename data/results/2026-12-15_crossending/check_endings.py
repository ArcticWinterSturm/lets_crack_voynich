"""Direct source audit, shuffled source residuals, e-run comparison and power."""
from collections import defaultdict
from pathlib import Path
import re
import numpy as np
from scipy.special import expit
from scipy.sparse import csr_matrix
from crossending import assignments, baseline, read, score, slope, support


def verify(n,r,indices):
    hand = assignments()
    raw = {}
    e = defaultdict(list)
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<((f\d+\w*)\.\d+),.P.>\s+(.+)$",line)
        if not p or p[2]=="f57v" or hand[p[1]] not in {"1","2","3"}:
            continue
        chunk = 0
        pos = 0
        for word in re.split("[.,]",p[3].strip()):
            if not (word.isascii() and word.isalpha() and word.islower()):
                pos = 0
                continue
            if pos==0:
                chunk += 1
            if word.endswith(("ain","aiin","air","aiir")):
                raw[f"{p[1]}.{chunk}@{pos}"] = (word[-1],int(word[-3]=="i"),p[1])
            e[p[2],hand[p[1]]].extend((p[1],int(len(z)==2)) for z in re.findall("e+",word) if len(z)<=2)
            pos += 1
    assert raw=={s.key:(s.ending,s.double,s.locus) for s in n+r}
    for j,t in enumerate(r):
        direct = [i for i,s in enumerate(n)
                  if s.key.split(".")[0]==t.key.split(".")[0] and s.hand==t.hand
                  and s.key.split(".")[1]!=t.key.split(".")[1]]
        assert (direct if len(direct)>=3 else [])==indices.get(j,[])
    print("verified labels",len(raw),"eligible targets",len(indices),"source pairs",sum(map(len,indices.values())))
    for unit in ("folio","page"):
        print("both endings",unit,len(set(getattr(s,unit) for s in n)&set(getattr(s,unit) for s in r)))
    return e


def gain(x,y,v,train):
    b = slope(v[train],x[train],y[train])
    g = score(v[~train]+b*x[~train],y[~train])-score(v[~train],y[~train])
    return b,g


def power(fold,f,x,v):
    train = f%2==fold
    signs = np.random.default_rng(151540+fold).choice([-1.,1.],size=(9999,len(set(f[~train]))))
    draws = np.random.default_rng(151541+fold).random((len(x),200))
    for level in (1,4):
        y = (draws<expit(v[:,None]+level*x[:,None])).astype(float)
        b,g = gain(x[:,None],y,v[:,None],train)
        group = np.stack([g[f[~train]==k].sum(0) for k in sorted(set(f[~train]))])
        p = (1+(signs@group>=group.sum(0)-1e-10).sum(0))/10000
        print("plant slope",level,"positive coefficient and p <= .05",int(((b>0)&(p<=.05)).sum()),"of 200")


def main():
    data = list(read())
    n,r = ([s for s in data if s.ending==k] for k in "nr")
    eligible = dict(support(n,r,False))
    e = verify(n,r,eligible)
    ids = list(eligible)
    target = [r[j] for j in ids]
    y = np.array([s.double for s in target],float)
    f = np.array([s.folio for s in target])
    idx = np.array([s.folio for s in n])
    hand = np.array([s.hand for s in n])
    other = [np.array([v for loc,v in e[s.page,s.hand] if loc!=s.locus]) for s in target]
    keep = np.array([len(row)>=3 for row in other])
    print("common with e",keep.sum())
    src = csr_matrix(([1/(len(eligible[j])+4) for j in ids for _ in eligible[j]],
                      ([k for k,j in enumerate(ids) for _ in eligible[j]],[i for j in ids for i in eligible[j]])),
                     shape=(len(ids),len(n)))
    for p in (0,1):
        train = f%2==p
        v = baseline(r,np.array([s.folio%2==p for s in r]))[ids]
        res = np.array([s.double for s in n])-expit(baseline(n,idx%2==p))
        x = src@res
        b,g = gain(x,y,v,train)
        print("train",p,"gain %+.6f"%g.mean())
        rng = np.random.default_rng(151542+p)
        perm = np.empty((len(n),999))
        for h in "123":
            for parity in range(2):
                pool = (hand==h)&(idx%2==parity)
                perm[pool] = rng.permuted(np.broadcast_to(res[pool,None],(pool.sum(),999)),axis=0)
        _,g0 = gain(src@perm,y[:,None],v[:,None],train)
        means = g0.mean(0)
        print("shuffle median %+.6f upper p %.3f"%(np.median(means),(1+(means>=g.mean()).sum())/1000))
        avg = {h:np.mean([z for (page,hh),rows in e.items() if h==hh and int(re.match("f([0-9]+)",page)[1])%2==p
                          for _,z in rows]) for h in "123"}
        ex = np.array([(row.sum()-avg[s.hand]*len(row))/(4+len(row)) for row,s in zip(other,target)])
        for k,m in (("n",x),("e",ex)):
            c,u = gain(m[keep],y[keep],v[keep],train[keep])
            print(k,"common test",len(u),"beta %.6f gain %+.6f"%(c,u.mean()))
        power(p,f,x,v)


if __name__=="__main__":
    main()
