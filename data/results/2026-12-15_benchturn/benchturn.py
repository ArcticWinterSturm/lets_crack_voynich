"""Measure four possible hidden quarter-turn commands at gallows sites."""
from collections import Counter
from pathlib import Path
import random
import re
import sys
import numpy as np
from scipy import sparse
from scipy.optimize import minimize
from scipy.special import softmax, logsumexp
from sklearn.feature_extraction import DictVectorizer

from deal import dealt
from icontrols import sections
from moves import Reader, assignments, groups
from score_icount import compare, text

LETTERS = "ktpf"


def prepare():
    ids = assignments()
    section = sections()
    starts = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        m = re.match(r"^<(f\d+\w*\.\d+)[^>]*>\s+(.+)$",line)
        if m and "<%>" in m[2]:
            starts.add(m[1])
    rng = random.Random(151523)
    for name,parts in groups():
        locus = name.rsplit(".",1)[0]
        folio = int(re.match(r"f(\d+)",name)[1])
        words = [re.sub("ai+n","aiin",re.sub(r"c([ktpf])h",r"\1",p)) for p in parts]
        order = list(range(len(words)))
        rng.shuffle(order)
        for i,word in enumerate(words):
            labels = [m[0] for m in re.finditer(r"c[ktpf]h|[ktpf]",parts[i])]
            marked = list(re.finditer("[ktpf]",word))
            assert len(marked)==len(labels)
            for form,m in zip(labels,marked):
                assert m[0]==form[len(form)//2]
                letter = LETTERS.index(m[0])
                u,v = word[:m.start()],word[m.end():]
                left = ("".join(words[:i])+u)[-8:]
                right = (v+"".join(words[i+1:]))[:8]
                j = order.index(i)
                l = ("".join(words[k] for k in order[:j])+u)[-8:]
                r = (v+"".join(words[k] for k in order[j+1:]))[:8]
                attrs = (section[name.split(".")[0]],locus in starts,i==0,i==len(parts)-1,
                         not u,not v,words[i-1][-1] if i else "^",words[i+1][0] if i+1<len(parts) else "$")
                yield (name+"@"+str(i)+"."+str(m.start()),folio,ids.get(locus,"?"),letter,
                       int(len(form)==3),attrs,(left,right),(l,r))


def masses(reader,left,right):
    if min(len(left),len(right))<2:
        return np.zeros(4)
    f = reader.forward(left).reshape(4,34)
    b = reader.backward(right).reshape(4,34)
    raw = np.array([(f*np.roll(b,-q,axis=0)).sum() for q in range(4)])
    return raw/raw.sum() if raw.sum() else raw


def log_scores(x,y,train,nclass):
    X = x[train]
    one_hot = np.eye(nclass)[y[train]]
    def loss(beta):
        w = beta.reshape(-1,nclass)
        logits = X@w[1:]+w[0]
        prob = softmax(logits,axis=1)
        err = prob-one_hot
        value = (logsumexp(logits,axis=1)-(logits*one_hot).sum(1)).sum()+.5*(w[1:]**2).sum()
        grad = np.vstack([err.sum(0),X.T@err+w[1:]])
        return value,grad.ravel()
    res = minimize(loss,np.zeros((X.shape[1]+1)*nclass),jac=True,method="L-BFGS-B",
                   options={"ftol":1e-12,"gtol":1e-7,"maxiter":1000})
    assert res.success,res.message
    w = res.x.reshape(-1,nclass)
    logits = x[~train]@w[1:]+w[0]
    return (logits[np.arange(len(logits)),y[~train]]-logsumexp(logits,axis=1))/np.log(2)


def evaluate(task,rows,panel,matched):
    same = task=="position"
    nclass = 2 if same else 4
    h = np.array([r[3] for r in rows])
    f = np.array([r[1] for r in rows])
    y = np.array([r[4] for r in rows]) if same else h
    hc = []
    for _,_,hand,k,_,attrs,flanks,_ in rows:
        local = text(*flanks)
        local.update({f"meta{n}_{v}":1 for n,v in enumerate(attrs)})
        v = {key:z/5 for key,z in local.items()}
        v["hand"+hand] = 1
        if same:
            v["letter"+LETTERS[k]] = 1
        hc.append(v)
    baseline = DictVectorizer().fit_transform(hc)
    moves = {}
    for key,m in panel.items():
        if same:
            interaction = (m[:,:,None]*np.eye(4)[h,None,:]).reshape(len(m),16)
            m = np.column_stack([m,interaction])
        moves[key] = sparse.hstack([baseline,2*m],format="csr")
    rng = np.random.default_rng(151522 if same else 151521)
    command = (rng.random((len(rows),1))>np.cumsum(panel["drawn"],axis=1)[:,:3]).sum(1)
    if same:
        positive = ((command==h)^(rng.random(len(rows))<.05)).astype(int)
    else:
        positive = np.where(rng.random(len(rows))<.10,rng.integers(0,4,len(rows)),command)
    print(task, "n",len(y),"observed",np.bincount(y,minlength=nclass).tolist(),
          "plant",np.bincount(positive,minlength=nclass).tolist(),
          "unique command",int(((panel["drawn"]>0).sum(1)==1).sum()),
          "mean max mass %.6f"%panel["drawn"].max(1).mean())
    for name,target,keep,keys in (("primary",y,np.ones(len(y),bool),["drawn"]),
                                  ("plant",positive,np.ones(len(y),bool),["drawn"]),
                                  ("common",y,matched,list(panel))):
        for p in (0,1):
            train = f[keep]%2==p
            t = target[keep]
            a = log_scores(baseline[keep],t,train,nclass)
            print(name,"train",p,"test",len(a),"loss %.6f"%(-a.mean()))
            for k in keys:
                b = log_scores(moves[k][keep],t,train,nclass)
                compare(k,a,b,t,f[keep],p,151520)


def main(work):
    rows = list(prepare())
    assert len(set(r[0] for r in rows))==len(rows)
    rd = Reader(13,32)
    trial,*control = dealt()
    other = Reader(13,32,control)
    print("control deal",trial)
    panel = {}
    for key,reader,col in (("drawn",rd,6),("dealt",other,6),("shuffled",rd,7)):
        panel[key] = np.array([masses(reader,*r[col]) for r in rows])
    np.savez(work/"bench.npz",**panel)
    ok = panel["drawn"].any(1)
    eligible = np.array([min(map(len,r[6]))>=2 for r in rows])
    common = ok & panel["dealt"].any(1) & panel["shuffled"].any(1)
    for label,flag in (("identity",np.array([bool(r[4]) for r in rows])),
                       ("position",np.ones(len(rows),bool))):
        keep = ok&flag
        print(label,"total",flag.sum(),"two flanks",(flag&eligible).sum(),
              "admitted",keep.sum(),"common",(common&flag).sum(),flush=True)
        evaluate(label,[r for r,z in zip(rows,keep) if z],{k:v[keep] for k,v in panel.items()},common[keep])


if __name__=="__main__":
    main(Path(sys.argv[1]))
