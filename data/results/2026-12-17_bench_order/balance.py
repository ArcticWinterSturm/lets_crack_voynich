"""Equal exposure for literal pairs and exact word substitutions."""
from order import ROOT,Path,csv,re,np,argparse,UNITS,C,N,save,BEN,X,segment,sources,collision,Counter
from collections import defaultdict


def sample():
    forms=defaultdict(list)
    for line in sources.lines('zl',kind='P'):
        for i,t in enumerate(line):
            if t.page in ('f57v','f66r') or t.uncertain or '?' in t.written:
                continue
            try:
                units=tuple(segment(UNITS,t.written))
            except ValueError:
                continue
            fol=0 if t.page=='fRos' else int(re.match(r'f(\d+)',t.page)[1])
            for j,w in enumerate(units):
                if w in BEN:
                    x=BEN.index(w)
                    m,kind=1,2
                elif j+1<len(units) and w in X and units[j+1]=='ch':
                    x=X.index(w)
                    m,kind=2,0
                elif j+1<len(units) and w=='ch' and units[j+1] in X:
                    x=X.index(units[j+1])
                    m,kind=2,1
                else:
                    continue
                a,b=units[:j],units[j+m:]
                forms[kind,x].append((fol%10, UNITS.index(a[-1]) if a else N,
                                     UNITS.index(b[0]) if b else N,(a,b),t.written,t.locus+'.'+str(i+1)))
    return forms


def trial(forms,kind,shape,fold,n,rng,unique):
    rows=[r for x in shape for r in forms[kind,x] if r[0]!=fold]
    if n<len(rows):
        rows=rng.sample(rows,n)
    scores=[]
    for i in [1,2]:
        c=np.bincount([r[i] for r in rows],minlength=N+1)[:N]+0.5
        scores.append(np.append(np.log2(c/c.sum()),0))
    exact=set(unique[r[3]] for r in rows)
    hit=np.zeros(len(unique))
    hit[list(exact)]=1
    return *scores,hit


def balance(forms,mode):
    import random
    rng=random.Random(57601)
    unique={p:i for i,p in enumerate(dict.fromkeys(r[3] for rows in forms.values() for r in rows))}
    freq=Counter(r[4] for x in range(4) for r in forms[2,x] if min(r[1],r[2])<N)
    pool=mode=='pool'
    swap=mode=='identity'
    gaps=np.zeros((199,2,4))
    den=np.zeros(2)
    for fold in range(10):
        for x in range(2 if swap else 4):
            kinds=[(0,[x]),(0,[1-x])] if swap else [(k,list(range(4)) if pool else [x]) for k in (0,1)]
            n=min(sum(r[0]!=fold for y in shape for r in forms[k,y]) for k,shape in kinds)
            rows=[r for r in forms[2,x] if r[0]==fold and min(r[1],r[2])<N]
            if not rows:
                continue
            assert n
            weights=np.array([[1.0,1.0/freq[r[4]]] for r in rows])
            den+=weights.sum(0)
            a,b,z=np.array([(r[1],r[2],unique[r[3]]) for r in rows]).T
            for i in range(len(gaps)):
                l,r,h=trial(forms,*kinds[0],fold,n,rng,unique)
                ll,rr,hh=trial(forms,*kinds[1],fold,n,rng,unique)
                gaps[i]+=weights.T@np.stack([l[a]-ll[a],r[b]-rr[b],h[z],hh[z]],axis=1)
    for j,w in enumerate(['sites','words']):
        d=gaps[:,j,:]/den[j]
        joint=d[:,0]+d[:,1]
        yield dict(test=mode,weight=w,n=round(den[j]),left=d[:,0].mean(),right=d[:,1].mean(),
                   gap=joint.mean(),wins=int((joint>0).sum()),first_hit=d[:,2].mean(),
                   second_hit=d[:,3].mean(),hit_wins=int((d[:,2]>d[:,3]).sum()))


def run(out):
    forms=sample()
    print('forms',[(k,len(v)) for k,v in sorted(forms.items())])
    rows=[]
    for x,w in enumerate(BEN):
        for order in [0,1]:
            by=defaultdict(list)
            for r in forms[order,x]:
                by[r[3]].append(r)
            counts=Counter(r[4] for r in forms[2,x])
            for r in forms[2,x]:
                group=[t for t in by[r[3]] if t[0]!=r[0]]
                if group:
                    rows.append(dict(order=['Xch','chX'][order],form=w,original=r[4],original_at=r[5],
                                     other=group[0][4],other_at=group[0][5],tokens=counts[r[4]],donors=len(group)))
            y=[r[2] for r in forms[2,x] if r[2]!=N]
            first=[(v-5 if order==0 else C) if 5<=v<=8 else v for v in y]
            print(w,order,'next contacts',len(y),'following bench',sum(5<=v<=8 for v in y),
                  'collision',collision(np.array(first)))
    save(out/'aliases.tsv',rows)
    print('word pairs',Counter(r['order'] for r in rows))
    for k in ['Xch','chX']:
        print(k,Counter((r['original'],r['other']) for r in rows if r['order']==k).most_common(6))
    result=[{k:round(v,6) if isinstance(v,float) else v for k,v in row.items()}
            for mode in ('by_shape','pool','identity') for row in balance(forms,mode)]
    save(out/'balanced.tsv',result)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
