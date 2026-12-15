"""Post hoc page-block shuffle preserving page-level n rates within quire."""
from collections import Counter,defaultdict
import numpy as np
from scipy.special import expit
from crossending import baseline,read,score,slope,support


data = list(read())
n,r = ([s for s in data if s.ending==k] for k in "nr")
pairs = dict(support(n,r,False))
for p in (0,1):
    train = np.array([s.folio%2==p for s in r])
    v = baseline(r,train)
    z = baseline(n,np.array([s.folio%2==p for s in n]))
    residual = np.array([s.double for s in n])-expit(z)
    y = np.array([s.double for s in r],float)
    ix = [i for i in pairs if train[i]]
    x = np.array([residual[pairs[i]].sum()/(4+len(pairs[i])) for i in ix])
    beta = slope(v[ix],x,y[ix])
    # Dedicate odd loci to support and even loci to prediction, then swap.
    # An entire support page (one score) travels together. Restrict to sets
    # matched by hand, quire and test parity, excluding singletons.
    for side in (0,1):
        inputs = defaultdict(list)
        for i,s in enumerate(n):
            if s.folio%2!=p and int(s.locus.split(".")[1])%2==side:
                inputs[s.hand,s.quire,s.page].append(i)
        targets = defaultdict(list)
        for j,s in enumerate(r):
            key = s.hand,s.quire,s.page
            if not train[j] and int(s.locus.split(".")[1])%2!=side and len(inputs[key])>=3:
                targets[key].append(j)
        pools = defaultdict(list)
        for key in targets:
            pools[key[:2]].append(key)
        rng = np.random.default_rng(151543+2*p+side)
        actual = 0.
        sims = np.zeros(9999)
        count = pages = 0
        for pool in pools.values():
            if len(pool)<2:
                continue
            pages += len(pool)
            xs = np.array([residual[inputs[k]].sum()/(len(inputs[k])+4) for k in pool])
            perm = rng.permuted(np.broadcast_to(xs,(9999,len(xs))),axis=1)
            for i,k in enumerate(pool):
                ids = targets[k]
                count += len(ids)
                base = score(v[ids],y[ids])
                actual += (score(v[ids]+beta*xs[i],y[ids])-base).sum()
                sims += (score(v[ids]+beta*perm[:,i,None],y[ids])-base).sum(1)
        if count:
            print("train",p,"source line parity",side,"targets",count,"pages",pages,
                  "gain %+.6f null median %+.6f upper p %.4f"%(actual/count,np.median(sims)/count,
                  (1+(sims>=actual-1e-10).sum())/10000))
