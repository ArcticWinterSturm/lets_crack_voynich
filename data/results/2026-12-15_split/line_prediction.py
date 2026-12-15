"""Cross-predict terminal i lengths from alternating eligible lines."""
from pathlib import Path
import sys
import numpy as np
from localcount import B, measures, panels, rearrange, tail


def aggregate(q,y):
    # Observations x eligible lines. y is observations x tokens.
    incidence = (q.mean>0).astype(float)
    k = y@incidence
    n = np.broadcast_to(incidence.sum(0),k.shape)
    residual = (y-q.p)@q.mean
    return n,k,residual


def evaluate(n,k,r,direction):
    # Inputs: sample x position. Select using training lines only.
    ix = np.arange(n.shape[1])
    tr = ix[direction::2]
    te = ix[1-direction::2]
    a = r[:,tr]
    m = len(tr)
    j = np.arange(3,m-2)
    s = np.cumsum(a,axis=1)
    peak = (m*s[:,j-1]-j*s[:,-1:])**2/(m*j*(m-j))
    cut = tr[3+peak.argmax(1)]-1
    early = tr<cut[:,None]
    prior = te<cut[:,None]
    assert np.all((prior.sum(1)>=2)&((~prior).sum(1)>=2))
    nt,kt = n[:,tr],k[:,tr]
    N,K = nt.sum(1),kt.sum(1)
    nl,kl = (nt*early).sum(1),(kt*early).sum(1)
    constant = ((K+.5)/(N+1))[:,None]
    step = np.where(prior,((kl+.5)/(nl+1))[:,None],((K-kl+.5)/(N-nl+1))[:,None])
    x = np.linspace(-1,1,len(ix))
    sx = (nt*x[tr]).sum(1)
    sxx = (nt*x[tr]**2).sum(1)+2
    sxy = (kt*x[tr]).sum(1)
    slope = (sxy-sx*(K+1)/(N+2))/(sxx-sx**2/(N+2))
    trend = ((K+1-sx*slope)/(N+2))[:,None]+slope[:,None]*x[te]
    def logscore(p):
        p = np.clip(p,.02,.98)
        return (k[:,te]*np.log2(p)+(n[:,te]-k[:,te])*np.log2(1-p)).sum(1)
    return np.stack((n[:,te].sum(1),logscore(constant),logscore(step),logscore(trend)),1),cut


def score(q,y,draws,rng):
    # Put the identity first for every panel, followed by its own randomizations.
    n,k,r = aggregate(q,y)
    order = np.broadcast_to(np.arange(q.n),(len(y)*draws,q.n)).copy()
    rearrange(order,q.divisions,rng)
    indices = np.empty((len(y),draws+1,q.n),int)
    indices[:,0] = np.arange(q.n)
    indices[:,1:] = order.reshape(len(y),draws,q.n)
    def take(v):
        return np.take_along_axis(v[:,None,:],indices,axis=2).reshape(-1,q.n)
    a = tuple(map(take,(n,k,r)))
    folds = [evaluate(*a,d) for d in range(2)]
    scores = np.stack([s for s,_ in folds],axis=1).reshape(len(y),draws+1,2,4)
    assert np.all(scores[:,:,:,0].sum(2)==q.count)
    return scores,[c[0] for _,c in folds]


def dose(pages):
    gaps = []
    for q in pages:
        n,k,r = aggregate(q,q.y[None,:])
        j = measures(r)[1]
        gaps.append(abs(k[0,:j].sum()/n[0,:j].sum()-k[0,j:].sum()/n[0,j:].sum()))
    return np.median(gaps)


def plant(q,mode,size,rng):
    orient = rng.choice([-1,1],(100,1))
    width = {"constant":0.,"step":size,"small":.25,"slope":min(2*size,1.)}[mode]
    center = np.clip(q.y.mean(),width/2,1-width/2)
    if mode=="slope":
        shape = np.linspace(-.5,.5,q.n)[None,:]
    else:
        cut = rng.integers(5,q.n-4,(100,1))
        shape = (np.arange(q.n)>=cut)-.5
    p = center+width*orient*shape
    probs = p[:,q.mean.argmax(1)]
    return (rng.random(probs.shape)<probs).astype(float)


def gains(z):
    n,c,s,t = np.moveaxis(z,-1,0)
    return np.stack([(s-c)/n,(t-c)/n,(s-t)/n],-1)


def observed(h,pages,out):
    rng = np.random.default_rng(151650+int(h))
    totals = np.zeros((B+1,2,4))
    for q in pages:
        s,cuts = score(q,q.y[None,:],B,rng)
        totals += s[0]
        for d,c in enumerate(cuts):
            z = s[0,0,d]
            print(h,q.name,q.n,d,q.lines[c],int(z[0]),*(f"{v:.6f}" for v in z[1:]),sep="\t",file=out)
    print("hand",h,"pages",len(pages),"lines",sum(q.n for q in pages),"tokens",sum(q.count for q in pages))
    for name,s in (("train_even",totals[:,0]),("train_odd",totals[:,1]),("pooled",totals.sum(1))):
        v = gains(s)
        print(name,int(s[0,0]),"observed",*(f"{a:+.6f}" for a in v[0]),"null mean",
              *(f"{a:+.6f}" for a in v[1:].mean(0)),"upper",*(f"{a:.4f}" for a in tail(v[1:],v[0])))
    return gains(totals.sum(1))[0]


def sensitivity(h,pages):
    size = dose(pages)
    print("dose %.6f"%size)
    for i,mode in enumerate(("constant","step","small","slope")):
        rng = np.random.default_rng(151660+10*i+int(h))
        totals = np.zeros((100,200,4))
        for q in pages:
            y = plant(q,mode,size,rng)
            totals += score(q,y,199,rng)[0].sum(2)
        v = gains(totals)
        g = v[:,0]
        p = (1+(v[:,1:,0]>=g[:,None,0]-1e-10).sum(1))/200
        print(mode,"mean",*(f"{a:+.6f}" for a in g.mean(0)),"positive",(g[:,0]>0).sum(),
              "tail passes",(p<=.05).sum(),"both",((p<=.05)&(g[:,0]>0)).sum(),
              "step-trend q95 %+.6f"%np.quantile(g[:,2],.95),flush=True)


def eligible():
    return {h:[q for q in pages if q.n>=14] for h,pages in panels().items()}


if __name__=="__main__":
    sets = eligible()
    with (Path(sys.argv[1])/"folds.tsv").open("w") as out:
        print("hand","page","lines","train_parity","later_from","tokens","constant_bits","step_bits",
              "trend_bits",sep="\t",file=out)
        for hand,pages in sets.items():
            observed(hand,pages,out)
    for hand in ("2","3"):
        print("plant",hand,flush=True)
        sensitivity(hand,sets[hand])
