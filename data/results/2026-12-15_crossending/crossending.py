"""Cross-predict terminal i lengths from other lines of an unseen page."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import re
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.feature_extraction import DictVectorizer

from panel import assignments, PAGE_HEADER, PAGE_VAR, LOCUS
from source_runs import groups


@dataclass(frozen=True)
class Site:
    key: str
    page: str
    folio: int
    locus: str
    hand: str
    section: str
    quire: str
    ending: str
    double: int
    stem: str
    left: str
    right: str


def masked(s):
    return re.sub("ai+([nr])",r"@\1",s)


def read():
    hands = assignments()
    info = {}
    keep = set()
    for raw in Path("ZL3b-n.txt").read_text().splitlines():
        p = PAGE_HEADER.match(raw)
        if p:
            tags = dict(PAGE_VAR.findall(p[2]))
            info[p[1]] = (tags.get("I","?"),tags.get("Q","?"))
        m = LOCUS.match(raw)
        if m and m[4]=="P":
            keep.add(m[1]+"."+m[2])
    for key,parts in groups():
        locus = key.rsplit(".",1)[0]
        if locus not in keep or hands.get(locus) not in ("1","2","3"):
            continue
        page = locus.split(".")[0]
        folio = int(re.match("f([0-9]+)",page)[1])
        for i,s in enumerate(parts):
            hit = re.search("a(ii?)([nr])$",s)
            if hit:
                yield Site(f"{key}@{i}",page,folio,locus,hands[locus],*info[page],hit[2],
                           len(hit[1])-1,masked(s[:hit.start()]),
                           masked(parts[i-1])[-1] if i else "^",
                           masked(parts[i+1])[0] if i+1<len(parts) else "$")


def features(r):
    values = (r.section,r.hand+r.section,r.quire,r.stem,r.stem[-1:],r.stem[-2:],
              str(r.left=="^"),str(r.right=="$"),r.left,r.right)
    d = {f"{i}={v}":0.2 for i,v in enumerate(values)}
    d["H"+r.hand] = 1.
    return d


def baseline(rows,train):
    x = DictVectorizer().fit_transform([features(r) for r in rows])
    y = np.array([r.double for r in rows],float)
    a = x[train]
    b = y[train]
    def objective(beta):
        v = a@beta[1:]+beta[0]
        loss = np.logaddexp(0,v).sum()-b@v+0.5*(beta[1:]@beta[1:])
        err = expit(v)-b
        return loss,np.r_[err.sum(),a.T@err+beta[1:]]
    res = minimize(objective,np.zeros(x.shape[1]+1),jac=True,method="L-BFGS-B",
                   options={"ftol":1e-13,"gtol":1e-7,"maxiter":2000})
    assert res.success,res.message
    return x@res.x[1:]+res.x[0]


def support(source,target,different):
    bypage = defaultdict(list)
    for i,r in enumerate(source):
        bypage[r.page,r.hand].append(i)
    for j,t in enumerate(target):
        ids = [i for i in bypage[t.page,t.hand] if source[i].locus!=t.locus
               and (not different or source[i].stem!=t.stem)]
        if len(ids)>=3:
            yield j,ids


def slope(offset,x,y):
    # Strictly convex with coefficient penalty. Use vectorized Newton steps for plants.
    result = np.zeros(np.broadcast_shapes(y.shape,x.shape,offset.shape)[1:])
    for _ in range(60):
        prob = expit(offset+result*x)
        step = (result + (x*(prob-y)).sum(0))/(1+(x*x*prob*(1-prob)).sum(0))
        result -= np.clip(step,-1,1)
        if np.max(abs(step))<1e-10:
            return result
    raise RuntimeError("slope failed to converge")


def score(v,y):
    return (y*v-np.logaddexp(0,v))/np.log(2)


def evaluate(rows,logits,src,dst,different,report):
    support_rows = list(support(rows[src],rows[dst],different))
    index = np.array([j for j,_ in support_rows])
    target = [rows[dst][j] for j in index]
    y = np.array([r.double for r in target],float)
    f = np.array([r.folio for r in target])
    h = np.array([r.hand for r in target])
    print("contrast",src,dst,"different stem",different,"eligible",len(y),"of",len(rows[dst]),
          "double",int(y.sum()),"pages",len(set(r.page for r in target)),"folios",len(set(f)))
    for p in (0,1):
        train = f%2==p
        test = ~train
        residual = np.array([r.double for r in rows[src]])-expit(logits[src,p])
        x = np.array([residual[ids].sum()/(len(ids)+4) for j,ids in support_rows])
        offset = logits[dst,p][index]
        beta = slope(offset[train],x[train],y[train])
        base = score(offset[test],y[test])
        gain = score(offset[test]+beta*x[test],y[test])-base
        totals = np.array([gain[f[test]==i].sum() for i in np.unique(f[test])])
        signs = np.random.default_rng(151540+p).choice([-1.,1.],size=(9999,len(totals)))
        prob = (1+(signs@totals>=totals.sum()-1e-10).sum())/10000
        print("train",p,"test n",len(gain),"beta %.6f baseline loss %.6f gain %+.6f"%(beta,-base.mean(),gain.mean()),
              "positive folios",int((totals>0).sum()),"/",len(totals),"p %.4f"%prob)
        for hand in ("1","2","3"):
            vals = gain[h[test]==hand]
            if len(vals):
                print("hand",hand,len(vals),"gain %+.6f"%vals.mean())
        if (src,dst,different)!=("n","r",False):
            continue
        for i,z in zip(np.flatnonzero(test),gain):
            t = target[i]
            print(t.key,t.hand,t.double,len(support_rows[i][1]),f"{x[i]:.8f}",f"{expit(offset[i]):.8f}",
                  f"{expit(offset[i]+beta*x[i]):.8f}",f"{z:.8f}",file=report,sep="\t")
        X,V = x[:,None],offset[:,None]
        rng = np.random.default_rng(151541+p)
        plant = (rng.random((len(x),200))<expit(V+4*X)).astype(float)
        b = slope(V[train],X[train],plant[train])
        g = (score(V[test]+b*X[test],plant[test])-score(V[test],plant[test])).mean(0)
        print("plant beta positive",int((b>0).sum()),"gain positive",int((g>0).sum()),
              "both",int(((b>0)&(g>0)).sum()),"of 200 median gain %+.6f"%np.median(g))


if __name__=="__main__":
    data = list(read())
    assert len(set(r.key for r in data))==len(data)
    rows = {k:[r for r in data if r.ending==k] for k in "nr"}
    logits = {}
    for k,v in rows.items():
        print(k,"by hand and double",sorted(Counter((r.hand,r.double) for r in v).items()))
        for p in (0,1):
            logits[k,p] = baseline(v,np.array([r.folio%2==p for r in v]))
    with (Path(sys.argv[1])/"r_sites.tsv").open("w") as out:
        print("site","hand","double","sources","residual","baseline","augmented","bits",file=out,sep="\t")
        for spec in (("n","r",False),("n","r",True),("r","n",False),("n","n",True)):
            evaluate(rows,logits,*spec,out)
