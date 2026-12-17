"""Encrypt folded reference books, compare continuations, check every inverse."""
import random
from echo import ROOT,SIB,Path,sys,ABC,LETTERS,BASE,key_at,np,summary,Counter,save,argparse
# Import only the reference book list and tokenizer from I576.
sys.path.insert(0,str(SIB/'2026-12-17_bench_order'))
from plant import book,BOOKS


def encode(inv,plain,perm):
    table=[[None]*17 for _ in range(69)]
    for (s,w),(i,j) in inv.items():
        table[s][perm.index(i)]=(ABC.index(w),j)
    s=1
    units=[]
    for c in plain:
        i,s=table[s][c]
        units.append(i)
    s=1
    for i,c in zip(units,plain,strict=True):
        j,s=inv[s,ABC[i]]
        assert perm[c]==j
    return np.array(units)


def measure(y,first,within):
    counts=[]
    for u in ['q','ch']:
        mask=(y[:-2]==ABC.index(u))&(y[1:-1]==ABC.index('o'))
        if within:
            mask&=~first[1:-1]&~first[2:]
        counts.append(Counter(ABC[i] for i in y[2:][mask]))
    return summary(counts)


def run(out):
    books=[book(n) for n in BOOKS]
    assert all(len(t)==100000 for t,_ in books)
    books.append((np.random.default_rng(579).integers(17,size=100000).tolist(),books[0][1]))
    rows=[]
    for home in [31,19]:
        for k in [1,2]:
            inv=key_at(k,home)
            assert (inv[53,'o'][0]==inv[39,'o'][0])==(home==31)
            for i in range(8):
                perm=list(range(17))
                if i:
                    random.Random(57600+i).shuffle(perm)
                for bi,(plain,first) in enumerate(books):
                    y=encode(inv,plain,perm)
                    for within in [False,True]:
                        rows.append(dict(home=home,k=k,order=i,book=bi,within=int(within),
                                         **measure(y,first,within)))
    save(out/'plants.tsv',rows)
    for h in [31,19]:
        for within in [0,1]:
            for which in ['books','uniform']:
                sub=[r for r in rows if (r['home'],r['within'])==(h,within) and (r['book']==3)==(which=='uniform')]
                for threshold in [1,50]:
                    q=[r for r in sub if min(r['qo'],r['cho'])>=threshold]
                    if not q:
                        continue
                    v=np.array([r['gap'] for r in q])
                    print(h,within,which,threshold,len(q),'gap range',np.round(np.quantile(v,[0,.5,1]),6),
                          'above',sum(v>=0.602728),'max TV',max(r['tv'] for r in q))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
