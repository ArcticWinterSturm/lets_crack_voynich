"""Allow every uniquely identifying prefix at every visit. Reject impossible flanks."""
from scan import (ROOT,Path,tables,partial,MODES,FAM,X,product,selected,save,argparse,
                  LEFT,RIGHT,A,PINK,M,N,np,raw_cells,vocab,FULL,copies,packed,rotate,lru_cache)
from gaps import SIGNS,Counter,decode,key,contains,csv


@lru_cache(None)
def relaxed(rule,k):
    ids,words=vocab()
    cells=(np.arange(A)[:,None]-M[k])%A
    start,_=raw_cells(cells,rule)
    labels=ids[start]
    good=(np.diff(np.sort(labels[:,:,2],axis=1),axis=1)>0).all(axis=1)
    return packed(good),{w:packed(((labels[:,:,len(w)-1]==i).sum(axis=1)==1)&good)
                          for i,w in enumerate(words)}


def flexible(rule,g,o):
    alive=FULL
    out=[]
    for p,a in enumerate(PINK):
        valid,choices=relaxed(rule,copies(g,o,p)[0])
        alive&=rotate(valid,a)
        out.append({w:rotate(bits,a) for w,bits in choices.items()})
    return alive,[{w:v&alive for w,v in t.items() if v&alive} for t in out]


def run(out):
    rows=[]
    hits=[]
    for rule,(g,o) in product(('pair','clip'),FAM):
        alive,t=flexible(rule,g,o)
        for mode in (('pair',) if rule=='pair' else ('clip','skip','end','short')):
            a,u=tables(mode,g,o)
            assert a==alive
            assert all(not bits&~t[p][w] for p in range(4) for w,bits in u[p].items())
        for d in (1,-1):
            factors={w:partial(t,d,tuple(w)) for w in ('qokeedy','qokedy','qokeey','qokaiin','qokaldar')}
            both=alive
            for mask in factors.values():
                both&=mask
            masks=dict(valid=alive,all_five=both,interior=partial(t,d,X*3),
                       left=partial(t,d,LEFT+X*3),
                       **{'right'+str(i):partial(t,d,X*3+RIGHT[:i]) for i in range(1,len(RIGHT)+1)},
                       **{'both'+str(i):partial(t,d,LEFT+X*3+RIGHT[:i]) for i in range(1,len(RIGHT)+1)})
            for h in selected(masks['interior']):
                hits.append(dict(start=rule,g=g,o=o,d=d,h=h,**{k:v>>h&1 for k,v in masks.items()}))
            rows.append(dict(start=rule,g=g,o=o,d=d,**{k:v.bit_count() for k,v in masks.items()}))
    save(out/'relaxed.tsv',rows)
    save(out/'possible.tsv',hits)
    print(*list(rows[0])[4:])
    for rule in ['pair','clip']:
        print(rule,*[sum(r[k] for r in rows if r['start']==rule) for k in list(rows[0])[4:]])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
