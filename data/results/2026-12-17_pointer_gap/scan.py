"""Enumerate exact instantaneous keys as angle bitsets, including partial end pieces."""
from gaps import (ROOT,key,raw_cells,contains,decode,read,save,SPLIT,test,A,N,SIGNS,
                  Path,M,PINK,copies,lru_cache,Counter,defaultdict,np,random,product,argparse)
from instant import packed,rotate
from turn import FULL,FAMILIES,reach
from flanks import X

MODES=('pair','clip','skip','end','short')
FAM=FAMILIES[:-1]
LEFT=tuple(SPLIT.findall('sheeal'))
RIGHT=tuple('qotey')


@lru_cache(None)
def vocab():
    names={}
    ids=np.empty((N,3),dtype=int)
    for j in range(N):
        for n in range(1,4):
            w=tuple(SIGNS[(j+i)%N] for i in range(n))
            ids[j,n-1]=names.setdefault(w,len(names))
    return ids,tuple(names)


@lru_cache(None)
def relative(mode,k):
    ids,words=vocab()
    cells=(np.arange(A)[:,None]-M[k])%A
    start,minimum=raw_cells(cells,mode)
    labels=ids[start]
    chosen=np.full_like(start,-1)
    for n in range(1,4):
        x=labels[:,:,n-1]
        unique=(x[:,:,None]==x[:,None,:]).sum(axis=2)==1
        take=(chosen<0)&(minimum<=n)&unique
        chosen[take]=x[take]
    good=(chosen>=0).all(axis=1)
    return packed(good),{w:packed((chosen==i).any(axis=1)&good) for i,w in enumerate(words)}


def tables(mode,g,o):
    alive=FULL
    out=[]
    for p,arm in enumerate(PINK):
        valid,choices=relative(mode,copies(g,o,p)[0])
        alive&=rotate(valid,arm)
        out.append({w:rotate(bits,arm) for w,bits in choices.items()})
    return alive,[{w:v&alive for w,v in t.items() if v&alive} for t in out]


def partial(tables,d,text):
    assert len(text)>=3
    dp=[[FULL]*4]+[[0]*4 for _ in text]
    for i in range(len(text)):
        for p,start in enumerate(dp[i]):
            if not start:
                continue
            for w,mask in tables[p].items():
                if not (a:=mask&start):
                    continue
                for cut in (range(len(w)) if i==0 else (0,)):
                    n=min(len(w)-cut,len(text)-i)
                    if text[i:i+n]==w[cut:cut+n]:
                        dp[i+n][(p+d)%4]|=a
    return dp[-1][0]|dp[-1][1]|dp[-1][2]|dp[-1][3]


def selected(mask):
    while mask:
        j=(mask&-mask).bit_length()-1
        mask&=mask-1
        yield j


def run(out):
    rng=random.Random(584)
    rows=[]
    hits=[]
    for mode,(g,o) in product(MODES,FAM):
        alive,t=tables(mode,g,o)
        for h in [rng.randrange(A) for _ in range(8)]+[2013]:
            plain=key(h,g,o,mode)
            assert all(plain)==bool(alive>>h&1)
            if all(plain):
                for p in range(4):
                    assert set(plain[p])=={w for w,b in t[p].items() if b>>h&1}
        for d in (1,-1):
            factors={w:partial(t,d,tuple(w)) for w in ('qokeedy','qokedy','qokeey','qokaiin','qokaldar')}
            both=alive
            for mask in factors.values():
                both&=mask
            masks=dict(valid=alive,**factors,all_five=both,word=reach(t,d,X),triple=reach(t,d,X*3),
                       interior=partial(t,d,X*3),left=partial(t,d,LEFT+X*3),
                       right=partial(t,d,X*3+RIGHT),flanked=partial(t,d,LEFT+X*3+RIGHT))
            assert not masks['triple']&~masks['interior']
            for h in selected(masks['interior']):
                plain=key(h,g,o,mode)
                assert contains(plain,d,X*3)
                assert any(decode(plain,p,d,X*3) is not None for p in range(4))==bool(masks['triple']>>h&1)
                entry=dict(rule=mode,family=g,offset=o,d=d,h=h,**{k:v>>h&1 for k,v in masks.items()})
                hits.append(entry)
            rows.append(dict(rule=mode,family=g,offset=o,d=d,**{k:v.bit_count() for k,v in masks.items()}))
    save(out/'scan.tsv',rows)
    save(out/'hits.tsv',hits)
    print(*list(rows[0])[4:])
    for mode in MODES:
        print(mode,*[sum(r[k] for r in rows if r['rule']==mode) for k in list(rows[0])[4:]])
    print('individual flags can overlap, flanked requires one path')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
