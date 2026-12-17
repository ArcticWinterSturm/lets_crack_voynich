"""Upper bounds on separate-stream coverage with no alignment assumption."""
from pathlib import Path
import sys,re,csv,random,argparse
from collections import Counter,defaultdict
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'2026-12-17_all_pointers'
sys.path.insert(0,str(OLD))
from pointer import PINK,ALL,QUARTER,RINGS,NEAR,HIT,CELLS,A,N,SIGNS,MID,SPLIT,options,read,save
from packing import runs


def variant(words,mode):
    if mode=='literal':
        return words
    return {key:(p,re.sub('c([ktpf])h',r'\1ch' if mode=='Xch' else r'ch\1',w),v)
            for key,(p,w,v) in words.items()}


def inventory(lines):
    c=Counter()
    for line in lines:
        for i in [1,2,3]:
            c.update(zip(*(line[j:] for j in range(i))))
    return c


@lru_cache(None)
def board(arms,kind):
    idx=(NEAR if kind=='near' else HIT)[(CELLS[:,None]+arms)%A]
    n=int(kind[-1]) if kind.startswith('skip') else len(arms)
    return sorted(set(tuple(int(j) for j in row if j>=0) for row in idx[(idx>=0).sum(axis=1)>=n]))


@lru_cache(None)
def matrices(arms,kind,mode):
    eq=[]
    sub=[]
    grams={}
    columns=[]
    for row in board(arms,kind):
        for j in row:
            eq.append((j,len(columns),1))
        columns.append(())
    for j in range(N):
        for w in options(j,mode):
            eq.append((j,len(columns),-1))
            for g,count in inventory([w]).items():
                sub.append((grams.setdefault(g,len(grams)),len(columns),count))
            columns.append(w)
    def mat(data,m):
        x,y,v=zip(*data)
        return coo_matrix((v,(x,y)),shape=(m,len(columns))).tocsr()
    return mat(eq,N),mat(sub,len(grams)),list(grams),columns


def bound(hist,arms,kind,mode,limit=3,target=None):
    eq,sub,grams,columns=matrices(arms,kind,mode)
    cap=np.array([hist[g] if len(g)<=limit else 1e7 for g in grams])
    obj=np.array([len(w) if target is None else w.count(target) for w in columns])
    res=linprog(-obj,A_ub=sub,b_ub=cap,A_eq=eq,b_eq=np.zeros(N),method='highs',
                options={'presolve':True})
    assert res.success and min(res.x)>=-1e-6 and np.max(np.abs(eq@res.x))<1e-5
    prices=-res.ineqlin.marginals
    dual=-res.eqlin.marginals
    assert min(prices)>=-1e-6 and min(sub.T@prices+eq.T@dual-obj)>-1e-6
    assert abs(prices@cap+res.fun)<1e-5
    return -res.fun


def plant():
    rng=random.Random(582)
    for arms,kind in [(PINK,'near'),(PINK,'hit'),(PINK,'skip2'),(ALL,'near')]:
        for mode in ['one','forward','free']:
            lines=[[] for _ in arms]
            for row in rng.choices(board(arms,kind),k=200):
                for i,j in enumerate(row):
                    lines[i].extend(rng.choice(options(j,mode)))
            hist=inventory(lines)
            assert abs(bound(hist,arms,kind,mode)-sum(map(len,lines)))<1e-5
    print('12 full planted inventories')


def run(out):
    plant()
    rows=[]
    targets=[]
    for sample in ['zl','it']:
        words=read(sample)
        for trans in ['literal','Xch','chX']:
            hist=inventory(runs(variant(words,trans)))
            n=sum(v for g,v in hist.items() if len(g)==1)
            avail=sum(hist[(w,)] for w in set(SIGNS))
            for name,arms in [('pink',PINK),('seven',ALL),('quarter',QUARTER)]:
                for kind,mode in [('near','one'),('near','forward'),('near','free'),
                                  ('hit','free'),('skip2','free')]:
                    b=bound(hist,arms,kind,mode)
                    a=bound(hist,arms,kind,mode,1)
                    assert b<=a+1e-4 and a<=avail+1e-4
                    row=dict(sample=sample,reading=trans,arms=name,contact=kind,pieces=mode,
                             total=n,in_alphabet=avail,singles=round(a,4),with_ngrams=round(b,4),
                             deficit_in_alphabet=round(avail-b,4))
                    rows.append(row)
                    if trans=='literal' and sample=='zl':
                        print(*row.values(),flush=True)
                        if name=='pink' and kind=='near':
                            for x in sorted(set(SIGNS)):
                                cap=bound(hist,arms,kind,mode,target=x)
                                targets.append(dict(mode=mode,sign=x,count=hist[x,],maximum=round(cap,5)))
                                if cap<hist[x,]-1:
                                    print(x,hist[x,],round(cap,2))
    save(out/'inventory.tsv',rows)
    save(out/'targets.tsv',targets)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
