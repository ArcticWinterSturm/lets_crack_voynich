"""Upper envelopes for two required four-letter plaintext strings."""
from echo import ROOT,SIB,Path,ABC,LETTERS,BASE,csv,panels,segment,key_at,follow,save,Counter,defaultdict,product,argparse
from control import encode
from box.plaintext import latin17
import random


def paths(h,k):
    targets=dict(BASE,k=k,o=17 if (53-h)%17==8 else 31)
    pair=[]
    for w in ['qokee','qotee']:
        seq=[targets[v] for v in w]
        pair.append(tuple((j-i+h-1)%17 for i,j in zip(seq,seq[1:])))
    return tuple(pair)


def pattern(pair):
    seen={}
    return tuple(''.join(seen.setdefault(x,chr(65+len(seen))) for x in seq) for seq in pair)


def needs():
    with (SIB.parents[0]/'corpus'/'tokens.tsv').open() as f:
        n=sum(len(r['written']) for r in csv.DictReader(f,delimiter='\t')
              if r['kind']=='P' and r['page'] not in ('f57v','f66r'))
    samples=panels()
    z=[v[1] for v in samples['zl'].values()]
    a=[v[1] for v in samples['agreement'].values()]
    good=[]
    for word in a:
        try:
            segment(ABC,word)
            good.append(word)
        except ValueError:
            pass
    results=[]
    for name,pool in [('zl',z),('agree',a),('split',good),('initial',good)]:
        ck,ct=[sum(t.startswith(w) if name=='initial' else t.count(w) for t in pool) for w in ('qokee','qotee')]
        print(name,n,ck,ct)
        results.append((name,n,ck,ct))
    return results


def quad(text):
    return Counter(text[i:i+4] for i in range(len(text)-3))


def upper(freq,pat):
    # Both patterns share the first and fourth letters. Require an
    # injective extension for the union of their displayed symbols.
    assert pat in [('ABCD','AEAD'),('ABCD','AEFD')]
    a=defaultdict(list)
    b=defaultdict(list)
    maxk=maxt=0
    for w,n in freq.items():
        key=w[0],w[3]
        if len(set(w))==4:
            a[key].append((n,w))
            maxk=max(n,maxk)
        if (len(set(w))==4 if pat[1]=='AEFD' else len(set(w))==3 and w[0]==w[2]):
            b[key].append((n,w))
            maxt=max(n,maxt)
    candidates=[]
    for key in sorted(a.keys()&b.keys()):
        # For a fixed first string, a rarer compatible second can
        # never improve the maximum or the minimum deficit.
        other=sorted(b[key],reverse=True)
        for k,w in a[key]:
            for t,v in other:
                if len(set(w+v))==len(set(''.join(pat))):
                    assert pattern((w,v))==pat
                    candidates.append((k,t,w,v))
                    break
    return maxk,maxt,candidates


def evaluate(text,pat,requirements,name):
    n=len(text)
    maxk,maxt,pairs=upper(quad(text),pat)
    for panel,den,a,b in requirements:
        assert a>0 and b>0
        ratio,k,t,w,v=max(((min(x/a,y/b)*den/n,x,y,u,z) for x,y,u,z in pairs),default=(0,0,0,'-','-'))
        # A candidate with one missing side can still reduce the total deficit.
        savings=max([min(maxk*den,a*n),min(maxt*den,b*n)]+
                    [min(x*den,a*n)+min(y*den,b*n) for x,y,_,_ in pairs])
        yield dict(book=name,n=n,k_shape=pat[0],t_shape=pat[1],panel=panel,den=den,k_need=a,t_need=b,
                   max_k=maxk,max_t=maxt,best_k=w,best_t=v,k_hits=k,t_hits=t,
                   fraction=round(ratio,6),passes=int(k*den>=a*n and t*den>=b*n),
                   minimum_shortfall=round(a+b-savings/n,3))


def validate():
    rng=random.Random(579)
    for home,k in product([31,11],[1,2]):
        inv=key_at(k,home)
        pair=paths(home,18 if k==1 else 35)
        perm=list(range(17))
        rng.shuffle(perm)
        # Force both motifs into the input with random intervening letters.
        msg=[]
        s=1
        for rep in range(50):
            for word in ('qokee','qotee'):
                for u in (rng.choice(ABC),*word):
                    i,s=inv[s,u]
                    msg.append(perm.index(i))
        y=encode(inv,msg,perm)
        actual=''.join(LETTERS[i] for i in msg)
        out=''.join(ABC[i] for i in y)
        ck,ct=[out.count(w) for w in ('qokee','qotee')]
        r=next(evaluate(actual,pattern(pair),[('planted',len(msg),ck,ct)],'control'))
        assert r['passes'] and min(ck,ct)>=50
        print('planted',home,k,ck,ct,r['fraction'])


def run(out):
    validate()
    requirements=needs()
    rows=[]
    for home,k in product(range(1,69),(1,2)):
        pair=paths(home,18 if k==1 else 35)
        inv=key_at(k,home)
        for w,labels in zip(['qokee','qotee'],pair):
            assert follow(inv,1,w)[0][1:]==''.join(LETTERS[i] for i in labels)
        pk,pt=pattern(pair)
        rows.append(dict(home=home,k=k,k_shape=pk,t_shape=pt))
    save(out/'shapes.tsv',rows)
    pats=Counter((r['k_shape'],r['t_shape']) for r in rows)
    print(pats)
    rows=[]
    for lang in ('latin','italianmed'):
        for p in sorted((SIB.parent/'period').glob(lang+'_*.txt')):
            text=''.join(LETTERS[i] for i in latin17.fold(p.read_text().lower()))
            for pat in pats:
                rows.extend(evaluate(text,pat,requirements,p.stem))
    save(out/'volume.tsv',rows)
    for name,n,k,t in requirements:
        for pat in pats:
            pool=[r for r in rows if r['panel']==name and r['t_shape']==pat[1]]
            best=max(pool,key=lambda r:r['fraction'])
            print(name,pat[1],len(pool),'pass',sum(r['passes'] for r in pool),
                  'best',best['book'],best['fraction'],best['best_k'],best['best_t'],
                  'shortfall',min(r['minimum_shortfall'] for r in pool))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
