"""Held-folio predictions of the next visible unit after three e."""
from paths_e import Path,ROOT,ABC,panels,Counter,defaultdict,save,np,argparse
from echo import tokens
import re
from math import log2


def events(words,scope):
    seen=set()
    for (loc,pos),(page,w,_) in words.items():
        folio=page if page=='fRos' else re.match(r'f\d+',page)[0]
        if scope=='unique' and (folio,w) in seen:
            continue
        seen.add((folio,w))
        t=tokens(w,'split')
        for i,x in enumerate(t):
            if x not in 'kt' or (scope=='qo' and (i!=2 or list(t[:2])!=['q','o'])):
                continue
            j=i+1
            while j<len(t) and t[j]=='e':
                j+=1
            n=j-i-1
            if scope=='last' and j!=len(t)-1:
                continue
            if scope=='inside' and j>=len(t)-1:
                continue
            if scope=='no_y' and j<len(t) and t[j]=='y':
                continue
            if 1<=n<=3 and (j<len(t) or scope=='end'):
                yield folio,x,n,t[j] if j<len(t) else '#',f'{loc}.{pos}',w,i


def score(a,b,y,m=16):
    return log2((a[y]+.5)/(a.total()+m*.5))-log2((b[y]+.5)/(b.total()+m*.5))


def measure(data,sample,scope,ledger):
    allcounts=defaultdict(Counter)
    blocks=defaultdict(Counter)
    tests=[]
    for f,x,n,y,*info in data:
        allcounts[x,n][y]+=1
        blocks[f,x,n][y]+=1
        if n==3:
            tests.append((f,x,y,*info))
    by=defaultdict(list)
    for f,x,y,loc,w,i in tests:
        a,b=[allcounts[x,n]-blocks[f,x,n] for n in (1,2)]
        if not (a and b):
            continue
        z=score(a,b,y,16+(scope=='end')-(scope=='no_y'))
        by[x].append((f,z))
        if ledger is not None:
            ledger.append(dict(folio=f,location=loc,word=w,index=i,gallows=x,following=y,
                               count1=a[y],total1=a.total(),count2=b[y],total2=b.total(),bits=round(z,6)))
    for flag in ['k','t','kt']:
        grouped=defaultdict(list)
        for x in flag:
            for f,z in by[x]:
                grouped[f].append(z)
        counts=[sum((allcounts[x,n] for x in flag),Counter()) for n in [1,2,3]]
        if not grouped:
            continue
        a=np.array([[sum(z),len(z)] for z in grouped.values()])
        sums=a[np.random.default_rng(580).integers(len(a),size=(10000,len(a)))].sum(1)
        lo,hi=np.quantile(sums[:,0]/sums[:,1],[.025,.975])
        yield dict(sample=sample,scope=scope,gallows=flag,folios=len(a),n1=counts[0].total(),
                   n2=counts[1].total(),n3=counts[2].total(),scored=int(a[:,1].sum()),
                   bits=round(a[:,0].sum()/a[:,1].sum(),5),low=round(lo,5),high=round(hi,5),
                   positive=int((a[:,0]>0).sum()),**{'after'+str(n):' '.join(f'{u}={c}' for u,c in sorted(t.items()))
                                                    for n,t in enumerate(counts,1)})


def run(out):
    toy=[(f,'k',n,y,'-','-',0) for f in ['a','b','c'] for n,y in [(1,'d'),(2,'y'),(3,'d')]]
    for y,sign in [('d',1),('y',-1)]:
        data=[(f,x,n,y if n==3 else v,*rest) for f,x,n,v,*rest in toy]
        check=next(measure(data,'toy','plain',None))
        assert check['bits']*sign==round(log2(5),5)
    ledger=[]
    rows=[]
    p=panels()
    for sample in ['agreement','zl','it','ordinary','manual']:
        for scope in ['plain','unique','end','qo','last','inside','no_y']:
            rows.extend(measure(events(p[sample],scope),sample,scope,
                                ledger if (sample,scope)==('agreement','plain') else None))
    save(out/'parity.tsv',rows)
    save(out/'sites.tsv',ledger)
    for row in rows:
        if row['gallows']=='kt' or (row['sample'],row['scope'])==('agreement','plain'):
            print(*list(row.values())[:12])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
