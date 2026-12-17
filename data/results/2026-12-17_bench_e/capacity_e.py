"""Optimistic disjoint shortfall with different inverse rows after e and ee."""
from paths_e import ROOT,Path,SIB,OLD,ABC,LETTERS,save,np,argparse,permutations,latin17,csv,Counter
from branch import count
from nested_counts import counter


def supply(t,n):
    hist=counter(t,n)
    x=np.asarray(t,dtype=np.int64)
    hist.append(np.bincount((((x[:-4]*n+x[1:-3])*n+x[2:-2])*n+x[3:-1])*n+x[4:],minlength=n**5))
    return hist


def solve(t,den,needs,n=17,loose=False):
    a0=np.array(list(permutations(range(n),4)),dtype=np.int64)
    hist=supply(t,n)
    a,b,c,d=a0.T
    i=a*n+b
    j=i*n+c
    k=j*n+d
    base,mid,end,md,my,ed,ey=needs*len(t)
    upper=np.maximum(0,np.maximum(base-hist[0][i]*den,mid-hist[1][j]*den))
    end_loss=np.maximum(0,end-hist[2][k]*den)
    lower=np.maximum(upper,end_loss)
    best=int(base)+1
    pairs=np.array(list(permutations(range(n),2)))
    allowed=[pairs[(pairs!=z).all(axis=1)].T for z in range(n)]
    for z in lower.argsort(kind='stable'):
        if lower[z]>=best:
            break
        # The next e after the second e takes a fresh fifth input in
        # both affected k paths. With at least seven input labels there
        # is always one left outside ABCD and the chosen second d/y.
        assert n>=7
        r,s=pairs.T if loose else allowed[d[z]]
        g=hist[2][j[z]*n:(j[z]+1)*n]*den
        h=hist[3][k[z]*n:(k[z]+1)*n]*den
        u,v=pairs.T
        before=np.maximum(md-g[r],0)+np.maximum(my-g[s],0)
        after=np.maximum(ed-h[u],0)+np.maximum(ey-h[v],0)
        ix=before.argmin()
        iy=after.argmin()
        value=max(upper[z],before[ix]+max(end_loss[z],after[iy]))
        if value<best:
            best=int(value)
            fresh=min(set(range(n))-set(a0[z])-{u[iy],v[iy]})
            result=tuple(a0[z])+(r[ix],s[ix],u[iy],v[iy],fresh)
    return best,result


def test():
    rng=np.random.default_rng(580)
    for _ in range(5):
        n=7
        t=rng.integers(n,size=2800).tolist()
        den=2900
        req=np.array([40,20,7,5,4,3,2])
        hist=[Counter(tuple(t[i:i+k]) for i in range(len(t)-k+1)) for k in range(2,6)]
        def loss(w,need):
            return max(0,need*len(t)-den*hist[len(w)-2][w])
        for loose in (False,True):
            got,_=solve(t,den,req,n,loose)
            best=req[0]*len(t)
            for w in permutations(range(n),4):
                first=min(loss(w[:3]+(r,),5)+loss(w[:3]+(s,),4) for r,s in permutations(range(n),2)
                          if loose or w[3] not in (r,s))
                second=min(loss(w+(r,),3)+loss(w+(s,),2) for r,s in permutations(range(n),2)
                           if any(q not in w and q not in (r,s) for q in range(n)))
                best=min(best,max(loss(w[:2],40),loss(w[:3],20),first+max(loss(w,7),second)))
            assert best==got
    print('10 independent exhaustive shortfall checks')


def run(out):
    test()
    den,req=count()
    print(den,req)
    with (OLD/'branch.tsv').open() as f:
        baseline={r['book']:float(r['shortfall']) for r in csv.DictReader(f,delimiter='\t')}
    rows=[]
    for name in sorted(baseline):
        text=latin17.fold((SIB.parent/'period'/(name+'.txt')).read_text().lower())
        val,codes=solve(text,den,req)
        loose,_=solve(text,den,req,loose=True)
        assert loose<=val and round(val/len(text),3)<=baseline[name]
        rows.append(dict(book=name,letters=len(text),one=baseline[name],two=round(val/len(text),3),
                         loose=round(loose/len(text),3),example=''.join(LETTERS[i] for i in codes)))
    save(out/'capacity.tsv',rows)
    for threshold in (0,50000):
        pool=[r for r in rows if r['letters']>=threshold]
        for tag in ('one','two','loose'):
            print(len(pool),tag,min(pool,key=lambda r:r[tag]),'pass',sum(r[tag]==0 for r in pool))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
