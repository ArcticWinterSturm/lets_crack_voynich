"""Rank every ordinary sign and check if merged spelling is predictable."""
from order import ROOT,Path,csv,re,np,argparse,UNITS,C,N,save,BEN,X,segment,sources,collision,Counter,ABC
from balance import sample
from collections import defaultdict


def counts():
    full=np.zeros((2,2,10,N,N))
    for line in sources.lines('zl',kind='P'):
        for t in line:
            if t.page in ('f57v','f66r') or t.uncertain or '?' in t.written:
                continue
            try:
                ws=segment(UNITS,t.written)
            except ValueError:
                continue
            f=0 if t.page=='fRos' else int(re.match(r'f(\d+)',t.page)[1])%10
            for i,w in enumerate(ws):
                if w not in ABC:
                    continue
                near=(ws[i-1] if i else None,ws[i+1] if i+1<len(ws) else None)
                pair=any((w in X and v in ('ch','sh')) or (v in X and w in ('ch','sh')) for v in near)
                for side,v in enumerate(near):
                    if v:
                        full[0,side,f,UNITS.index(w),UNITS.index(v)]+=1
                        if not pair:
                            full[1,side,f,UNITS.index(w),UNITS.index(v)]+=1
    cells=full.sum(2,keepdims=True)-full+0.5
    return np.log2(cells/cells.sum(axis=4,keepdims=True))


def rank(out,forms):
    tables=counts()
    ranks=[]
    for slim,mode in enumerate(('all','remove_pairs')):
        for side in (0,1):
            scores=[]
            for x in range(4):
                bucket=[tables[slim,side,f,:,v] for r in forms[2,x] if (v:=r[1+side])<N for f in [r[0]]]
                scores.extend(bucket)
                if not slim:
                    d=np.mean([v[x]-v[C] for v in bucket])*(1-2*side)
                    print(BEN[x],side,len(bucket),round(float(d),6))
                for label,b in [(BEN[x],bucket)]+([('all',scores)] if x==3 else []):
                    means=np.mean(b,axis=0)
                    order=sorted(ABC,key=lambda w:-means[UNITS.index(w)])
                    ranks.append(dict(sample=mode,side=['left','right'][side],target=label,n=len(b),
                                      ranking=' '.join(order),
                                      **{w:round(means[UNITS.index(w)],6) for w in ABC}))
    save(out/'rank.tsv',ranks)
    return ranks


def spelling(out,forms):
    records=[]
    for x in range(4):
        for kind in (0,2):
            for f,a,b,_,_,_ in forms[kind,x]:
                if min(a,b)<N:
                    records.append((f,x,a,b,int(kind==2)))
    f,x,a,b,y=np.array(records).T
    group=x*4+2*(a<N)+(b<N)
    def predict(g,prior,strength):
        size=max(g)+1
        i=size*f+g
        def other(v):
            counts=np.bincount(i,weights=v,minlength=10*size).reshape(10,size)
            return counts.sum(0)[g]-counts[f,g]
        return (other(y)+strength*prior)/(other(np.ones(len(g)))+strength)
    p=predict(group,.5,1)
    rows=[]
    for name,g in [('base',group),('left',group*(N+1)+a),('right',group*(N+1)+b),
                   ('joint',(group*(N+1)+a)*(N+1)+b)]:
        q=p if name=='base' else predict(g,p,8)
        gain=np.log2(np.where(y,q/p,(1-q)/(1-p)))
        for scope,idx in [('all',x>=0)]+[(w,x==j) for j,w in enumerate(BEN)]:
            rows.append(dict(model=name,scope=scope,n=int(idx.sum()),merged=int(y[idx].sum()),
                             accuracy=round(np.mean((q[idx]>=.5)==y[idx]),6),bits=round(gain[idx].mean(),6)))
    save(out/'spelling.tsv',rows)
    summary=[]
    for x in range(4):
        for kind in [0,2]:
            r=forms[kind,x]
            for side in (1,2):
                c=Counter(UNITS[z[side]] for z in r if z[side]<N)
                summary.append(dict(form=X[x]+'ch' if kind==0 else BEN[x],side=['left','right'][side-1],
                                    n=c.total(),counts=' '.join(f'{w}={n}' for w,n in c.most_common())))
    save(out/'neighbours.tsv',summary)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    out=p.parse_args().out
    forms=sample()
    rank(out,forms)
    spelling(out,forms)
