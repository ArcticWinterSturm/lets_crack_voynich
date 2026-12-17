"""Optimistic nested deficit for qok alone with a common d/y after e."""
from echo import ROOT,Path,SIB,csv,panels,segment,ABC,LETTERS,save,np,argparse
from itertools import permutations
from volume import latin17
from nested_counts import counter
from collections import Counter


def count():
    with (SIB.parent/'corpus'/'tokens.tsv').open() as f:
        den=sum(len(r['written']) for r in csv.DictReader(f,delimiter='\t')
                if r['kind']=='P' and r['page'] not in ('f57v','f66r'))
    words=[]
    for _,w,_ in panels()['agreement'].values():
        try:
            segment(ABC,w)
        except ValueError:
            continue
        words.append(w)
    patterns=('qok','qoke','qokee','qoked','qokey','qokeed','qokeey')
    return den,np.array([sum(w.startswith(t) for w in words) for t in patterns])


def solve(text,den,needs,n=17):
    # All four distinct assignments, including strings absent in a reference.
    codes=np.array(list(permutations(range(n),4)),dtype=np.int64)
    hist=counter(text,n)
    t=np.array(text,dtype=np.int64)
    hist.append(np.bincount((((t[:-4]*n+t[1:-3])*n+t[2:-2])*n+t[3:-1])*n+t[4:],minlength=n**5))
    a,b,c,d=codes.T
    i=a*n+b
    j=i*n+c
    k=j*n+d
    base,mid,end,md,my,ed,ey=needs*len(text)
    loss=np.maximum(0,np.maximum(base-hist[0][i]*den,mid-hist[1][j]*den))
    end_loss=np.maximum(0,end-hist[2][k]*den)
    lower=np.maximum(loss,end_loss)
    best=int(base)+1
    ext=hist[3].reshape(-1,n)[k]
    ceiling=np.partition(ext,n-2,axis=1)[:,-2:].sum(1)
    peak=int(ceiling.argmax())
    pairs=np.array(list(permutations(range(n),2)))
    allowed=[pairs[(pairs!=z).all(axis=1)].T for z in range(n)]
    for z in lower.argsort(kind='stable'):
        if lower[z]>=best:
            break
        r,s=allowed[d[z]]
        g=hist[2][j[z]*n:(j[z]+1)*n]*den
        h=ext[z]*den
        before=np.maximum(md-g[r],0)+np.maximum(my-g[s],0)
        after=np.maximum(ed-h[r],0)+np.maximum(ey-h[s],0)
        value=np.maximum(loss[z],before+np.maximum(end_loss[z],after))
        m=int(value.argmin())
        if value[m]<best:
            best=int(value[m])
            result=tuple(codes[z])+(r[m],s[m])
    return best,result,int(ceiling[peak]),codes[peak]


def check():
    rng=np.random.default_rng(579)
    for _ in range(10):
        n=6
        text=rng.integers(n,size=700).tolist()
        den=800
        want=np.array([20,12,6,3,2,2,1])
        result,_,maximum,_=solve(text,den,want,n)
        hist=[Counter(tuple(text[i:i+k]) for i in range(len(text)-k+1)) for k in range(2,6)]
        brute=[]
        limits=[]
        for a,b,c,d in permutations(range(n),4):
            for r,s in permutations([i for i in range(n) if i!=d],2):
                paths=[(a,b),(a,b,c),(a,b,c,d),(a,b,c,r),(a,b,c,s),(a,b,c,d,r),(a,b,c,d,s)]
                dif=[max(0,m*len(text)-den*hist[len(x)-2][x]) for m,x in zip(want,paths)]
                brute.append(max(dif[0],dif[1],dif[3]+dif[4]+max(dif[2],dif[5]+dif[6])))
            limits.append(sum(sorted([hist[3][a,b,c,d,x] for x in range(n)])[-2:]))
        assert result==min(brute) and maximum==max(limits)
    print('10 exact small checks')


def run(out):
    check()
    den,need=count()
    print(den,need)
    rows=[]
    for language in ('latin','italianmed'):
        for p in sorted((SIB.parent/'period').glob(language+'_*.txt')):
            text=latin17.fold(p.read_text().lower())
            cost,codes,peak,w=solve(text,den,need)
            word=lambda arr: ''.join(LETTERS[x] for x in arr)
            rows.append(dict(book=p.stem,letters=len(text),shortfall=round(cost/len(text),3),
                             k=word(codes[:4]),d=word(codes[4:5]),y=word(codes[5:]),
                             peak_word=word(w),peak_two=peak,projected_peak=round(peak*den/len(text),3)))
    save(out/'branch.tsv',rows)
    for low in (0,50000):
        pool=[r for r in rows if r['letters']>=low]
        print('books',len(pool))
        print(min(pool,key=lambda r:r['shortfall']))
        print(max(pool,key=lambda r:r['projected_peak']))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
