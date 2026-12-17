"""Bounds for instantaneous decoding from clockwise copies of length one to three."""
from turn import (ROOT,PINK,M,N,A,NEAR,HIT,SIGNS,save,argparse,Path,np,random,
                  options,labels,FAMILIES,copies,csv,lru_cache,Counter,defaultdict,
                  samples,read,variant,measurements,select,line,reach,FULL)
from distinguish import assign


def packed(a):
    return int.from_bytes(np.packbits(a,bitorder='little'),'little')


@lru_cache(None)
def marked(k,mode):
    # At a given home, a clockwise prefix shared by any two letters is unusable.
    codes={}
    names=[]
    available=np.zeros((N,3),dtype=int)
    for j in range(N):
        for size in range(1,4):
            w=tuple(SIGNS[(j+t)%N] for t in range(size))
            available[j,size-1]=codes.setdefault(w,len(codes))
    names=list(codes)
    base=NEAR[(np.arange(A)[:,None]-M[k])%A]
    x=available[base]
    width=1 if mode=='one' else 2 if mode=='two' else 3
    possible=(np.diff(np.sort(x[:,:,width-1],axis=1),axis=1)>0).all(axis=1)
    out={}
    for i,w in enumerate(names):
        if len(w)!=width and mode!='mixed':
            continue
        hits=(x[:,:,len(w)-1]==i).sum(axis=1)==1
        out[w]=packed(hits&possible)
    return packed(possible),out


def rotate(x,n):
    return ((x>>n)|(x<<(A-n)))&FULL


def instant(g,o,mode):
    alive=FULL
    tables=[]
    for p,arm in enumerate(PINK):
        valid,outputs=marked(copies(g,o,p)[0],mode)
        alive&=rotate(valid,arm)
        tables.append({w:rotate(v,arm) for w,v in outputs.items()})
    return alive,[{w:v&alive for w,v in t.items() if v&alive} for t in tables]


def run(out):
    data=samples(variant(read('zl'),'Xch'))
    rows=[]
    two=[]
    rng=random.Random(3583)
    for g,o in FAMILIES[:-1]:
        for mode in ('two','three','mixed'):
            alive,tables=instant(g,o,mode)
            if not alive:
                continue
            for _ in range(6):
                h=rng.choice([j for j in range(A) if alive>>j&1])
                for p in range(4):
                    labels_per_letter=labels(h,g,o,p,'forward' if mode=='mixed' else mode)
                    counts=Counter(w for row in labels_per_letter for w in row)
                    assert {w for w,n in counts.items() if n==1}=={w for w,b in tables[p].items() if b>>h&1}
            for d in (1,-1):
                score=measurements(data,tables,d)
                h=max((j for j in range(A) if alive>>j&1),key=lambda j:(score['odd_run'][j],score['odd_word'][j]))
                r=line(g,o,mode,d,h,score)
                r.update(settings=alive.bit_count(),longest=0)
                for (fold,kind),counts in data.items():
                    if kind=='run':
                        n=max((len(t) for t in counts if reach(tables,d,t)),default=0)
                        r['longest']=max(r['longest'],n)
                rows.append(r)
                if mode=='two':
                    for j in range(A):
                        if alive>>j&1:
                            outputs={w for t in tables for w,v in t.items() if v>>j&1}
                            two.append(dict(family=g,copy=o,home=j,direction=d,
                                        q=int(any('q' in w for w in outputs)),
                                        ee=int(('e','e') in outputs),
                                        **{k:int(score[k][j]) for k in sorted(score)}))
    save(out/'instant.tsv',rows)
    save(out/'pairs.tsv',two)
    for mode in ('two','three','mixed'):
        pool=[r for r in rows if r['pieces']==mode]
        print(mode,max(pool,key=lambda r:(r['odd_run'],r['odd_word'])))
        print('most even runs',max(r['max_even_run'] for r in pool),'longest',max(r['longest'] for r in pool))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
