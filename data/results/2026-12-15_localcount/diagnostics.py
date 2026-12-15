"""Secondary diagnostics registered after the main scores."""
from pathlib import Path
import re
import sys
import numpy as np
from localcount import B, measures, panels, rearrange, shuffle_indices, tail

LAGS = [1,2,3,4,5,6,8,10,12,16,20]


def curve(x,d):
    return 2*x.var(axis=1,ddof=1)-np.mean((x[:,d:]-x[:,:-d])**2,axis=1)


def independent(x):
    n = len(x)
    base = np.mean([(a-b)**2 for i,a in enumerate(x) for b in x[i+1:]])
    diffs = [np.mean([(a-b)**2 for a,b in zip(x,x[d:])]) for d in LAGS if d<n]
    peak = max(i*(n-i)/n*(x[:i].mean()-x[i:].mean())**2 for i in range(3,n-2))
    for v in (x,x[::-1],x+5):
        ms = measures(v[None,:])[0][0]
        np.testing.assert_allclose(ms,[base-diffs[0],peak],atol=1e-10)
        values = [curve(v[None,:],d)[0] for d in LAGS if d<n]
        np.testing.assert_allclose(values,base-np.array(diffs),atol=1e-10)


def ar(q,rng):
    z = rng.normal(size=(100,q.n))
    for j in range(1,q.n):
        z[:,j] = .8*z[:,j-1]+.6*z[:,j]
    p = np.clip(q.y.mean()+.2*z[:,q.mean.argmax(1)],0,1)
    a = ((rng.random(p.shape)<p)-q.p)@q.mean
    v = rearrange(np.repeat(a,199,axis=0),q.divisions,rng)
    return np.concatenate([measures(a)[0][:,None,:],measures(v)[0].reshape(100,199,2)],axis=1)


def report(h,pages,out):
    rng = np.random.default_rng(151590+int(h))
    totals = np.zeros((len(LAGS),B+1))
    count = np.zeros(len(LAGS),int)
    scores = []
    for q in pages:
        x = (q.y-q.p)@q.mean
        independent(x)
        indices = shuffle_indices(q.n,q.divisions,rng)
        v = np.vstack([x,x[indices]])
        scores.append(measures(v)[0][:,1])
        for i,d in enumerate(LAGS):
            if q.n>d:
                totals[i] += curve(v,d)*(q.n-d)
                count[i] += q.n-d
    print("hand",h,"checked scalar, reversal, translation",len(pages))
    for d,c,s in zip(LAGS,count,totals):
        if c:
            y = s/c
            print(h,d,c,*(f"{v:.6f}" for v in [y[0],y[1:].mean(),*np.quantile(y[1:],[.025,.975])]),
                  sep="\t",file=out)
    scores = np.array(scores)
    trimmed = np.sort(scores,axis=0)[:-3].mean(0)
    print("trimmed 3 %.6f null %.6f upper %.4f"%(trimmed[0],trimmed[1:].mean(),tail(trimmed[1:],trimmed[0])))
    leaves = np.array([re.match("f[0-9]+",q.name)[0] for q in pages])
    def influence(leaf):
        a = scores[leaves!=leaf].mean(0)
        return tail(a[1:],a[0]),leaf
    worst = max(map(influence,np.unique(leaves)))
    print("delete one folio, maximum upper %.4f omitting %s"%worst)
    if h!="1":
        rng = np.random.default_rng(151630+int(h))
        a = sum(ar(q,rng)*q.weight for q in pages)/sum(q.weight for q in pages)
        p = (1+(a[:,1:]>=a[:,:1]-1e-10).sum(1))/200
        print("AR rho 0.8 scale 0.2 detections",*(p<=.025).sum(0),"of 100")


if __name__=="__main__":
    with (Path(sys.argv[1])/"lags.tsv").open("w") as out:
        print("hand","lag","pairs","contrast","null_mean","null_q025","null_q975",sep="\t",file=out)
        for hand,sets in panels().items():
            report(hand,sets,out)
