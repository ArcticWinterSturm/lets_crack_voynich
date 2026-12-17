"""How much pair ambiguity is necessary for the qokee factor?"""
from turn import ROOT,PINK,M,A,NEAR,SIGNS,save,argparse,Path,np,labels,FAMILIES,copies,SPLIT
from factors import fits
from distinguish import capacity


def run(out):
    size=capacity('fixed',0,'two')
    wanted=['qokee','qokedy','qokeedy','qokaiin','qokaldar']
    rows=[]
    for g,o in FAMILIES[:-1]:
        phases=np.array([np.roll(size[copies(g,o,p)[0]],-PINK[p]) for p in range(4)])
        land=np.stack([NEAR[(np.arange(A)[:,None]+a-M[copies(g,o,p)[0]])%A] for p,a in enumerate(PINK)],axis=1)
        q=SIGNS.index('q')
        for h in np.flatnonzero(((land==q)|(land==(q-1))).any(axis=(1,2))):
            vocab=[set(z[0] for z in labels(h,g,o,p,'two')) for p in range(4)]
            assert list(map(len,vocab))==list(phases[:,h])
            for d in [1,-1]:
                got={w:int(bool(fits(vocab,d,tuple(SPLIT.findall(w))))) for w in wanted}
                if any(got.values()):
                    rows.append(dict(family=g,offset=o,home=int(h),direction=d,
                        minimum=int(phases[:,h].min()),lost=int(68-phases[:,h].sum()),**got))
    if rows:
        save(out/'tradeoff.tsv',rows)
    for group in [[k] for k in wanted]+[wanted]:
        keep=[r for r in rows if all(r[k] for k in group)]
        print(group,len(keep),max((r['minimum'] for r in keep),default='-'),
              min((r['lost'] for r in keep),default='-'))
        if keep:
            print(min(keep,key=lambda r:r['lost']))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
