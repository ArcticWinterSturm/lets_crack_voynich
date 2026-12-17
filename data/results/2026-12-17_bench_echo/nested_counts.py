"""Minimum shortfall over compatible assignments to the qok and qot trees."""
import itertools
from echo import ROOT,Path,SIB,csv,panels,segment,ABC,LETTERS,np,Counter,save,argparse
from volume import latin17,pattern


def samples():
    with (SIB.parent/'corpus'/'tokens.tsv').open() as f:
        den=sum(len(r['written']) for r in csv.DictReader(f,delimiter='\t')
                if r['kind']=='P' and r['page'] not in ('f57v','f66r'))
    p=panels()
    z=[v[1] for v in p['zl'].values()]
    a=[v[1] for v in p['agreement'].values()]
    good=[]
    for w in a:
        try:
            segment(ABC,w)
        except ValueError:
            continue
        good.append(w)
    out={}
    for name,pool in [('zl',z),('agree',a),('split',good),('initial',good)]:
        counts=[[sum(t.startswith(w) if name=='initial' else t.count(w) for t in pool)
                 for w in ('qo'+x,'qo'+x+'e','qo'+x+'ee')] for x in 'kt']
        out[name]=(den,np.array(counts,dtype=np.int64))
        print(name,den,counts)
    return out


def patterns(n,same):
    # Each row fixes A and D. The two middle positions are then free
    # except for the required equality in AEAD and distinctness.
    blocks=[]
    for a,d in itertools.permutations(range(n),2):
        free=[j for j in range(n) if j not in (a,d)]
        mids=((b,a) for b in free) if same else itertools.permutations(free,2)
        blocks.append([(a,b,c,d) for b,c in mids])
    ar=np.array(blocks,dtype=np.int64)
    return ar,(1<<ar[:,:,1])|(1<<ar[:,:,2])


def counter(text,n):
    t=np.asarray(text,dtype=np.int64)
    z=t
    hist=[]
    for i in [1,2,3]:
        z=z[:-1]*n+t[i:]
        hist.append(np.bincount(z,minlength=n**(i+1)))
    return hist


def supply(hist,a,n):
    idx=a[:,:,0]
    freq=[]
    for j in [1,2,3]:
        idx=idx*n+a[:,:,j]
        freq.append(hist[j-1][idx])
    return np.stack(freq,axis=-1)


def minimum(left,right,masks):
    # Sort possible t assignments by deficit for each A,D. For each
    # k assignment the first compatible t assignment is optimal.
    order=np.argsort(right,axis=1,kind='stable')
    ii,jj=np.indices(left.shape)
    sel=np.zeros_like(left)
    for r in range(right.shape[1]):
        t=order[ii,r]
        valid=(masks[0][ii,jj]&masks[1][ii,t])==0
        sel[ii[valid],jj[valid]]=t[valid]
        ii,jj=ii[~valid],jj[~valid]
        if not len(ii):
            break
    assert not len(ii)
    cost=left+np.take_along_axis(right,sel,axis=1)
    i,j=np.unravel_index(cost.argmin(),cost.shape)
    return cost[i,j],i,j,sel[i,j]


def deficit(need,freq,denom,n):
    return np.maximum(0,(need*n-freq*denom).max(axis=-1))


def test():
    # Exhaustive small-alphabet permutation check, including zero counts.
    rng=np.random.default_rng(579)
    for rep in range(10):
        n=7
        text=rng.integers(n,size=270).tolist()
        h=counter(text,n)
        flat=tuple(text)
        direct=[Counter(flat[i:i+k] for i in range(len(flat)-k+1)) for k in (2,3,4)]
        need=rng.integers(1,7,size=(2,3))
        for same in (True,False):
            a,x=patterns(n,False)
            b,y=patterns(n,same)
            result=minimum(deficit(need[0],supply(h,a,n),1,1),deficit(need[1],supply(h,b,n),1,1),(x,y))[0]
            brute=[]
            for q in itertools.permutations(range(n),5 if same else 6):
                aa=q[:4]
                bb=(q[0],q[4],q[0] if same else q[5],q[3])
                brute.append(sum(max([0]+[need[j,i]-d[w[:i+2]] for i,d in enumerate(direct)])
                                 for j,w in enumerate((aa,bb))))
            assert result==min(brute)
    for same in (True,False):
        a,x=patterns(17,False)
        b,y=patterns(17,same)
        # Plant a pair with genuinely disjoint middle symbols.
        t=next(i for i in range(len(b[5])) if not x[5,4]&y[5,i])
        text=list(a[5,4])*30+list(b[5,t])*20
        hist=counter(text,17)
        assert minimum(deficit(30,supply(hist,a,17),1,1),deficit(20,supply(hist,b,17),1,1),(x,y))[0]==0
    print('20 exhaustive checks, two positive controls')


def run(out):
    test()
    needs=samples()
    left,m=patterns(17,False)
    right,n=patterns(17,True)
    rows=[]
    for lang in ('latin','italianmed'):
        for p in sorted((SIB.parent/'period').glob(lang+'_*.txt')):
            text=latin17.fold(p.read_text().lower())
            size=len(text)
            hist=counter(text,17)
            fs=supply(hist,left,17)
            for tag,b,mask,ts in [('AEAD',right,n,supply(hist,right,17)),('AEFD',left,m,fs)]:
                for panel,(den,req) in needs.items():
                    l=deficit(req[0],fs,den,size)
                    r=deficit(req[1],ts,den,size)
                    total,i,j,k=minimum(l,r,(m,mask))
                    assert pattern((left[i,j],b[i,k]))==('ABCD',tag)
                    def word(seq):
                        return ''.join(LETTERS[c] for c in seq)
                    def project(seq):
                        return ' '.join(f'{v*den/size:.1f}' for v in seq)
                    rows.append(dict(book=p.stem,letters=size,t_shape=tag,panel=panel,
                                     shortfall=round(total/size,3),share=round(total/size/req[:,0].sum(),6),
                                     k=word(left[i,j]),t=word(b[i,k]),k_capacity=project(fs[i,j]),
                                     t_capacity=project(ts[i,k]),passes=int(total==0)))
            if 'viterbo_de_balneis' in p.stem:
                for w in ['ibus','icis']:
                    v=np.array(latin17.fold(w))
                    f=supply(hist,v.reshape(1,1,4),17)[0,0]
                    print('Viterbo',size,w,f,project(f))
    save(out/'nested.tsv',rows)
    for panel in needs:
        for tag in ('AEAD','AEFD'):
            q=[r for r in rows if r['panel']==panel and r['t_shape']==tag]
            v=min(q,key=lambda r:r['shortfall'])
            print(panel,tag,'passes',sum(r['passes'] for r in q),'best',v['book'],v['shortfall'],v['share'],v['k'],v['t'],
                  'best over 50000',min(r['shortfall'] for r in q if r['letters']>=50000))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
