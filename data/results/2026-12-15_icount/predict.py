"""Out-of-folio conditional log scores for masked i-run lengths."""
from pathlib import Path
import sys
import numpy as np
from scipy import sparse
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.feature_extraction import DictVectorizer

from moves import sites


def text(left,right):
    l,r = "^"+left,right+"$"
    v = {}
    for i in range(1,5):
        v[f"L{i}_{l[-i:]}"] = 1
        v[f"R{i}_{r[:i]}"] = 1
        if i<=2:
            v[f"B{i}_{l[-i:]}_{r[:i]}"] = 1
    return v


def fit(x,y,train):
    a = x[train]
    b = y[train]
    def objective(beta):
        z = a@beta[1:]+beta[0]
        loss = np.logaddexp(0,z).sum()-b@z+0.5*(beta[1:]@beta[1:])
        error = expit(z)-b
        return loss,np.r_[error.sum(),a.T@error+beta[1:]]
    res = minimize(objective,np.zeros(x.shape[1]+1),jac=True,method="L-BFGS-B",
                   options={"ftol":1e-13,"gtol":1e-7,"maxiter":2000})
    assert res.success,res.message
    z = x[~train]@res.x[1:]+res.x[0]
    return (y[~train]*z-np.logaddexp(0,z))/np.log(2)


def compare(tag,base,side,y,folios,parity,seed):
    test = folios%2!=parity
    totals = np.array([side[folios[test]==f].sum()-base[folios[test]==f].sum()
                       for f in np.unique(folios[test])])
    signs = np.random.default_rng(seed+parity).choice([-1,1],(9999,len(totals)))
    p = (1+np.sum(signs@totals >= totals.sum()-1e-10))/10000
    print(tag,"gain %+.6f bits/site"%(side-base).mean(),"positive folios",
          int((totals>0).sum()),"/",len(totals),"p %.4f"%p)


def design(rows):
    hand = DictVectorizer().fit_transform([{"H"+r[2]:1} for r in rows])
    local = DictVectorizer().fit_transform([text(r[3],r[4]) for r in rows])
    return hand,local


def evaluate(tag,rows,m,y,seed=151508):
    folios = np.array([r[1] for r in rows])
    hand,local = design(rows)
    models = [hand,sparse.hstack([hand,local],format="csr"),sparse.hstack([hand,m],format="csr"),
              sparse.hstack([hand,local,m],format="csr")]
    print(tag, "n",len(rows),"short",int(y.sum()),"spans group boundary",sum(1-r[6] for r in rows))
    for parity in (0,1):
        train = folios%2==parity
        a,b = set(folios[train]),set(folios[~train])
        assert a.isdisjoint(b)
        print("train",parity,"test n",sum(~train),"test short",int(y[~train].sum()))
        h,c,u,w = [fit(x,y,train) for x in models]
        print("mean losses H HC HM HCM",*(f"{-v.mean():.6f}" for v in (h,c,u,w)))
        for key,z,t in (("HC-H",h,c),("HM-H",h,u),("HCM-HC",c,w)):
            compare(key,z,t,y,folios,parity,seed)


def eligible():
    return [r for r in sites() if r[5]<=2 and len(r[3])+len(r[4])>=6]


if __name__=="__main__":
    work = Path(sys.argv[1])
    rows = eligible()
    y = np.array([r[5]==1 for r in rows],dtype=float)
    a,b = [np.load(work/f"m{i}.npy") for i in (13,15)]
    assert len(a)==len(b)==len(rows)
    ok = a.any(1)
    common = ok & b.any(1)
    def subset(keep):
        return [r for r,v in zip(rows,keep) if v]
    evaluate("original",subset(ok),a[ok],y[ok])
    rng = np.random.default_rng(151510)
    ring4 = a[ok,7:9].sum(1)
    plant = (rng.random(len(ring4))<ring4) ^ (rng.random(len(ring4))<.10)
    evaluate("plant",subset(ok),a[ok],plant.astype(float))
    for tag,m in (("common_13_32",a),("common_15_52",b)):
        evaluate(tag,subset(common),m[common],y[common])
